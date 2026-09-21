"""Task 7 (idea-02): Ступень D — адаптивный выход по хазарду.

D1 — primary (правило, не ML): двухрежимный трейлинг 1.5·SL0 (бары 1–2) → 1.0·SL0
(бары 3+) против timeout_only на ТЕХ ЖЕ входах канона. D2 — diagnostic challenger:
побаровый скор иссякания `P(exhaustion|features)`, fit на train+val_select барах,
cluster-bootstrap по сделкам (бары внутри сделки коррелированы).

`floating`/`unrealized_pnl` исключены из признаков сознательно: доступны, но вырождают
модель в «закрывай убыточных» (выученный стоп + сдвиг распределения при смене SL);
MAE/MFE-so-far несут ту же информацию без привязки к политике.
"""
from __future__ import annotations
import numpy as np, pandas as pd

EXIT_BAR_FEATURES = ["atr_t", "momentum_2b_atr", "bars_held", "mae_so_far_atr",
                     "mfe_so_far_atr", "sin_hour", "cos_hour"]
EPSILON_ATR = 0.1  # предзарегистрировано: ждать приращения меньше costs-масштаба неэкономично
TRAIL_EARLY_MULT = 1.5  # бары 1-2: даём движению развернуться
TRAIL_LATE_MULT = 1.0   # бары 3+: фиксируем прибыль


def two_regime_trailing(bars_held: int, sl0_atr: float) -> float:
    return (TRAIL_EARLY_MULT if bars_held <= 2 else TRAIL_LATE_MULT) * sl0_atr


def exhaustion_label(df: pd.DataFrame, epsilon: float = EPSILON_ATR) -> pd.Series:
    """1 = иссякло: fav_plus2 - fav_now < epsilon. Цензура таймаута — вызывающий код
    ставит continued=0 (конвенция хазарда Task 2)."""
    return (((df["fav_plus2_atr"] - df["fav_now_atr"]) < epsilon)).astype(int)


def cluster_bootstrap_pf_p05(df: pd.DataFrame, n_resamples: int = 10000,
                             seed: int = 0, quantile: float = 0.05) -> float:
    """BS_p05 PF с ресэмплингом СДЕЛОК (trade_id), не баров. Бары внутри сделки
    коррелированы — ресэмплинг баров занижал бы CI в разы. PF дублируется локально:
    модули плоские без __init__.py, кросс-импорт stage_b запрещён архитектурой."""
    def _pf(v: np.ndarray) -> float:
        pos, neg = v[v > 0].sum(), -v[v < 0].sum()
        if neg == 0:
            return 1e6 if pos > 0 else 0.0
        return float(pos / neg)
    rng = np.random.default_rng(seed)
    tids = df["trade_id"].unique()
    pfs = []
    for _ in range(n_resamples):
        pick = rng.choice(tids, size=len(tids), replace=True)
        sample = pd.concat([df[df["trade_id"] == t]["pnl"] for t in pick]).to_numpy(dtype=float)
        pfs.append(min(_pf(sample), 1e6))
    return float(np.quantile(pfs, quantile))
