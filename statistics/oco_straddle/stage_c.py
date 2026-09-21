"""Task 6 (idea-02): Ступень C — калиброванный meta-learner входа (Platt-стиль).

Одна логистическая модель (7 признаков) поверх замороженного `score`. Fit — ТОЛЬКО `train`
(≤2020); gate C1 — OUT-OF-SAMPLE `val_select` (2021–2023), в fit не входит (тройное
использование validation запрещено, A3). Порог = 95-й перцентиль P на train (тот же 5%
duty cycle, что frozen top-5%). Downstream — одна оценка лучшего канона Stage B на
C-окнах val_eval.

Признаки — только на момент решения. `unrealized_pnl`/`floating` запрещены везде
(см. Task 7): доступны, но вырождают модель в выученный стоп.
"""
from __future__ import annotations
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

ENTRY_FEATURES = ["score", "atr_ratio", "cnt0", "pwrsum0", "sin_hour", "cos_hour", "weekday"]
HOUR_ATR_FEATURES = ["sin_hour", "cos_hour", "atr_ratio"]
X_TARGET_ATR = 3.0  # предзарегистрировано (amendment К6): верхняя треть грида SL/TP 1–3 ATR


def build_target(df: pd.DataFrame) -> pd.Series:
    """target = 1 если entry_movement_3 > 3.0·ATR той же строки. ATR<=0 → NaN (исключить)."""
    atr = pd.to_numeric(df["ATR"], errors="coerce")
    mov = pd.to_numeric(df["entry_movement_3"], errors="coerce")
    tgt = (mov > X_TARGET_ATR * atr).astype(float)
    tgt[~(atr > 0) | mov.isna()] = np.nan
    return tgt


def split_fit_eval(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Строгое разделение по frozen-сплиту: fit=train, gate=val_select. Никаких
    временных эвристик — контракт сплита из freeze.json (аудит В2)."""
    return df[df["split"] == "train"].copy(), df[df["split"] == "val_select"].copy()


def fit_entry_calibrator(df: pd.DataFrame) -> dict:
    """Один fit на train-подмножестве входа (вызывающий код передаёт уже train-срез
    через split_fit_eval; функция НЕ режет сплит сама — unit-тесты дают синтетику без split).
    Gate C1 считается вызывающим кодом на val_select-срезе OUT-OF-SAMPLE (аудит В2)."""
    d = df.dropna(subset=ENTRY_FEATURES + ["target"]).copy()
    meta = LogisticRegression(max_iter=1000).fit(d[ENTRY_FEATURES], d["target"])
    base = LogisticRegression(max_iter=1000).fit(d[HOUR_ATR_FEATURES], d["target"])
    auc_meta = roc_auc_score(d["target"], meta.predict_proba(d[ENTRY_FEATURES])[:, 1])
    auc_base = roc_auc_score(d["target"], base.predict_proba(d[HOUR_ATR_FEATURES])[:, 1])
    return {"model": meta, "base_model": base, "auc_meta": float(auc_meta),
            "auc_base": float(auc_base), "delta_auc_vs_hour_atr": float(auc_meta - auc_base),
            "target_rate": float(d["target"].mean()), "n_fit": int(len(d))}


def frozen_cutoff(p: pd.Series, duty: float = 0.05) -> float:
    return float(p.quantile(1 - duty))


def validate_time_order(fit_df: pd.DataFrame, eval_df: pd.DataFrame) -> list[str]:
    errs = []
    if pd.to_datetime(fit_df["time"]).max() >= pd.to_datetime(eval_df["time"]).min():
        errs.append("fit overlaps eval: time leakage")
    return errs
