# Амплитудный OCO-стрэддл (idea-02) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Исполнить пункт 2 роэдмэпа `docs/audit/best_ideas.md` — предрегистрированный четырёхступенчатый поиск прибыльной амплитудной OCO-системы на окнах замороженного movement-фильтра без предсказания знака: потолок already-moved / идеализированный payoff (ступень A, ~1 день), OCO-симуляция 2–3 статистически обоснованных канонов с издержками (ступень B, 2–3 дня), калиброванный meta-learner входа (ступень C, 2 дня), адаптивный выход по хазарду (ступень D, 2 дня). Цель — прибыльная ТС (семейный вердикт CANDIDATE при canonical PF≥1.3 и BS_p05>1.0), а не закрытие темы.

**Architecture:** Код в `statistics/oco_straddle/` — плоские модули без `__init__.py` (каталог `statistics/` конфликтует со stdlib, как в `statistics/pair_spread/`). Шесть ядер: `frozen_loader.py` (загрузка замороженного фильтра `ML/reports/entry_based_movement_filter_freeze.*` + валидация контракта), `check_data.py` (+ `mfe_mae.py`: MFE/MAE от триггера, isotonic-кривая пробоя, хазард удержания — статистика параметров на `train+val_select`), `stage_a.py` (already-moved + идеализированный payoff-«потолок» на H3/H6), `stage_b.py` (OCO-симулятор 2–3 канонов с контрактом внутрибаровой хронологии fill, cost-моделью и stationary bootstrap), `stage_c.py` (Platt-калибровка входа: логистический meta-learner поверх score), `stage_d.py` (адаптивный выход: двухрежимный трейлинг по хазарду + диагностический побаровый скор иссякания). Оркестратор `run_oco_straddle.py` собирает `DATA/oco_straddle/stage_{a,b,c,d}.json` + CSV-артефакты. Тесты грузят модули через `importlib.util.spec_from_file_location` (паттерн `tests/test_pair_spread_*.py`).

**Tech Stack:** Python (`./.venv/bin/python`, pandas, numpy, scikit-learn уже в окружении), pytest. Без новых внешних зависимостей (bootstrap — numpy-реализация stationary bootstrap Политиса–Романо, как в `statistics/pair_spread/backtest.py`).

```text
depends_on: docs/audit/best_ideas.md §2 (тир 1, идея 2), docs/archive/qoder/brainstorm-protocols.md:1425-1493 (детализация kill-контура), ML/reports/entry_based_movement_filter_freeze.json (sha256 52c3340150dde391e94db3d9023150275d94777ac76da6647505b4741155abaa; source-хэш правила b72f088c... — это `source_movement_filter_hash`, т.е. хэш `entry_based_movement_filter.json`, а не хэш freeze.json; правило simple_combined/H3/top5%/extra_trees_small/seeds 42-44), ML/reports/entry_based_movement_filter_freeze_scores.csv + selected_rows.csv + score_cutoffs.csv (входные окна), DATA/Nero_*_labeled.csv + MT/MQL4/Files/XAUUSD_*OHLC.csv (OHLC для PnL)
blocks: другие идеи роэдмэпа независимы; очерёдность — по результатам этого трека
supersedes: нет
exit_decisions: Stage A — проверка потолка (не kill): медианный already-moved ≥0.5 или медианный payoff_net ≤0 на всех d → вердикт NO_ROOM (прибыли негде взяться даже в oracle-потолке): Stage B не запускается, отчёт + decision memo «что чинить» (калибровка входа / другой инструмент), переход к идее 3 роэдмэпа; иначе ROOM → Stage B. Stage B — 2–3 статистических канона (параметры из MFE/MAE/хазарда Task 2, зафиксированы до просмотра val_eval PnL): лучший канон с canonical PF≥1.3, BS_p05>1.0, N≥100, effective_profit_years ≥ max(1.5, 0.6·n_years) по `11-robustness.md` → CANDIDATE (отдельный план production-контура MT5 parity + тиковая диагностика fill по разделу 3.3 pair-spread-спеки); иначе BELOW_BAR → Stage C (калибровка входа может поднять отбор) и Stage D (адаптивный выход может поднять конверсию) всё равно исполняются как предзарегистрированные диагностики — grid 396 запрещён, каждый следующий отбор только на train+val_select. Stage C CANDIDATE (калиброванный отбор бьёт hour+ATR baseline и N_val_eval≥100, см. Task 6) → новый проверочный цикл с frozen C-правилом; иначе DIAGNOSTIC_ONLY. Stage D CANDIDATE (адаптивный выход бьёт timeout_only net PF на val_eval, см. Task 7) → новый проверочный цикл с frozen D-правилом; иначе DIAGNOSTIC_ONLY. Stress-спред 0.8 — проверка прочности канона, не отдельный gate вердикта. Сделки имеют сторону BUY/SELL; баланс по сторонам и per-side PF/N раскрываются диагностически (не gate), т.к. стратегия беззнаковая, но перекос по сторонам содержательно важен
locked_test_policy: не используется — этап RESEARCH_ONLY / DIAGNOSTIC_ONLY. locked_test остаётся not_opened (ML/reports/entry_based_movement_filter_freeze.json:99,120). Любой результат с PnL/PF на val_eval/low_n_disclosure — не кандидат до нового проверочного цикла с отдельным frozen OCO-правилом (методология 00-research-management, A4-verdicts).
```

> **Холодный старт для агента без истории диалога:** Проект SoSimple — 150+ проваленных экспериментов с PF≥1.3, главное узкое место — конверсия амплитудного сигнала в прибыль после издержек (2.11: 57% движения уже случилось к моменту сигнала, 2.12: спред 0.8 режет PF 3.27→1.32 и хронология fill убила locked-кандидата). Заморожен один movement-фильтр (`ML/reports/entry_based_movement_filter_freeze.json` → verdict `FROZEN_MOVEMENT_FILTER_FOR_NEXT_RESEARCH_PLAN`, `locked_test=not_opened`). Его правило: `profile=simple_combined`, `model=extra_trees_small`, `horizon=H3`, `target=max(entry_up_H, entry_dn_H)`, `top_fraction=0.05`, `seeds=[42,43,44]`, `score_agg=median`, `split: train≤2020 / val_select=2021-2023 / val_eval=2023-2025 / low_n_disclosure=2026`. Правило — batch-сегментация: в каждом батче берутся топ-5% по `score`. Это не фиксированный live-порог. Пороги по split лежат в `score_cutoffs.csv` (train 7.77 / val_select 9.02 / val_eval 14.31). Для OCO-теста окна — это строки `scores.csv` где `selected=true`. Ожидаемый OOS для OCO: `val_eval` (333 окна, 6646 строк, 2023-2025) как primary, `low_n_disclosure` (59 окон, 2026) как disclosure. Сигнал `selected` доступен в момент решения (`pre_entry_decision`, `available_at_decision_time=true`). Амплитудный OCO-стрэддл выставляет на `next_open` после сигнала два стопа на расстояниях `±d·ATR` (`d ∈ {0.5,1.0,1.5}` — по просьбе пользователя, `0.25` слишком мало) с OCO-отменой второй ноги. Размещение ног — два варианта (диверсификация): `от текущей цены close[t] ± d·ATR` и `от границ коридора (max high / min low коридора N баров) ± d·ATR`. Выходы — `fixed H3/H6`, `fixed SL/TP 1–3 ATR`, `trailing = SL` (подтягивается за ценой, см. Task 4). Издержки: canonical спред `0.4`, stress `0.8` для проверки прочности (не для перебора), slippage `0.2`, комиссия `0`. Внутрибаровая хронология fill — неразрешённый блокер проекта (`2.12`) — мандатно требует пессимистичного контракта и `M5` lower-timeframe diagnostic вместо тиков (по уточнению пользователя). План — четырёхступенчатый поиск прибыльной системы (A-потолок → B-каноны → C-калибровка входа → D-адаптивный выход), RESEARCH_ONLY до нового проверочного цикла, не торговый кандидат. Дополнительно: (а) дневной `топ-5%` вариант — отбор топ-5% `score` внутри каждых календарных суток (в дополнение к глобальному `топ-5% per split`), (б) обратная стратегия «затишье перед бурей» — `краткий ATR < долгий ATR / x`, где `x` выбирается статистикой так, чтобы ситуаций было достаточно (см. Task 2); те же варианты размещения стопов.

## Global Constraints

- Python только `./.venv/bin/python`; тесты `./.venv/bin/python -m pytest <файл> -q`; зависимости не добавлять без фиксации в `requirements.txt`.
- Все числа — заморожены этим планом до первого прогона Stage A/B; изменение после просмотра PnL — только документированным решением (методология 00, A3: автовыбор 2.4/2.12 убил кандидатов).
- Сплит OCO-теста: frozen movement-фильтр уже зафиксирован (`train ≤2020`, `val_select 2021-2023` — выбор правила, `val_eval 2023-2025` — primary OOS для OCO, `low_n_disclosure 2026` — disclosure). Ни одна строка test-OOS не участвует в переоценке β/μ/σ/порогов. `locked_test` не открывается.
- **Q1 (расхождение с протоколом, зафиксировано явно):** протокол брэйншторма предлагал `frozen test 2022-12..2026-06`; план использует `val_eval 2023-2025` (primary OOS по `split.freeze`) + `2026` как disclosure. Решение: правило фильтра выбрано на `val_select`, `val_eval` для него OOS, `2026` не участвует в отборе; расхождение границ раскрывается в отчёте (Split Disclosure).
- Execution contract фиксируется до запуска: тип входа — `STOP` (BUY STOP / SELL STOP), цена входа — триггер `entry ± d·ATR` (`d` — из канонов Task 4), TTL ордера = H баров (amendment К7, 2026-09-21, PnL не просматривался): ордер живёт бары `t+1..t+H`, срабатывает первое касание любой ноги, вторая нога снимается OCO в баре срабатывания; касание обеих ног на одном баре — пессимистичный whipsaw (худшая сторона), на разных барах — побеждает первое касание. Исполнение по триггер-цене + неблагоприятный сдвиг `spread/2 + slippage` (если OHLC — mid). Два варианта размещения: `от close[t]` и `от границ коридора (max high / min low за N=20 баров)`. Выход — `fixed H3/H6` или `fixed SL/TP ∈ [1,3] ATR` или `trailing = SL` (трейлинг подтягивается за экстремумом на расстоянии `SL`, см. пояснение в Task 4). `next-bar` / `same-bar` хронология — предвыбранный пессимистичный контракт с `M5` lower-timeframe diagnostic.
- Canonical spread `0.4` — главный gate (методология 12); stress `0.8` — проверка прочности после выбора прибыльной комбинации, не отдельный перебор для вердикта; zero-spread — только `DIAGNOSTIC_ONLY` для геометрии.
- `statistics/oco_straddle/` — без `__init__.py`.
- Sample size gate (методология 06): `val_eval` выбранных окон 333 уже известен; для OCO сделок gate `N≥100` (для вердикта CANDIDATE) и минимум 50 окон/год уже проверены в freeze-гейте; Stage B дополнительно требует что сделки покрывают ≥3 месяца (иначе `DIAGNOSTIC_ONLY`).
- Verdict-статусы — по A4: `RESEARCH_ONLY` максимум для этого этапа; `candidate/production_candidate/confirmed` запрещены без нового проверочного цикла.

---

### Task 0: Регистрация трека в roadmap.md

**Files:**
- Modify: `docs/superpowers/roadmap.md:15-20`

**Interfaces:**
- Consumes: `## ACTIVE` (на момент написания плана — «нет активного трека»; pair-spread закрыт 2026-08-27).
- Produces: единственный ACTIVE-трек «OCO-straddle kill-test (idea-02)» с полями `depends_on/blocks/exit_decisions/locked_test_policy` из шапки этого плана; прежние PARKED-направления не трогаются.
- Статус: **первично исполнено** — commit `9a82bc4` «Register OCO-straddle kill-test as ACTIVE track (idea-02)»; **amendment В5 (2026-09-21, PnL не просматривался)**: формулировка обновлена на «четырёхступенчатый поиск (A/B/C/D), Stage C — одна калиброванная логистическая модель» — исходный текст «двухступенчатый ... без ML-обучения» противоречил содержанию плана с Task 6. Повторный запуск Task 0 не нужен, только синхронизация текста.

**Методология:** `docs/methodology/00-research-management.md` — исследовательский уровень фиксируется до запуска, `level=RESEARCH_ONLY`, `allowed_max_verdict=RESEARCH_ONLY`; `docs/methodology/A4-verdicts-stop-conditions.md` — переход из поискового в проверочный требует нового плана (здесь остаётся поисковым).

- [x] **Step 1: Обновить roadmap.md** (исполнено, commit `9a82bc4`)

В `docs/superpowers/roadmap.md` секцию `## ACTIVE` заменить на:

```markdown
## ACTIVE

### OCO-straddle kill-test (idea-02)

Status: план исполняется (`docs/superpowers/plans/2026-09-03-oco-straddle.md`).
Предрегистрированный четырёхступенчатый поиск прибыльной амплитудной OCO-системы
(A-потолок → B-каноны → C-калибровка входа → D-адаптивный выход)
на окнах замороженного movement-фильтра (simple_combined/H3/top5%/extra_trees_small),
RESEARCH_ONLY / DIAGNOSTIC_ONLY, без `locked_test`.
Бюджет: ~20–25 оценок (Stage C — одна калиброванная логистическая модель входа, не грид).

Next action: исполнение плана по задачам; вердикты — по разделу exit_decisions плана.
```

- [x] **Step 2: Commit** (исполнено, commit `9a82bc4`)

```bash
git add docs/superpowers/roadmap.md
git commit -m "Register OCO-straddle kill-test as ACTIVE track (idea-02)"
```

**Обязательные проверки:** один ACTIVE за раз (roadmap правило 1); новый план имеет поля `depends_on/blocks/exit_decisions/locked_test_policy`.

**Критерий завершения:** `roadmap.md` содержит единственный ACTIVE «OCO-straddle» и не хранит историю завершённых этапов.

---

### Task 1: Валидация замороженного контракта и загрузчик frozen_loader.py

**Files:**
- Create: `statistics/oco_straddle/frozen_loader.py`
- Test: `tests/test_oco_straddle_frozen_loader.py`

**Interfaces:**
- Consumes: `ML/reports/entry_based_movement_filter_freeze.json` (sha256 `52c3340150dde391e94db3d9023150275d94777ac76da6647505b4741155abaa`), `ML/reports/entry_based_movement_filter.json` (hash `b72f088c...`, он же `source_movement_filter_hash`), `ML/reports/entry_based_amplitude_movement.json` (hash `b79c7cc6...`), `ML/reports/entry_based_movement_filter_freeze_scores.csv` (с колонками `split,split_row_id,time,year,score,entry_movement_3,selected`), `*_score_cutoffs.csv`, `*_yearly.csv`, `*_random_baseline.csv`.
- Produces: `load_frozen_artifacts(base_dir) -> dict` (проверенные `rule_hash 56361f121...`, `frozen_config_hash ee2701d..., contract_status.status==PASS`, `locked_test==not_opened`, `FROZEN_RULE` дословно); `load_selected_windows(split_filter) -> pd.DataFrame` (окна где `selected=true`, отсортированы по `time`; колонки — как в источнике: `split,split_row_id,time,year,score,entry_movement_3,selected` — ATR/close там НЕТ (аудит В3); ATR/close джойнятся вызывающим кодом из того же OHLC по `time`: ATR исполнения = `atr14`, close = `close` — контракт зафиксирован здесь, а не молча); `validate_oco_splits(artifacts) -> list[str]` (failures по `freeze_gate_failures`); `get_frozen_cutoffs() -> dict[split, float]`.

**Методология:** `00-research-management` (гипотеза и gate фиксируются до запуска, `origin_bias` — выбор правила подсмотрен на `val_select 2021-2023`, `locked_test` не используется), `06-temporal-split` (границы train/val_select/val_eval/disclosure, embargo 24h, sample_size_gate), `A1-checklist-dev` (contract validation до обучения).

- [ ] **Step 1: Написать падающие тесты**

```python
# tests/test_oco_straddle_frozen_loader.py
import importlib.util, sys
from pathlib import Path
import pandas as pd

_MOD = Path(__file__).resolve().parents[1] / "statistics" / "oco_straddle" / "frozen_loader.py"
_spec = importlib.util.spec_from_file_location("frozen_loader", _MOD)
frozen_loader = importlib.util.module_from_spec(_spec)
sys.modules["frozen_loader"] = frozen_loader
_spec.loader.exec_module(frozen_loader)

def test_frozen_rule_hash_matches_canonical():
    a = frozen_loader.load_frozen_artifacts(Path("."))
    assert a["rule_hash"] == "56361f12104b55c4cac6bd04426349f71d8944c139563a8c9b68d3b25e97deaf"
    assert a["frozen_config_hash"] == "ee2701d0566e910e8a0fb10c6d4f5a8916d2b4e5b903e9dc50f39354344e86b6"
    assert a["contract_status"]["status"] == "PASS"
    assert a["locked_test"] == "not_opened"
    assert a["frozen_rule"]["profile"] == "simple_combined"
    assert a["frozen_rule"]["selected_fraction"] == 0.05

def test_selected_windows_only_val_eval_is_oos():
    dfs = frozen_loader.load_selected_windows(split_filter="val_eval")
    # из freeze.json val_eval selected_n=333
    assert len(dfs) == 333
    assert set(dfs["split"].unique()) == {"val_eval"}
    assert dfs["selected"].all()
    assert dfs["time"].is_monotonic_increasing

def test_validate_splits_no_failures():
    arts = frozen_loader.load_frozen_artifacts(Path("."))
    fails = frozen_loader.validate_oco_splits(arts)
    assert fails == []  # все freeze-гейты уже PASS в отчёте 2026-07-08

def test_cutoffs_are_pre_registered():
    cuts = frozen_loader.get_frozen_cutoffs()
    # значения из entry_based_movement_filter_freeze_score_cutoffs.csv (в freeze.json ключ score_cutoffs = null)
    assert abs(cuts["val_select"] - 9.01539654586606) < 1e-9
    assert abs(cuts["val_eval"] - 14.313095375478142) < 1e-9
    assert abs(cuts["train"] - 7.77124142635351) < 1e-9

def test_random_baseline_lift_is_far_below_frozen():
    arts = frozen_loader.load_frozen_artifacts(Path("."))
    rb = arts["random_baseline"]
    assert rb["p95_movement_lift"] < 1.15
    assert arts["validation_metrics"]["val_eval"]["movement_lift"] > 2.0
```

- [ ] **Step 2: Запустить — убедиться что падают**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_frozen_loader.py -q`
Expected: FAIL (нет модуля).

- [ ] **Step 3: Реализовать frozen_loader.py**

```python
# statistics/oco_straddle/frozen_loader.py
from __future__ import annotations
import hashlib, json
from pathlib import Path
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
FREEZE_JSON = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze.json"
SCORES_CSV = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_scores.csv"
SELECTED_CSV = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_selected_rows.csv"
CUTOFFS_CSV = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_score_cutoffs.csv"
YEARLY_CSV = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_yearly.csv"
RANDOM_CSV = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_random_baseline.csv"

FROZEN_RULE_EXPECTED = {
    "profile": "simple_combined",
    "model_key": "extra_trees_small",
    "horizon": 3,
    "target_family": "entry_movement",
    "threshold_type": "top_fraction",
    "selected_fraction": 0.05,
    "score_aggregation": "median_across_rerun_seeds",
    "seeds": [42, 43, 44],
}

def _sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1<<20), b""):
            h.update(chunk)
    return h.hexdigest()

def _resolve(base_dir: Path, p: Path) -> Path:
    """CSV/JSON-константы заданы от REPO_ROOT; при явном base_dir пересчитываем их относительно него."""
    return base_dir / p.relative_to(REPO_ROOT)

def load_frozen_artifacts(base_dir: Path = REPO_ROOT) -> dict:
    art = json.loads(_resolve(base_dir, FREEZE_JSON).read_text(encoding="utf-8"))
    # строгая сверка контракта — как в benchmark_entry_based_movement_filter_freeze.py
    assert art["contract_status"]["status"] == "PASS", art["contract_status"]
    assert art["locked_test"] == "not_opened"
    assert art["frozen_rule"] == FROZEN_RULE_EXPECTED
    assert art["rule_hash"] == "56361f12104b55c4cac6bd04426349f71d8944c139563a8c9b68d3b25e97deaf"
    # дополнительно отдать parsed CSV для удобства
    art["_scores_df"] = pd.read_csv(_resolve(base_dir, SCORES_CSV))
    art["_selected_df"] = pd.read_csv(_resolve(base_dir, SELECTED_CSV))
    art["_cutoffs_df"] = pd.read_csv(_resolve(base_dir, CUTOFFS_CSV))
    return art

def load_selected_windows(split_filter: str | None = None) -> pd.DataFrame:
    df = pd.read_csv(SCORES_CSV, parse_dates=["time"])
    sel = df[df["selected"] == True].copy()
    if split_filter is not None:
        sel = sel[sel["split"] == split_filter]
    sel = sel.sort_values("time").reset_index(drop=True)
    return sel

def get_frozen_cutoffs() -> dict[str, float]:
    df = pd.read_csv(CUTOFFS_CSV)
    # scope==split
    sub = df[df["scope"] == "split"]
    return {row["split"]: float(row["score_cutoff"]) for _, row in sub.iterrows()}

def validate_oco_splits(artifacts: dict) -> list[str]:
    from ML.baseline.benchmark_entry_based_movement_filter_freeze import freeze_gate_failures
    metrics = {**artifacts.get("validation_metrics", {}), **artifacts.get("disclosure_metrics", {}),
               "score_cutoff_diagnostics": artifacts.get("score_cutoff_diagnostics", {}),
               "random_baseline": artifacts.get("random_baseline", {})}
    return freeze_gate_failures(metrics)
```

- [ ] **Step 4: Запустить тесты — PASS**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_frozen_loader.py -q`
Expected: PASS (5 тестов).

- [ ] **Step 5: Commit**

```bash
git add statistics/oco_straddle/frozen_loader.py tests/test_oco_straddle_frozen_loader.py
git commit -m "Add frozen movement filter loader for OCO straddle (idea-02)"
```

**Обязательные проверки (00, 06, A1):** `contract_status==PASS`, `locked_test==not_opened`, `rule_hash` побайтно, `low_n_disclosure 2026 (disclosure_only)` не используется для выбора, `val_eval` уже проходит `selected_n≥300`, `yearly selected_n≥50`, `movement_lift` пороги — всё проверено до запуска OCO; любое отклонение → `ABORT_CONTRACT_FAIL`.

**Критерий завершения:** загрузчик проходит 21 существующий freeze-тест + 5 новых; артефакты читаются, `selected` окна доступны для Stage A/B без переоценки.

---

### Task 2: Верификация данных, OHLC-выравнивание и проверка ATR

**Files:**
- Create: `statistics/oco_straddle/check_data.py`
- Test: `tests/test_oco_straddle_check_data.py`

**Interfaces:**
- Consumes: `DATA/Nero_train_labeled.csv` etc. + `MT/MQL4/Files/XAUUSD_*OHLC.csv` или `MT/MQL4/Files/H1/*.csv` (OHLC для исполнения), `ML/reports/entry_based_movement_filter_freeze_scores.csv` (время окон). Три разные ATR-роли (аудит У6, единицы не смешивать): геометрия сделок и MFE/MAE-статистика — `atr14` того же OHLC (p50≈3.4); quiet-ratio — Nero `ATR` (Atr.Slow) / `fractal_atr` (idx 21); таргет Stage C — Nero `ATR` (p50≈3.0). Масштабы близки (×1.1), эквивалентность не предполагается — раскрыто в Limitations отчёта.
- Produces (аудит В4: имена строго по коду, без несуществующих функций): `check_oco_data() -> dict` с `coverage` (total_n/selected_n по сплитам), `daily_top5_sample` (покрытие дневного топ-5% — инлайн-блок вместо отдельной `compute_daily_top5_coverage`), `ohlc_rows`, `ohlc_path`, `quiet_stats` + `quiet_recommended_x` + `quiet_status` (инлайн-блок «затишья» вместо отдельной `atr_ratio_stats`; `ratio = ATR_long/ATR_short`, `x ∈ {1.15,1.2,1.25,1.3}`, выбор где `share 5–20%` и прогноз `N_val_eval ≥ 100`), `entry_match_rate` (доля selected-окон с OHLC-баром; гейт ≥0.99 — preflight 07-02), `duplicate_time_keys` (`{ohlc, scores}`; гейт `ohlc==0`; дубли в scores — легитимные разные события одного бара, ~3557, раскрытие не провал; НЕ `time_position_mismatches` из 07-02 — там другая семантика: source_row_idx↔time alignment), `warnings` (в т.ч. число баров scores вне среза OHLC), `param_stats` (`n_triggered/n_clean/d_star/exits/hazard/skipped`) + `param_stats_status` (`OK`/`DIAGNOSTIC_ONLY`/`SKIPPED_NO_PAST`/`ABORT_NO_TRIGGERS`); `validate_entry_time_contract(scores, ohlc) -> dict` (`warnings` + `missing_n`; полный term-контракт `feature_time ≤ ... ≤ entry_open` проверяется наличием бара сигнала и исполнением строго на `open[t+1+]` в stage_b — раскрыто здесь, а не обещано строкой); `atr_missing_rate(df) -> float`; `load_quiet_ratio(...) -> Series|None`; `compute_trigger_mfe_mae(windows, ohlc, d_grid, horizon_bars, spread, slippage) -> pd.DataFrame` (**статистика параметров, только train+val_select**: для каждого сработавшего окна MFE/MAE от цены триггера по сработавшей ноге, в единицах ATR; отличие от `API/signal_research.py` — там MFE/MAE от `close[t]` по стороне направленного сигнала, здесь — от `trigger ± d·ATR` по сработавшей ноге стрэддла; TTL=H first-touch, окно entry-anchored, `exec_idx` в записи, `df.attrs["skipped"]` со счётчиками); `isotonic_breakout_curve(mfe_mae_df) -> (curve, d_star)` (хвостовые P(MFE_net>0 | пробой>k), k в ATR 0.3–2.0 шаг 0.1; `d_star` = минимальный k где Wilson-низ >0 и доля ≥10%); `hazard_continuation_curve(df, bars=[1,2,3,6]) -> dict` (entry-anchored доли продолжения; timeout = первый бар где hazard <10%); `summarize_exit_stats(df) -> dict` (`SL = q90 MAE будущих победителей`, `TP = медиана MFE победителей`, оба в ATR); CLI-отчёт `DATA/oco_straddle/data_check.json` (+ `mfe_mae.csv`, `isotonic.csv`, `hazard.json` — вход для выбора канонов Task 4).

**Методология:** `01-raw-data-inventory` (источник, формат, producer, момент доступности полей), `03-feature-contract-leakage` (feature contract, future-derived, online mismatch), `02-data-pipeline` (эмбарго, нормализация построчно), `06-temporal-split` (embargo 24h уже в freeze-config). Если `check_data.py` из pair-spread уже есть — переиспользовать паттерн потоковой проверки.

- [ ] **Step 1: Написать падающие тесты**

```python
# tests/test_oco_straddle_check_data.py
import importlib.util, sys
from pathlib import Path
import pandas as pd

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/check_data.py"
_spec = importlib.util.spec_from_file_location("check_data", _MOD)
mod = importlib.util.module_from_spec(_spec)
sys.modules["check_data"] = mod
_spec.loader.exec_module(mod)

def test_time_alignment_basic(tmp_path):
    # синтетика: 3 окна, одно без OHLC-бара
    scores = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00","2023-01-02 01:00","2023-01-02 02:00"]), "selected":[True,True,True]})
    ohlc = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00","2023-01-02 01:00"]), "open":[1,1], "high":[2,2], "low":[0.9,0.9], "close":[1.5,1.5], "ATR":[0.5,0.5]})
    res = mod.validate_entry_time_contract(scores, ohlc)
    assert "missing_ohlc_bar" in res["warnings"]

def test_atr_missing_flags(tmp_path):
    df = pd.DataFrame({"ATR":[0.5, None, 0.0]})
    assert mod.atr_missing_rate(df) > 0.3

def test_ohlc_time_join_real_smoke():
    # K3: на реальных файлах time в scores = datetime64, в OHLC = object.
    # Тест ловит dtype-mismatch join, который синтетика (обе стороны datetime) не видит.
    # Аудит К5 (измерено 2026-09-21): 141 бар scores отсутствует в H1-экспорте, но ВСЕ
    # selected-окна покрыты (missing среди selected == 0) — гейтим только selected.
    import pytest
    p = Path("MT/MQL4/Files/XAUUSD_H1_OHLC.csv")
    if not p.exists():
        pytest.skip("no ohlc")
    scores = pd.read_csv("ML/reports/entry_based_movement_filter_freeze_scores.csv", parse_dates=["time"])
    ohlc = pd.read_csv(p, sep=";", parse_dates=["time"])
    res = mod.validate_entry_time_contract(scores[scores["selected"] == True], ohlc)
    assert res["missing_n"] == 0
    res_all = mod.validate_entry_time_contract(scores, ohlc)
    assert res_all["missing_n"] > 0  # несSelected-бары вне среза OHLC — раскрываются в warnings
    assert "missing_ohlc_bar" in res_all["warnings"]

def test_check_oco_data_smoke():
    # smoke на реальных артефактах — требует наличия файлов, иначе skip
    import pytest
    if not Path("ML/reports/entry_based_movement_filter_freeze_scores.csv").exists():
        pytest.skip("no freeze scores")
    res = mod.check_oco_data()
    assert "val_eval" in res["coverage"]
    assert res["coverage"]["val_eval"]["selected_n"] == 333  # аудит К3: ключ coverage

def test_trigger_mfe_mae_from_trigger_not_close():
    # B7: MFE/MAE меряются от цены ТРИГГЕРА по сработавшей ноге, а не от close[t].
    # entry=100 ATR=10 d=0.5 => upper=105; бар t+1 high=110 low=104, выход t+3 open=108.
    # BUY-нога, окно удержания t+1..t+3 (horizon=3, entry-anchored; exec=t+1):
    # MFE=(110-105)/10=0.5 ATR, MAE=(105-min(104,103,102))/10=0.3 ATR (а не от 100!).
    # Семантика зафиксирована (аудит К4): MAE/MFE на ПОЛНОМ окне удержания — логично для SL.
    import pandas as pd
    times = pd.date_range("2023-01-02", periods=6, freq="h")
    ohlc = pd.DataFrame({"time": times, "open":[100,101,102,103,104,108],
                         "high":[101,110,109,108,107,109], "low":[99,104,103,102,101,107],
                         "close":[100,106,105,104,103,108], "ATR":[10]*6})
    wins = pd.DataFrame({"time":[times[0]], "close":[100.0], "ATR":[10.0]})
    df = mod.compute_trigger_mfe_mae(wins, ohlc, d_grid=(0.5,), horizon_bars=3)
    assert len(df) == 1 and df.loc[0,"side"] == "BUY"
    assert abs(df.loc[0,"mfe_atr"] - 0.5) < 1e-9
    assert abs(df.loc[0,"mae_atr"] - 0.3) < 1e-9

def test_trigger_mfe_mae_ttl_first_touch():
    # K7: касания на t+1 нет, первое касание upper на t+2 → exec_idx=2, окно удержания 2..5.
    import pandas as pd
    times = pd.date_range("2023-01-02", periods=7, freq="h")
    ohlc = pd.DataFrame({"time": times, "open":[100,101,102,103,104,105,106],
                         "high":[101,101,106,107,108,109,110], "low":[99,99,100,101,102,103,104],
                         "close":[100,101,103,104,105,106,107], "ATR":[10]*7,
                         "atr14":[10]*7})
    wins = pd.DataFrame({"time":[times[0]]})  # без ATR/close: явный join даёт atr14/close (аудит К2)
    df = mod.compute_trigger_mfe_mae(wins, ohlc, d_grid=(0.5,), horizon_bars=3)
    assert len(df) == 1 and df.loc[0,"side"] == "BUY" and int(df.loc[0,"exec_idx"]) == 2
    assert abs(df.loc[0,"mfe_atr"] - 0.3) < 1e-9  # max high 2..4 =108, (108-105)/10
    assert abs(df.loc[0,"mae_atr"] - 0.5) < 1e-9  # min low 2..4 =100, (105-100)/10

def test_trigger_mfe_mae_empty_is_not_silent():
    # K2: все окна без ATR и без atr14 → пустой df + счётчики (вызывающий код даёт ABORT).
    import pandas as pd
    times = pd.date_range("2023-01-02", periods=4, freq="h")
    ohlc = pd.DataFrame({"time": times, "open":[1]*4, "high":[2]*4, "low":[0.9]*4, "close":[1.5]*4})
    wins = pd.DataFrame({"time":[times[0]]})
    df = mod.compute_trigger_mfe_mae(wins, ohlc, d_grid=(0.5,), horizon_bars=3)
    assert df.empty and df.attrs["skipped"]["missing_atr"] == 1

def test_isotonic_curve_monotone_and_selects_d():
    # isotonic-кривая монотонна; d = минимальный k с нижней границей Wilson-CI >0 и долей ≥10%
    import pandas as pd, numpy as np
    rng = np.random.default_rng(0)
    # синтетика: чем больше пробой, тем выше шанс MFE_net>0
    brk = np.concatenate([rng.uniform(0.3,0.8,200), rng.uniform(1.2,2.0,200)])
    win = (rng.random(400) < (brk - 0.3) / 2.0).astype(int)
    df = pd.DataFrame({"breakout_atr": brk, "mfe_net_win": win})
    curve, d_star = mod.isotonic_breakout_curve(df)
    assert (curve["p_win"].diff().dropna() >= -1e-9).all()  # монотонность
    assert 0.3 <= d_star <= 2.0

def test_hazard_curve_selects_timeout():
    # hazard падает с удержанием; timeout = первый бар где hazard <10%
    import pandas as pd
    df = pd.DataFrame({"bars_held":[1]*100+[2]*100+[3]*100+[6]*100,
                       "continued":[1]*80+[0]*20 + [1]*40+[0]*60 + [1]*5+[0]*95 + [1]*2+[0]*98})
    hz = mod.hazard_continuation_curve(df)
    assert hz["timeout_bars"] == 3
    assert hz["hazard"][0] > hz["hazard"][-1]
```

- [ ] **Step 2: Запустить — FAIL**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_check_data.py -q`
Expected: FAIL.

- [ ] **Step 3: Реализовать check_data.py**

```python
# statistics/oco_straddle/check_data.py
from __future__ import annotations
import json, math
from pathlib import Path
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
SCORES = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_scores.csv"
OHLC_CANDIDATES = [
    REPO_ROOT / "MT/MQL4/Files/XAUUSD_H1_OHLC.csv",
    REPO_ROOT / "DATA/XAUUSD_H1_OHLC.csv",
]

# Издержки round-trip в единицах цены (аудит К1, 2026-09-21: bare spread/slippage в
# check_oco_data давали NameError — теперь единый источник для вызова статистики и hazard-блока).
# Тот же canonical-набор что в stage_a/stage_b (модули плоские, константы не шарятся между файлами).
SPREAD_CANON = 0.4
SLIPPAGE = 0.2

def atr_missing_rate(df: pd.DataFrame, col: str = "ATR") -> float:
    if col not in df.columns:
        return 1.0
    if len(df) == 0:
        return 1.0
    # доля строк, где ATR отсутствует ИЛИ неположителен (единая маска, а не OR двух скаляров)
    return float((df[col].isna() | (df[col] <= 0)).mean())

def validate_entry_time_contract(scores: pd.DataFrame, ohlc: pd.DataFrame) -> dict:
    warnings = []
    if ohlc is None or ohlc.empty:
        warnings.append("missing_ohlc")
        return {"warnings": warnings}
    # join по времени сигнала -> следующий бар open
    missing = set(scores["time"]) - set(ohlc["time"])
    if missing:
        warnings.append("missing_ohlc_bar")
    return {"warnings": warnings, "missing_n": len(missing)}

def load_quiet_ratio(nero_path: Path = REPO_ROOT / "MT/MQL4/Files/Nero_XAUUSD.csv") -> pd.Series | None:
    """ratio = ATR_long(`ATR`, Atr.Slow) / ATR_short(`fractal_atr`, idx 21 в fractal0).

    Возвращает только train+val_select (time <= 2023-01-01). None, если источник недоступен.
    Контракт формата (проверен 2026-09-19 на реальных данных): raw Nero — 22 поля (idx 0-21,
    последнее = FractalAtr, shift отсутствует), labeled — 23 поля (shift добавлен как idx 22).
    idx 21 = fractal_atr в обеих раскладках (p50 ratio ATR/fractal_atr ≈ 0.94, NaN fractal_atr = 0;
    аудит У1: «p50=0.90» читалось как статистика самого fractal_atr — исправлено).
    Guard ниже делает сдвиг формата явной ошибкой вместо молчаливого мусора.
    """
    if not nero_path.exists():
        return None
    df = pd.read_csv(nero_path, sep=";", usecols=["time", "ATR", "fractal0"])
    df["time"] = pd.to_datetime(df["time"], format="%Y.%m.%d %H:%M")
    parts = df["fractal0"].astype(str).str.split(":")
    n_fields = parts.str.len()
    if not n_fields.isin([22, 23]).all():
        raise ValueError(f"fractal0 format contract broken: field counts {sorted(n_fields.unique())} not in {{22,23}}")
    df["fractal_atr"] = pd.to_numeric(parts.str[21], errors="coerce")
    if df["fractal_atr"].isna().mean() > 0.01:
        raise ValueError(f"fractal_atr (idx 21) NaN rate {df['fractal_atr'].isna().mean():.3f} > 0.01 — idx сдвинулся?")
    ratio = (df["ATR"] / df["fractal_atr"]).replace([np.inf, -np.inf], np.nan).dropna()
    ratio.index = df.loc[ratio.index, "time"]
    return ratio[ratio.index <= pd.Timestamp("2023-01-01")]

def compute_trigger_mfe_mae(windows: pd.DataFrame, ohlc: pd.DataFrame, d_grid=(0.5, 1.0, 1.5),
                            horizon_bars: int = 6, spread: float = 0.4, slippage: float = 0.2) -> pd.DataFrame:
    """MFE/MAE от цены ТРИГГЕРА по сработавшей ноге (в ATR). Только для статистики параметров.

    Отличие от API/signal_research.py (MFE/MAE от close[t] по стороне направленного сигнала):
    здесь вход — trigger = close[t] ± d·ATR, нога — сработавшая (high>=upper → BUY).
    Whipsaw (обе ноги в баре t+1): запись дублируется по обеим ногам с флагом whipsaw=true —
    для статистики это два условных исхода, выбор худшего делает только stage_b.
    Считать ТОЛЬКО на train+val_select (time <= 2023-01-01); вызов на val_eval запрещён
    до заморозки канонов (проверяется вызывающим кодом через max(windows.time)).
    TTL ордера = horizon_bars (amendment К7, 2026-09-21): ордер живёт бары t+1..t+H,
    срабатывает первое касание любой ноги; вторая нога снимается OCO. Касание обеих ног
    на ОДНОМ exec-баре — whipsaw (разбор в stage_b); касания на РАЗНЫХ барах — побеждает
    первое по времени (пессимизм не нужен). MFE/MAE меряются от цены триггера за H баров
    ПОСЛЕ exec-бара (entry-anchored — период удержания, согласован со stage_b timeout).
    """
    o = ohlc.copy()
    o["time"] = pd.to_datetime(o["time"])
    o = o.sort_values("time").reset_index(drop=True)
    idx = {t: i for i, t in enumerate(o["time"])}
    recs = []
    skipped = {"missing_time": 0, "missing_atr": 0, "missing_close": 0, "no_trigger_in_TTL": 0}
    for _, w in windows.iterrows():
        t = pd.to_datetime(w["time"])
        if t not in idx:
            skipped["missing_time"] += 1
            continue
        i = idx[t]
        # ATR (аудит К2): явный приоритет — колонка окна → atr14 того же OHLC (единицы
        # исполнения, согласованные со stage_b) → пропуск со счётчиком. Молчаливого nan нет.
        if "ATR" in w and pd.notna(w["ATR"]) and float(w["ATR"]) > 0:
            atr = float(w["ATR"])
        else:
            aval = o.loc[i, "atr14"] if "atr14" in o.columns else None
            if aval is None or pd.isna(aval) or float(aval) <= 0:
                skipped["missing_atr"] += 1
                continue
            atr = float(aval)
        if "close" in w and pd.notna(w["close"]):
            base = float(w["close"])
        elif "close" in o.columns and pd.notna(o.loc[i, "close"]):
            base = float(o.loc[i, "close"])
        else:
            skipped["missing_close"] += 1
            continue
        for d in d_grid:
            upper, lower = base + d * atr, base - d * atr
            # TTL-поиск exec-бара: первое касание в t+1..t+H (amendment К7)
            exec_j, hit_up, hit_dn = None, False, False
            for j in range(i + 1, min(i + 1 + horizon_bars, len(o))):
                hu, hd = o.loc[j, "high"] >= upper, o.loc[j, "low"] <= lower
                if hu or hd:
                    exec_j, hit_up, hit_dn = j, bool(hu), bool(hd)
                    break
            if exec_j is None:
                skipped["no_trigger_in_TTL"] += 1
                continue
            bar = o.loc[exec_j]
            win = o.iloc[exec_j: exec_j + horizon_bars]  # entry-anchored удержание
            if win.empty:
                continue
            sides = []
            if hit_up:
                sides.append("BUY")
            if hit_dn:
                sides.append("SELL")
            for side in sides:
                trig = upper if side == "BUY" else lower
                if side == "BUY":
                    mfe = (float(win["high"].max()) - trig) / atr
                    mae = (trig - float(win["low"].min())) / atr
                else:
                    mfe = (trig - float(win["low"].min())) / atr
                    mae = (float(win["high"].max()) - trig) / atr
                # пробой за уровень — глубина захода за триггер на exec-баре
                brk = ((float(bar["high"]) - trig) / atr) if side == "BUY" else ((trig - float(bar["low"])) / atr)
                recs.append({"time": t, "d": d, "side": side, "whipsaw": bool(hit_up and hit_dn),
                             "trigger_price": trig, "atr": atr, "exec_idx": int(exec_j),
                             "mfe_atr": mfe, "mae_atr": mae,
                             "mfe_net_win": int(mfe * atr - (spread + slippage) > 0),
                             "breakout_atr": brk})
    out = pd.DataFrame(recs)
    out.attrs["skipped"] = skipped
    return out

def _wilson_lower(k: int, n: int, z: float = 1.0) -> float:
    """Нижняя граница Wilson CI доли (z=1.0 ≈ 68%, консервативно для малой выборки)."""
    if n == 0:
        return 0.0
    p = k / n
    denom = 1 + z * z / n
    return (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / denom

def isotonic_breakout_curve(df: pd.DataFrame, k_min: float = 0.3, k_max: float = 2.0,
                            step: float = 0.1, min_share: float = 0.10) -> tuple[pd.DataFrame, float]:
    """Монотонная P(MFE_net>0 | пробой>k). d* = минимальный k где Wilson-низ >0 и доля ≥10%.

    IsotonicRegression (sklearn, уже в окружении) вместо KNN: глобальная монотонная кривая
    без метрики расстояния и без 5.6 тыс. неявных оценок per-window argmax. Побаровую
    адаптивность d (kNN) — только отдельной стадией, если глобалка жива (см. Task 6).
    """
    from sklearn.isotonic import IsotonicRegression
    ks = np.arange(k_min, k_max + 1e-9, step).round(2)
    x = df["breakout_atr"].to_numpy()
    y = df["mfe_net_win"].to_numpy()
    # Хвостовые доли P(win | breakout>k), а НЕ локальный E[y|x=k]: для выбора d нужен
    # именно хвост («пробой глубже k»). Хвостовая средняя монотонной функции монотонна,
    # поэтому сглаживаем хвостовые доли isotonic-регрессией с весами n — тест монотонности держится.
    tail_p, tail_n, tail_w = [], [], []
    for k in ks:
        m = x > k
        n, wins = int(m.sum()), int(y[m].sum())
        tail_p.append(wins / n if n else 0.0)
        tail_n.append(n)
        tail_w.append(wins)
    ir = IsotonicRegression(out_of_bounds="clip").fit(ks, np.array(tail_p),
                                                      sample_weight=np.maximum(tail_n, 1))
    rows = []
    n_total = len(df)
    for k, tp, n, wins in zip(ks, tail_p, tail_n, tail_w):
        rows.append({"k": float(k), "p_win": float(ir.predict([k])[0]),
                     "p_win_raw": float(tp),
                     "share": n / n_total if n_total else 0.0,
                     "n": n, "wilson_low": _wilson_lower(wins, n)})
    curve = pd.DataFrame(rows)
    cand = curve[(curve["wilson_low"] > 0) & (curve["share"] >= min_share)]
    d_star = float(cand["k"].min()) if not cand.empty else float(ks[len(ks) // 2])
    return curve, d_star

def hazard_continuation_curve(df: pd.DataFrame, bars: list[int] | None = None,
                              floor: float = 0.10) -> dict:
    """Hazard продолжения: доля сделок с благоприятным движением через n баров.

    Вход df: колонки bars_held, continued (1/0). Выход timeout = первый бар где hazard <10%.
    Nonparametric (доли), без оценивания плотностей/энтропий: та же интуиция «движение
    иссякло», но реализуемо на сотнях сделок. Цензура таймаута учтена конструкцией:
    continued=0 включает и разворот, и незавершение — консервативно для timeout.
    """
    bars = bars or [1, 2, 3, 6]
    hz = []
    for b in bars:
        sub = df[df["bars_held"] == b]["continued"]
        hz.append(float(sub.mean()) if len(sub) else 0.0)
    timeout = next((b for b, h in zip(bars, hz) if h < floor), bars[-1])
    return {"bars": bars, "hazard": hz, "timeout_bars": int(timeout)}

def summarize_exit_stats(df: pd.DataFrame) -> dict:
    """SL/TP из распределения ПОБЕДИТЕЛЕЙ (mfe_net_win==1), замер от триггера, в ATR.

    BestPractice (Van Tharp): SL = q90 MAE победителей — 90% будущих победителей такой
    откат переживают (знак исправлен: низкий перцентиль 10–25% выбил бы 75–90% сделок).
    TP = медиана MFE победителей. Считать только на train+val_select.
    """
    w = df[df["mfe_net_win"] == 1]
    if w.empty:
        return {"SL_atr": 1.5, "TP_atr": 2.0, "n_winners": 0, "status": "NO_WINNERS_FALLBACK"}
    return {"SL_atr": float(w["mae_atr"].quantile(0.90)),
            "TP_atr": float(w["mfe_atr"].median()),
            "n_winners": int(len(w)), "status": "OK"}

def check_oco_data() -> dict:
    scores = pd.read_csv(SCORES, parse_dates=["time"])
    cov = {}
    for split in ["train","val_select","val_eval","low_n_disclosure"]:
        sub = scores[scores["split"] == split]
        cov[split] = {"total_n": int(len(sub)), "selected_n": int((sub["selected"]==True).sum())}
    # дневной топ-5% покрытие
    scores["date"] = pd.to_datetime(scores["time"]).dt.date
    daily_cov = {}
    for date, grp in scores.groupby("date"):
        n = len(grp)
        # Порог n>=20 исправлен ДО первого прогона (документированное решение 2026-09-19):
        # в scores.csv медиана 10 строк/сутки, max 16 (val_eval), дней с n>=20 нет ни в одном
        # split кроме train (33 из 3835) — порог 20 обнулял дневную ветку. n>=10 покрывает
        # 452 из 636 дней val_eval.
        k = max(1, int(math.ceil(0.05 * n))) if n >= 10 else 0
        daily_cov[str(date)] = {"n": n, "k": k}
    # найти первый существующий OHLC
    ohlc_path = next((p for p in OHLC_CANDIDATES if p.exists()), None)
    res = {"coverage": cov, "daily_top5_sample": {"dates": len(daily_cov), "avg_k": float(sum(v["k"] for v in daily_cov.values())/len(daily_cov)) if daily_cov else 0}, "ohlc_path": str(ohlc_path) if ohlc_path else None}
    if ohlc_path:
        # XAUUSD-экспорты MT идут с разделителем ';'; time парсится в datetime,
        # чтобы ключи join совпадали с `scores` (иначе object vs datetime64 → join даёт ноль совпадений).
        ohlc = pd.read_csv(ohlc_path, sep=";", parse_dates=["time"])
        res["ohlc_rows"] = int(len(ohlc))
        # «Затишье»: ratio = ATR_long / ATR_short. Источник зафиксирован — Nero_XAUUSD.csv:
        #   ATR_long = `ATR` (Atr.Slow), ATR_short = `fractal_atr` (idx 21 в fractal0)
        #   (docs/dataset_description.md:21,72 — строка 21: ATR=Atr.Slow; строка 72: fractal_atr idx 21).
        #   В `XAUUSD_*_OHLC.csv` этих колонок нет (есть atr14).
        # Распределение строится только на train+val_select (time <= 2023-01-01), чтобы не подсматривать OOS.
        # Ветка не пропускается молча: статус пишется в data_check.json.
        ratio = load_quiet_ratio()
        if ratio is None or ratio.empty:
            res["quiet_status"] = "SOURCE_MISSING_NERO"
        else:
            # x_grid исправлена ДО первого прогона (документированное решение 2026-09-19, PnL не просматривался):
            # старая сетка {1.5,2.0,2.5,3.0} на реальном pre-OOS распределении (N=53821, p50=0.94, p95=1.38,
            # p99=1.65) давала доли 2.1%/0.3%/0.2%/0.02% — вне полосы 5-20%, ветка была мертва до запуска.
            # Новая сетка: доли 17.0%/13.0%/9.5%/7.5% (все в полосе).
            x_grid = [1.15, 1.2, 1.25, 1.3]
            total = cov.get("val_eval", {}).get("total_n", 6646)
            res["quiet_stats"] = {str(x): {"share_pre_oos": float((ratio > x).mean()),
                                           "N_val_eval_est": int(round((ratio > x).mean() * total))}
                                  for x in x_grid}
            # x фиксируется по доле на pre-OOS; N_val_eval — прогноз достаточности, не критерий отбора на val_eval
            candidates = [x for x in x_grid if 0.05 <= (ratio > x).mean() <= 0.20
                          and (ratio > x).mean() * total >= 100]
            res["quiet_recommended_x"] = min(candidates, key=lambda x: abs((ratio > x).mean() - 0.10)) if candidates else None
            res["quiet_status"] = "OK" if candidates else "DIAGNOSTIC_ONLY"
        # --- статистика параметров для канонов Task 4: ТОЛЬКО train+val_select, time<=2023-01-01 ---
        # ATR/close джойнятся ЯВНО из того же OHLC (atr14/close по time) до вызова —
        # scores.csv их не содержит (аудит В3). Единицы статистики = единицы исполнения (У6).
        # entry_match_rate — метрика preflight 07-02 (аудит В4). Duplicate-метрика — НЕ
        # time_position_mismatches из 07-02 (там семантика: source_row_idx↔time alignment,
        # analyze_regression_updn_already_moved_audit.py:266-280); дубли time в scores.csv —
        # легитимные разные фрактальные события одного бара (3557 шт., измерено 2026-09-21;
        # A3: «duplicate timestamps ... разные события одного бара») — гейт только на OHLC.
        sel_all = scores[scores["selected"] == True]
        res["entry_match_rate"] = float(sel_all["time"].isin(ohlc["time"]).mean()) if len(sel_all) else 0.0
        res["duplicate_time_keys"] = {"ohlc": int(ohlc["time"].duplicated().sum()),
                                      "scores": int(scores["time"].duplicated().sum())}
        overall_missing = set(scores["time"]) - set(ohlc["time"])
        res["warnings"] = []
        if overall_missing:
            # 141 бар scores отсутствует в H1-экспорте (измерено 2026-09-21, все selected покрыты);
            # разные барные срезы источников — раскрытие для Limitations отчёта.
            res["warnings"].append(f"overall_missing_ohlc_bars={len(overall_missing)}")
        past = scores[(scores["split"].isin(["train", "val_select"])) & (scores["selected"] == True)]
        past = past[past["time"] <= pd.Timestamp("2023-01-01")]
        if ohlc_path is None or past.empty:
            res["param_stats_status"] = "SKIPPED_NO_PAST"
        else:
            ohlc_small = ohlc[["time", "close", "atr14"]].copy()
            ohlc_small["time"] = pd.to_datetime(ohlc_small["time"])
            past_j = past[["time"]].merge(ohlc_small, on="time", how="left").rename(
                columns={"close": "close", "atr14": "ATR"})
            mm = compute_trigger_mfe_mae(past_j, ohlc, d_grid=(0.5, 1.0, 1.5), horizon_bars=6,
                                         spread=SPREAD_CANON, slippage=SLIPPAGE)
            mm_skipped = getattr(mm, "attrs", {}).get("skipped", {})
            if mm.empty:
                # Аудит К2: пустая статистика — громкий ABORT, а не молчаливые константы.
                res["param_stats_status"] = "ABORT_NO_TRIGGERS"
                res["param_stats_skipped"] = mm_skipped
                return res
            mm_nw = mm[~mm["whipsaw"]]  # isotonic/SL/TP — по чистым срабатываниям; whipsaw отдельно
            curve, d_star = isotonic_breakout_curve(mm_nw)
            exits = summarize_exit_stats(mm_nw)
            # hazard entry-anchored: continued_b по close[exec+b] vs триггера net издержек
            ohlc_t = ohlc.copy()
            ohlc_t["time"] = pd.to_datetime(ohlc_t["time"])
            ohlc_t = ohlc_t.sort_values("time").reset_index(drop=True)
            hz_recs = []
            for _, r in mm_nw.iterrows():
                e = int(r["exec_idx"])
                trig = float(r["trigger_price"])
                for b in (1, 2, 3, 6):
                    if e + b >= len(ohlc_t):
                        continue
                    c = float(ohlc_t.loc[e + b, "close"])
                    fav = (c - trig) if r["side"] == "BUY" else (trig - c)
                    hz_recs.append({"bars_held": b,
                                    "continued": int(fav - (SPREAD_CANON + SLIPPAGE) > 0)})
            hz = hazard_continuation_curve(pd.DataFrame(hz_recs)) if hz_recs else \
                {"bars": [1, 2, 3, 6], "hazard": [], "timeout_bars": 6}
            out_dir = REPO_ROOT / "DATA/oco_straddle"
            out_dir.mkdir(parents=True, exist_ok=True)
            mm.to_csv(out_dir / "mfe_mae.csv", index=False)
            curve.to_csv(out_dir / "isotonic.csv", index=False)
            (out_dir / "hazard.json").write_text(json.dumps(hz, indent=2), encoding="utf-8")
            res["param_stats"] = {"n_triggered": int(len(mm)), "n_clean": int(len(mm_nw)),
                                  "d_star": d_star, "exits": exits, "hazard": hz,
                                  "skipped": mm_skipped}
            res["param_stats_status"] = "OK" if exits.get("status") == "OK" else "DIAGNOSTIC_ONLY"
    return res

if __name__ == "__main__":
    out = REPO_ROOT / "DATA/oco_straddle/data_check.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(check_oco_data(), indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"WROTE {out}")
```

- [ ] **Step 4: Запустить тесты — PASS, затем smoke**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_check_data.py -q`
Run: `./.venv/bin/python statistics/oco_straddle/check_data.py`
Expected: `DATA/oco_straddle/data_check.json` создан, `val_eval selected_n==333`.

- [ ] **Step 5: Commit**

```bash
git add statistics/oco_straddle/check_data.py tests/test_oco_straddle_check_data.py
git commit -m "Add OCO data-check: OHLC alignment and ATR coverage"
```

**Обязательные проверки:** `entry_match_rate≥0.99` и `duplicate_time_keys.ohlc==0` (дубли ключей времени в OHLC; гейт только на OHLC — дубли time в scores.csv, ~3557, легитимны: это разные фрактальные события одного бара, A3) считаются в `check_oco_data` и лежат в `data_check.json`; `ATR` (atr14) не нормализуется и доступен на баре сигнала; `warnings` с числом баров вне среза OHLC непуст ожидаемо (141 бар, все non-selected) — это раскрытие, не провал. Примечание: `time_position_mismatches` из preflight `2026-07-02-regression-updn-already-moved-audit.md` — другая метрика (source_row_idx↔time alignment labeled-фрейма, `analyze_regression_updn_already_moved_audit.py:266-280`); к scores↔OHLC join она неприменима и здесь не воспроизводится.

**Проекция N (Q2, семантика TTL=H — amendment К7):** 60.4% выбранных окон `val_eval` идут с зазором <6ч. При ограничении «одна позиция одновременно» greedy non-overlap даёт ≈217 сделок при длительности 3h и ≈145 при 6h из 333 окон; часть окон не даст триггера. Измеренные trigger-доли на 333 окнах val_eval (геометрия, без PnL, первое касание в окне t+1..t+H): размещение от close — d=0.5: 99% (H3) / 100% (H6), d=1.0: 80%/94%, d=1.5: 51%/75%; corridor N=20 за 6 баров — d=0.5: 43%, d=1.0: 34% (corridor-семья даст заметно меньше сделок — учитывать в N-гейте). Для справки (диагностика, не контракт): only-next-bar доли были бы 80%/36%/13%. Whipsaw: в ОКНЕ H3 (обе ноги сработали где-то в t+1..t+3) — d=0.5: 37.5%, d=1.0: 7.5%, d=1.5: 1.2%; на EXEC-баре (обе ноги в баре срабатывания — именно этот случай покрывает пессимистичный контракт) — d=0.5: 12.0%, d=1.0: 0%, d=1.5: 0% (измерено 2026-09-21; старая подпись «в баре t+1» исправлена — аудит В1). Касания ног на разных барах — побеждает первое, пессимизм не применяется. Отчёт обязан показать фактический N сделок и `ambiguous_same_bar_rate` по exec-бару; при N<100 вердикт CANDIDATE (N≥100) недостижим.

**Критерий завершения:** `data_check.json` показывает покрытие по всем split и путь к OHLC; предупреждения отсутствуют или документированы.

---

### Task 3: Ступень A — already-moved + идеализированный payoff-«потолок» (~1 день)

**Files:**
- Create: `statistics/oco_straddle/stage_a.py`
- Test: `tests/test_oco_straddle_stage_a.py`

**Interfaces:**
- Consumes: `frozen_loader.load_selected_windows(split_filter="val_eval")` (окна) — глобальный топ-5% + дневной топ-5% вариант, OHLC (open/high/low/close, ATR), `DATA/Nero_*` если нужно для фрактальных цен (опционально), статистика `ATR_short / ATR_long` для обратной стратегии.
- Produces: `compute_already_moved(rows, ohlc, fractal_prices, horizons=(3,6)) -> pd.DataFrame` (колонки `already_up_share`, `already_dn_share`, `share_already_abs_over_50pct`); `idealized_payoff_for_row(row, window, d, spread=SPREAD_CANON, slippage=SLIPPAGE) -> dict` (один d; цикл по `d_grid=(0.5,1.0,1.5)` — в вызывающем коде; аудит У3: имя в Produces синхронизировано с кодом/тестами) где `payoff = max(0, max_high - (entry + d·ATR) , (entry - d·ATR) - min_low) - spread - slippage`; `summarize_stage_a(df) -> dict` с медианой already-доли, долей ≥50%/100% и медианным payoff по каждой `d` (разрез по `placement` в текущем коде не реализован — см. добор ниже); `stage_a_kill(metrics) -> (killed: bool, reasons: list)` (имя историческое, семантика ROOM/NO_ROOM).
- **Реализуется в Task 3 дополнительно (до прогона Stage A):** `compute_daily_top5_windows(scores_df) -> DataFrame` (топ-5% внутри каждых календарных суток, порог n≥10), `compute_quiet_windows(...)` для семьи «затишья», placement-разрез payoff (`close | corridor`) в `summarize_stage_a`. Тесты на daily top-5 и quiet-окна добавляются вместе с этим кодом (аудит У3 — по образцу B5 в Task 4).

**Already-moved контракт (заморожен до запуска, B2; знаменатель подтверждён пользователем 2026-09-19 — «полная амплитуда от фрактала»):**
- `reference_price = fractal0_price` окна (фрактал, породивший сигнал; цена из Nero — как в аудите 07-02), `decision_price = close[t]` (момент выставления ордеров), окно = следующие `H ∈ {3,6}` H1-баров после `t`.
- `already_up = max(0, decision_price − reference_price)`, `already_dn = max(0, reference_price − decision_price)` — движение, уже произошедшее к моменту решения.
- `actual_up = max_high(window) − reference_price`, `actual_dn = reference_price − min_low(window)` — **полная** амплитуда от фрактала до экстремумов окна после решения (07-02-совместимый знаменатель, доля ∈ [0,1) когда экстремум за окном не ниже/выше decision_price; >1 допустимо и означает «движение полностью состоялось»).
- `already_*_share = already_* / actual_*` (NaN при `actual ≤ 0`, исключается из медианы с disclosure).
- Семантика совпадает с аудитом 07-02 и протоколом брэйншторма («отношение уже произошедшего движения к полной амплитуде окна»), поэтому порог 0.5 калиброван, а число 2.11/07-02 (медиана H3 0.4356, share≥50% = 0.5729) — легитимный ориентир (не порог; популяция другая: top-5% окна, не все строки). Отличие от 07-02 только в окне: там `next_h_ohlc_bars_after_fractal_bar`, здесь — H баров после `t` (момента решения). Если `fractal0_price` недоступен — окно помечается `already_missing=true` и исключается с disclosure.

**Методология:** `06b-oracle-preflight` (проверка потолка: идеализированный payoff при идеальном знании будущих high/low внутри окна — это oracle-диагностика, не ML), `05-eda-data-quality` (распределение already-moved), `07b-predictability-gate` (если сигнал только описывает прошлое — Spearman≈0 — то после входа payoff≈0). Если подходящего раздела для OCO-payoff нет — обосновать как комбинацию 06b + 12-costs без обучения.

- [ ] **Step 1: Написать падающие тесты**

```python
# tests/test_oco_straddle_stage_a.py
import importlib.util, sys
from pathlib import Path
import pandas as pd, numpy as np

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/stage_a.py"
_spec = importlib.util.spec_from_file_location("stage_a", _MOD)
stage_a = importlib.util.module_from_spec(_spec)
sys.modules["stage_a"] = stage_a
_spec.loader.exec_module(stage_a)

def test_idealized_payoff_long_side():
    # entry=100, ATR=10, d=0.5 => upper=105, low excursion игнорируется
    row = {"entry":100, "ATR":10}
    window = pd.DataFrame({"high":[108,109,107], "low":[99,98,97]})
    out = stage_a.idealized_payoff_for_row(row, window, d=0.5, spread=0.4, slippage=0.2)
    # max_high=109, payoff_long = 109-105=4, payoff_short = (95-97) <0, max=4, net=4-0.6=3.4
    assert abs(out["payoff_gross"] - 4.0) < 1e-9
    assert abs(out["payoff_net"] - 3.4) < 1e-9

def test_idealized_payoff_no_trigger():
    row = {"entry":100, "ATR":10}
    window = pd.DataFrame({"high":[102,103], "low":[99,98]})
    out = stage_a.idealized_payoff_for_row(row, window, d=0.5, spread=0.4, slippage=0.2)
    # highs 103 <105, lows 98 >95 => no trigger => payoff 0 - costs = -0.6 but floored at max(0, excursion)-costs
    assert out["payoff_net"] < 0  # убивает геометрию

def test_already_moved_share_computation():
    # already_up=3, already_dn=1, actual_up=10 => share_up=0.3, share_dn=0.1 => max=0.3 <0.5
    df = pd.DataFrame({"already_up":[3], "already_dn":[1], "actual_up":[10], "actual_dn":[10]})
    out = stage_a.attach_already_moved_share(df)
    assert abs(out.loc[0,"already_up_share"]-0.3) < 1e-9
    assert out.loc[0,"share_already_abs_over_50pct"] == False

def test_stage_a_kill_rule():
    metrics = {"median_already_share":0.57, "median_payoff_net_d0_5": -0.1, "median_payoff_net_d1_0": -0.2, "median_payoff_net_d1_5": -0.3}
    killed, reasons = stage_a.stage_a_kill(metrics, already_threshold=0.5)
    assert killed and any("already" in r for r in reasons)

def test_summarize_stage_a_median():
    df = pd.DataFrame({"already_up_share":[0.2,0.6,0.8], "already_dn_share":[0.1,0.5,0.9], "payoff_net_d0_5":[-1,0,2]})
    s = stage_a.summarize_stage_a(df)
    assert s["n_windows"] == 3
    assert "median_already_share" in s
    assert "median_payoff_net_d0_5" in s
```

- [ ] **Step 2: Запустить — FAIL**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_stage_a.py -q`
Expected: FAIL.

- [ ] **Step 3: Реализовать stage_a.py**

```python
# statistics/oco_straddle/stage_a.py
from __future__ import annotations
import math
import pandas as pd, numpy as np

D_GRID = (0.5, 1.0, 1.5)
SPREAD_CANON = 0.4
SLIPPAGE = 0.2
SPREAD_STRESS = 0.8  # не для перебора версий, а для проверки прочности после выбора (см. Task 6)

def idealized_payoff_for_row(row: dict, window: pd.DataFrame, d: float, spread: float = SPREAD_CANON, slippage: float = SLIPPAGE) -> dict:
    entry = float(row["entry"])
    atr = float(row["ATR"])
    upper = entry + d * atr
    lower = entry - d * atr
    max_high = float(window["high"].max())
    min_low = float(window["low"].min())
    long_excursion = max(0.0, max_high - upper)
    short_excursion = max(0.0, lower - min_low)
    gross = max(long_excursion, short_excursion)
    net = gross - spread - slippage
    return {"d": d, "payoff_gross": gross, "payoff_net": net, "long_excursion": long_excursion, "short_excursion": short_excursion}

def attach_already_moved_share(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    # actual ≤ 0 → NaN (контракт B2): экстремум окна не превысил reference_price
    out["already_up_share"] = out["already_up"] / out["actual_up"].where(out["actual_up"] > 0)
    out["already_dn_share"] = out["already_dn"] / out["actual_dn"].where(out["actual_dn"] > 0)
    out["max_already_share"] = out[["already_up_share","already_dn_share"]].max(axis=1)
    out["share_already_abs_over_50pct"] = out["max_already_share"] >= 0.5
    out["share_already_abs_over_100pct"] = out["max_already_share"] >= 1.0
    return out

def compute_already_moved(rows: pd.DataFrame, ohlc: pd.DataFrame, fractal_prices, horizons=(3, 6)) -> pd.DataFrame:
    """already_* — от fractal0_price до close[t]; actual_* — полная амплитуда от fractal0_price до экстремумов H баров после t.

    fractal_prices: dict[time, price] либо DataFrame с колонками time/price. Если для окна
    нет fractal0_price — строка помечается already_missing и исключается из медианы (disclosure).
    """
    o = ohlc.copy()
    o["time"] = pd.to_datetime(o["time"])
    o = o.sort_values("time").reset_index(drop=True)
    idx = {t: i for i, t in enumerate(o["time"])}
    fp = fractal_prices if isinstance(fractal_prices, dict) else dict(
        zip(pd.to_datetime(fractal_prices["time"]), fractal_prices["price"]))
    recs = []
    for _, row in rows.iterrows():
        t = pd.to_datetime(row["time"])
        if t not in idx:
            continue
        i = idx[t]
        ref = fp.get(t)
        missing = ref is None or pd.isna(ref)
        base = {"time": t, "decision_price": float(o.loc[i, "close"]),
                "reference_price": ref, "already_missing": bool(missing)}
        if missing:
            recs.append(base)
            continue
        ref, dp = float(ref), float(o.loc[i, "close"])
        for h in horizons:
            win = o.iloc[i + 1: i + 1 + h]
            if win.empty:
                continue
            recs.append({**base, "horizon": h,
                         "already_up": max(0.0, dp - ref), "already_dn": max(0.0, ref - dp),
                         # знаменатель — полная амплитуда от фрактала (B2, подтверждено 2026-09-19)
                         "actual_up": float(win["high"].max()) - ref,
                         "actual_dn": ref - float(win["low"].min())})
    out = pd.DataFrame(recs)
    if out.empty:
        return out
    return attach_already_moved_share(out[~out["already_missing"]].copy())

def summarize_stage_a(df: pd.DataFrame) -> dict:
    return {
        "n_windows": int(len(df)),
        "median_already_up_share": float(df["already_up_share"].median()) if "already_up_share" in df else None,
        "median_already_dn_share": float(df["already_dn_share"].median()) if "already_dn_share" in df else None,
        "median_already_share": float(df["max_already_share"].median()) if "max_already_share" in df else None,
        "share_already_abs_over_50pct": float(df["share_already_abs_over_50pct"].mean()) if "share_already_abs_over_50pct" in df else None,
        "share_already_abs_over_100pct": float(df["share_already_abs_over_100pct"].mean()) if "share_already_abs_over_100pct" in df else None,
        **{f"median_payoff_net_d{str(d).replace('.','_')}": float(df[f"payoff_net_d{str(d).replace('.','_')}"].median()) for d in D_GRID if f"payoff_net_d{str(d).replace('.','_')}" in df},
        **{f"median_payoff_gross_d{str(d).replace('.','_')}": float(df[f"payoff_gross_d{str(d).replace('.','_')}"].median()) for d in D_GRID if f"payoff_gross_d{str(d).replace('.','_')}" in df},
    }

def stage_a_kill(metrics: dict, already_threshold: float = 0.5) -> tuple[bool, list[str]]:
    reasons = []
    med = metrics.get("median_already_share")
    if med is not None and med >= already_threshold:
        reasons.append(f"median already-moved share {med:.3f} >= {already_threshold}")
    # payoff ≤0 на всех d — убивает обе стрэддл-идеи сразу (best_ideas.md:47)
    payoff_keys = [k for k in metrics if k.startswith("median_payoff_net_d")]
    if payoff_keys and all(metrics[k] <= 0 for k in payoff_keys):
        reasons.append(f"median payoff_net ≤0 on all d {payoff_keys}")
    # Предрегистрированы ровно два критерия Stage A (best_ideas.md §2 и exit_decisions):
    # медианная already-доля ≥0.5 и payoff_net ≤0 при всех d. Наблюдённое в 2.11/07-02
    # число 0.5729 — результат на другой популяции (все строки, не top-5% окна), не порог.
    return (len(reasons) > 0, reasons)
```

- [ ] **Step 4: Запустить тесты — PASS**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_stage_a.py -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add statistics/oco_straddle/stage_a.py tests/test_oco_straddle_stage_a.py
git commit -m "Add OCO Stage A: idealized payoff and already-moved diagnostic"
```

**Обязательные проверки (06b, 05):** `future high/low` помечены `future-derived` и запрещены для признаков; oracle-потолок не считается качеством модели; `zero-spread` только диагностический; `median payoff` считается на frozen OOS (`val_eval`), не на `val_select`. Обоснование по 06b (аудит ВО2): Stage A — предрегистрированный бинарный ROOM/NO_ROOM-gate, а НЕ oracle-выбор зон/параметров (d_star/SL/TP/timeout берутся из train+val_select Task 2; Stage B не выбирает d из Stage A) — test-split для oracle-выбора не используется; последующий прогон Stage B на том же val_eval идёт со сниженным статусом (RESEARCH_ONLY, CANDIDATE только через новый проверочный цикл) — это прямо разрешённая 06b опция «отдельный split или явно сниженный статус».

**Раскрытие (U8):** Stage A payoff вычитает `spread+slippage = 0.6`, тогда как протокол брэйншторма (`docs/archive/qoder/brainstorm-protocols.md`, секция OCO) предписывает `плечо k·ATR + 2×спред` (0.8 при canonical 0.4). 0.6 — оптимистичный oracle-потолок, расхождение 0.2/окно обязательно указывается в `Limitations` отчёта.

**Критерий завершения:** `stage_a_kill` возвращает TRUE если медианная доля ≥0.5 или payoff ≤0 на всех `d` — это вердикт NO_ROOM («прибыли негде взяться даже в oracle-потолке»: Stage B не запускается, в decision memo фиксируется что чинить — калибровка входа Stage C / другой инструмент), иначе ROOM → разрешает Stage B. Имя функции `stage_a_kill` сохранено ради совместимости тестов, семантика — проверка потолка, а не закрытие темы.

---

### Task 4: Ступень B — полная OCO-симуляция с издержками и bootstrap

**Files:**
- Create: `statistics/oco_straddle/stage_b.py`
- Test: `tests/test_oco_straddle_stage_b.py`

**Interfaces:**
- Consumes: `frozen_loader.load_selected_windows("val_eval")` (глобальный топ-5% + дневной топ-5% + окна «затишья»), OHLC-ряды `M5` для проверки внутрибаровой хронологии (M1 в проекте отсутствует — в `MT/MQL4/Files/` только `<SYM>_M5_OHLC.csv`; диагностика возможна только на M5), `stage_a.D_GRID=(0.5,1.0,1.5)`, cost-модель, сетка выходов `SL/TP 1–3 ATR` и `trailing = SL`.
- Produces (скелет в этом плане): `@dataclass OcoTrade(entry_time, exit_time, side, entry_price, exit_price, pnl_gross, pnl_net, exit_reason, d, spread_mode)`; `run_oco_backtest(windows, ohlc, d, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic") -> list[OcoTrade]` (в скелете реализован только `fixed_H`/timeout, пессимистичный whipsaw по худшей стороне); `select_canonical_params(param_stats: dict) -> list[dict]` (**замена грида 396**: собирает 2–3 канона из статистики Task 2 — `d_star` из isotonic + челленджеры `d_star±0.5`, `SL/TP` из `summarize_exit_stats`, `timeout` из хазарда; вызывается ДО просмотра val_eval PnL, результат фиксируется в `DATA/oco_straddle/canonical.json`); `profit_factor(pnls) -> float`; `stationary_bootstrap_ci(pnls, expected_block, n_resamples=10000, seed=0) -> float` (BS_p05); `yearly_pf(trades) -> dict[year, PF]`.
- **Реализуется в Task 4 дополнительно (до прогона Stage B), B5:** `fixed_SL_TP` (`SL/TP ∈ 1–3 ATR`), `trailing = SL`, `placement = close | corridor`, горизонт H6, поля `placement/sl/tp/exit_mode` в `OcoTrade`, `ambiguous_same_bar_rate` (**считается по exec-бару**: доля сделок где обе ноги коснулись в баре срабатывания; атрибуция «в окне H3» запрещена — аудит В1), ограничение «одна позиция одновременно» (зазор ≥ длительности сделки; иначе пропуск + счётчик), `effective_profit_years`, `compare_vs_baseline` (time+ATR baseline), `export_trade_bars(trades, ohlc) -> pd.DataFrame` (**питает Stage D**: `stage_b_bars.csv` с колонками `trade_id,bars_held,close,mae_so_far_atr,mfe_so_far_atr,momentum_2b_atr` — побаровые MAE/MFE-so-far от цены входа в ATR; аудит У5). Тесты на TP/SL, trailing, overlap/one-position, ambiguous-rate и bars-экспорт добавляются вместе с этим кодом (Self-Review ниже это фиксирует явно).

**Execution contract (предрегистрирован, пессимистичный):**
- OHLC трактуется как `mid`; спред — `full bid-ask spread` как неблагоприятный сдвиг: для `BUY STOP` `fill = trigger + spread/2 + slippage`, для `SELL STOP` `fill = trigger - spread/2 - slippage` (методология 12: SL-триггер по исполнимой стороне).
- Сигнал на закрытии бара `t` → ордера выставляются на `open[t+1]` на уровнях: (а) `close[t] ± d·ATR[t]` или (б) `corridor_high[t] + d·ATR[t]` / `corridor_low[t] - d·ATR[t]` где `corridor` = `max high / min low` за `N=20` баров до `t` (два варианта размещения, перебираются). Внутрибаровой порядок на баре исполнения — `SL first` (пессимистичный) с проверкой по `M5` нижнему таймфрейму: если `M5` свечи внутри `H1` бара показывают порядок касаний, используется он; если младший таймфрейм тоже ambiguous или свечей нет — `pessimistic_whipsaw_loss` (первый триггер — убыточный, вторая нога отменяется). Это делает Stage A optimistic, Stage B пессимистичным — требуемая вилка.
- Выход — три режима (диверсификация по просьбе пользователя, перебор 1–3 ATR):
  - `fixed_H`: `timeout` через `H=3` или `H=6` баров после входа на `open[t+1+H]` (маркет-выход, платится `spread/2` повторно),
  - `fixed_SL_TP`: `SL ∈ {1.0,1.5,2.0,3.0} ATR`, `TP ∈ {1.0,1.5,2.0,3.0} ATR` от цены входа; касание `SL/TP` проверяется по `high/low` (с `M5` уточнением); `double-touch` внутри бара — `SL first` пессимистично,
  - `trailing`: `trailing = SL` (по определению пользователя). Пояснение: `SL` — начальная дистанция от входа до стопа; `trailing` — дистанция от текущего экстремума цены до подтянутого стопа. Когда `trailing < SL` — стоп подтягивается ближе к цене (более тесный трейлинг); когда `trailing = SL` — стоп подтягивается на том же расстоянии что и начальный стоп (консервативный трейлинг). Для проверки достаточно `trailing = SL`, отдельные `trailing < SL` варианты не перебираются, чтобы не удваивать сетку.
- Вердикт: на `val_eval` оценивается ОДИН РАЗ каждый из 2–3 канонов `select_canonical_params` (d_star ± челленджеры × placement close/corridor × SL/TP/timeout из статистики) на `canonical spread 0.4`; лучший канон затем проверяется `backtest` + robustness (yearly, `BS_p05` stationary, `effective_profit_years`). `Stress spread 0.8` — не отдельный перебор для вердикта, а проверка прочности выбранного канона (методология 12). Сетка `d ∈ {0.5,1.0,1.5}` / `SL/TP ∈ 1–3 ATR` / `H3/H6` сохраняется только как диагностическое пространство Task 2 (оценка MFE/MAE/хазарда на train+val_select) и Stage A (потолок) — в Stage B PnL-перебора по ней нет: PnL val_eval смотрят ровно 2–3 канона. Popt-перебор «возьмём максимум PF из 396» запрещён (проклятие победителя на 333 окнах).
- Одна позиция одновременно; пирамидинг запрещён.

**Search budget (честный перечень осей, методология 16):** Stage B: 2–3 канона × `placement`(2: close/corridor) × `семья окон`(3: глобальный top-5%, дневной top-5%, затишье) ≈ 12–18 оценок на val_eval (каждая — одна оценка, без отбора по результату) + Stage C (1 meta-learner + порог, см. Task 6) + Stage D (2–3 exit-варианта, см. Task 7). Диагностический бюджет Task 2 (isotonic по k 0.3–2.0 шаг 0.1, квантили MAE/MFE, хазард по 4 барам) потрачен на train+val_select и в вердикт не входит. Stress-спред 0.8 не умножает сетку (проверка канона). Cumulative: movement-filter 32 + freeze 0 + oco ≈ 20–25 оценочных конфигураций (было бы 396 при слепом гриде — деривация: d(3) × placement(2) × exit_mode(22 = fixed_H 2 + SL×TP 16 + trailing 4) × семьи(3) = 396; отклонено как проклятие победителя, аудит ВО1). Вердикт ограничен `RESEARCH_ONLY` до нового проверочного цикла; `BS_p05`/stress-0.8 читаются как проверка прочности, а не доказательство.

**Методология:** `12-backtest-costs` (gross/net раздельно, spread grid 1x/2x, slippage, requote/missed как допуск <5%; time+ATR baseline — источник `docs/audit/retrospective.md` (07-23) и 07-baseline-first, а не 12-backtest-costs), `11-robustness` (yearly PF, `effective_profit_years`, `BS_p05` через stationary bootstrap — iid bootstrap запрещён, `profit concentration` пакетом), `06-temporal-split` (sample_size_gate), `06b-oracle-preflight` (если oracle Stage A уже FAIL — Stage B не запускается).

- [ ] **Step 1: Написать падающие тесты**

```python
# tests/test_oco_straddle_stage_b.py
import importlib.util, sys
from pathlib import Path
import numpy as np, pandas as pd

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/stage_b.py"
_spec = importlib.util.spec_from_file_location("stage_b", _MOD)
stage_b = importlib.util.module_from_spec(_spec)
sys.modules["stage_b"] = stage_b
_spec.loader.exec_module(stage_b)

def _times(n):
    return pd.date_range("2023-01-02", periods=n, freq="H")

def test_single_long_trigger_and_fixed_exit():
    # сигнал t=0 close=100 ATR=10 d=0.5 => upper=105 lower=95; бар t+1 high=106 low=100 => только upper => long
    ohlc = pd.DataFrame({"time":_times(6), "open":[100,101,102,103,104,105], "high":[101,106,104,105,106,107], "low":[99,100,100,101,102,103], "close":[100,102,103,104,105,106], "ATR":[10]*6})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert len(trades) == 1
    assert trades[0].side == "BUY"  # upper trigger => long
    assert trades[0].exit_reason == "timeout"

def test_whipsaw_pessimistic_loss():
    # бар t+1 high пробивает upper и low пробивает lower одновременно => pessimistic: худшая сторона, вторая нога отменяется
    ohlc = pd.DataFrame({"time":_times(5), "open":[100,101,102,103,104], "high":[101,110,103,104,105], "low":[99,90,100,101,102], "close":[100,100,102,103,104], "ATR":[10]*5})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert len(trades) == 1
    # при whipsaw gross должен быть ≤0 (пессимистичный выбор стороны)
    assert trades[0].pnl_gross <= 0

def test_whipsaw_takes_worst_side_even_if_other_profitable():
    # B4: одна сторона прибыльна (BUY: +15), другая убыточна (SELL: −25) →
    # пессимистичный контракт обязан выбрать SELL, а не сторону с меньшим пробоем.
    ohlc = pd.DataFrame({"time":_times(5), "open":[100,101,102,103,120], "high":[101,110,103,104,121], "low":[99,90,101,102,119], "close":[100,100,102,103,120], "ATR":[10]*5})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert len(trades) == 1
    assert trades[0].side == "SELL"
    assert trades[0].pnl_gross == -25.0

def test_ttl_entry_on_later_bar():
    # K7: TTL=H — касания на t+1 нет (high 101<105, low 99>95), первое касание на t+2 => 1 сделка.
    ohlc = pd.DataFrame({"time":_times(7), "open":[100,101,102,103,104,105,106], "high":[101,101,106,107,108,109,110], "low":[99,99,100,101,102,103,104], "close":[100,101,103,104,105,106,107], "ATR":[10]*7})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert len(trades) == 1
    assert trades[0].side == "BUY"
    assert trades[0].entry_time == pd.Timestamp("2023-01-02 02:00")

def test_first_touch_wins_across_bars():
    # K7: t+1 касается только lower (SELL-нога), t+2 — upper: побеждает первое касание, SELL.
    ohlc = pd.DataFrame({"time":_times(7), "open":[100,101,102,103,104,105,106], "high":[101,101,110,108,109,110,111], "low":[99,90,100,101,102,103,104], "close":[100,95,103,104,105,106,107], "ATR":[10]*7})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert len(trades) == 1
    assert trades[0].side == "SELL"

def test_gross_net_cost_separation():
    # B6: pnl_gross — до издержек, pnl_net = gross − (spread + slippage) = gross − 0.6
    ohlc = pd.DataFrame({"time":_times(6), "open":[100,101,102,103,104,105], "high":[101,106,104,105,106,107], "low":[99,100,100,101,102,103], "close":[100,102,103,104,105,106], "ATR":[10]*6})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    t = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3)[0]
    assert abs(t.pnl_net - (t.pnl_gross - 0.6)) < 1e-9

def test_no_trigger_no_trade():
    ohlc = pd.DataFrame({"time":_times(5), "open":[100]*5, "high":[101]*5, "low":[99]*5, "close":[100]*5, "ATR":[10]*5})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=1.0, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert trades == []

def test_profit_factor_and_bootstrap():
    assert stage_b.profit_factor([2,-1]) == 2.0
    assert stage_b.profit_factor([]) == 0.0
    pnls = [0.5]*100 + [-0.4]*80
    lo = stage_b.stationary_bootstrap_ci(pnls, expected_block=5, n_resamples=500, seed=7)
    assert 0 < lo < stage_b.profit_factor(pnls)

def test_yearly_pf_split():
    import datetime
    trades = [stage_b.OcoTrade(pd.Timestamp("2023-06-01"), pd.Timestamp("2023-06-01 03:00"), "BUY", 100, 101, 1, 0.8, "timeout", 0.5, "canon"),
              stage_b.OcoTrade(pd.Timestamp("2024-06-01"), pd.Timestamp("2024-06-01 03:00"), "SELL", 100, 99, -1, -1.2, "timeout", 0.5, "canon")]
    yp = stage_b.yearly_pf(trades)
    assert 2023 in yp and 2024 in yp

def test_select_canonical_params_two_to_three():
    # B8: из статистики Task 2 собирается 2-3 канона: d_star + челленджеры ±0.5,
    # SL/TP из статистики, timeout из хазарда. Без просмотра val_eval PnL.
    stats = {"param_stats_status": "OK", "d_star": 1.0,
             "exits": {"SL_atr": 1.2, "TP_atr": 2.1, "status": "OK"},
             "hazard": {"timeout_bars": 3}}
    cans = stage_b.select_canonical_params(stats)
    assert 2 <= len(cans) <= 3
    ds = sorted(c["d"] for c in cans)
    assert ds[0] >= 0.3 and ds[-1] <= 2.0
    assert all(c["sl_atr"] == 1.2 and c["tp_atr"] == 2.1 and c["timeout_bars"] == 3 for c in cans)
    assert all(0.3 <= c["d"] <= 2.0 for c in cans)

def test_select_canonical_params_refuses_without_stats():
    # K2: нет статистики — ValueError, а не фабрикованные константы.
    import pytest
    with pytest.raises(ValueError):
        stage_b.select_canonical_params({"param_stats_status": "ABORT_NO_TRIGGERS"})
```

- [ ] **Step 2: Запустить — FAIL**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_stage_b.py -q`
Expected: FAIL.

- [ ] **Step 3: Реализовать stage_b.py**

```python
# statistics/oco_straddle/stage_b.py
from __future__ import annotations
from dataclasses import dataclass
import numpy as np, pandas as pd

@dataclass
class OcoTrade:
    entry_time: pd.Timestamp
    exit_time: pd.Timestamp
    side: str  # BUY or SELL
    entry_price: float
    exit_price: float
    pnl_gross: float
    pnl_net: float
    exit_reason: str
    d: float
    spread_mode: str

def profit_factor(pnls: list[float]) -> float:
    pnls = np.asarray(pnls, dtype=float)
    if len(pnls) == 0:
        return 0.0
    gross_profit = pnls[pnls > 0].sum()
    gross_loss = -pnls[pnls < 0].sum()
    if gross_loss == 0:
        return float("inf") if gross_profit > 0 else 0.0
    return float(gross_profit / gross_loss)

def stationary_bootstrap_ci(pnls: list[float], expected_block: int = 10, n_resamples: int = 10000, quantile: float = 0.05, seed: int = 0) -> float:
    rng = np.random.default_rng(seed)
    pnls = np.asarray(pnls, dtype=float)
    n = len(pnls)
    if n == 0:
        return 0.0
    p = 1.0 / expected_block
    pfs = []
    for _ in range(n_resamples):
        idx = []
        i = rng.integers(0, n)
        while len(idx) < n:
            idx.append(i)
            if rng.random() < p:
                i = rng.integers(0, n)
            else:
                i = (i + 1) % n
        sample = pnls[idx[:n]]
        # cap как в statistics/pair_spread/backtest.py:145 — иначе inf в ресэмплах искажает квантиль
        pfs.append(min(profit_factor(sample), 1e6))
    return float(np.quantile(pfs, quantile))

def yearly_pf(trades: list[OcoTrade]) -> dict[int, float]:
    by_year: dict[int, list[float]] = {}
    for t in trades:
        by_year.setdefault(t.entry_time.year, []).append(t.pnl_net)
    return {y: profit_factor(v) for y, v in by_year.items()}

def select_canonical_params(param_stats: dict) -> list[dict]:
    """2–3 канона из статистики Task 2. Вызывается ДО просмотра val_eval PnL.

    d_star (isotonic) + челленджеры ±0.5 в границах [0.3, 2.0]; SL/TP из
    summarize_exit_stats; timeout из хазарда. Результат пишется в
    DATA/oco_straddle/canonical.json вызывающим кодом (run_oco_straddle.py).
    Аудит К2: при param_stats_status != OK — громкий ValueError (BLOCKED Stage B),
    никаких молчаливых констант.
    """
    if param_stats.get("param_stats_status") != "OK":
        raise ValueError(f"refusing to build canonicals from {param_stats.get('param_stats_status')}: "
                         "param statistics missing — Stage B BLOCKED")
    d_star = float(param_stats.get("d_star", 1.0))
    exits = param_stats.get("exits", {})
    hz = param_stats.get("hazard", {})
    sl = float(exits.get("SL_atr", 1.5))
    tp = float(exits.get("TP_atr", 2.0))
    timeout = int(hz.get("timeout_bars", 6))
    ds = sorted({round(x, 2) for x in (d_star - 0.5, d_star, d_star + 0.5) if 0.3 <= x <= 2.0})
    return [{"d": d, "sl_atr": sl, "tp_atr": tp, "timeout_bars": timeout,
             "placement": "close", "source": "isotonic_task2"} for d in ds]

def run_oco_backtest(windows: pd.DataFrame, ohlc: pd.DataFrame, d: float, spread: float = 0.4, slippage: float = 0.2, horizon_bars: int = 3, fill_contract: str = "pessimistic") -> list[OcoTrade]:
    # windows: колонки time, ATR, close (close сигнала)
    # ohlc: time, open, high, low, close, ATR
    # Оба time приводим к datetime64: на реальных данных scores parse_dates→datetime64,
    # OHLC читается как object, и без приведения ключи словаря не совпадут (join → 0 сделок).
    ohlc = ohlc.copy()
    ohlc["time"] = pd.to_datetime(ohlc["time"])
    ohlc = ohlc.sort_values("time").reset_index(drop=True)
    time_to_idx = {t:i for i,t in enumerate(ohlc["time"])}
    trades: list[OcoTrade] = []
    skipped = {"missing_atr": 0, "missing_close": 0, "no_trigger": 0, "incomplete_horizon": 0}
    for _, w in windows.iterrows():
        sig_time = pd.to_datetime(w["time"])
        if sig_time not in time_to_idx:
            continue
        sig_idx = time_to_idx[sig_time]
        if sig_idx + 1 >= len(ohlc):
            skipped["incomplete_horizon"] += 1
            continue
        # ATR: замороженный источник — колонка `atr14` того же OHLC, что и исполнение,
        # с фильтром `atr14 > 0`. Fallback-константы (ATR=10) запрещены: явный пропуск + счётчик.
        if "ATR" in w and pd.notna(w["ATR"]) and float(w["ATR"]) > 0:
            atr = float(w["ATR"])
        else:
            atr_val = ohlc.loc[time_to_idx[sig_time], "atr14"] if "atr14" in ohlc.columns else None
            if atr_val is None or pd.isna(atr_val) or float(atr_val) <= 0:
                skipped["missing_atr"] += 1
                continue
            atr = float(atr_val)
        # Цена решения: close[t] из OHLC (никаких фабрикованных 100)
        if "close" in w and pd.notna(w["close"]):
            entry_level_close = float(w["close"])
        elif "close" in ohlc.columns and pd.notna(ohlc.loc[time_to_idx[sig_time], "close"]):
            entry_level_close = float(ohlc.loc[time_to_idx[sig_time], "close"])
        else:
            skipped["missing_close"] += 1
            continue
        upper = entry_level_close + d * atr
        lower = entry_level_close - d * atr
        # TTL=H (amendment К7): первое касание в барах t+1..t+H; вторая нога снимается OCO.
        # Касания на разных барах — побеждает первое; обе ноги на одном баре — whipsaw ниже.
        sig_idx = time_to_idx[sig_time]
        exec_idx, hit_up, hit_dn = None, False, False
        for j in range(sig_idx + 1, min(sig_idx + 1 + horizon_bars, len(ohlc))):
            hu, hd = ohlc.loc[j, "high"] >= upper, ohlc.loc[j, "low"] <= lower
            if hu or hd:
                exec_idx, hit_up, hit_dn = j, bool(hu), bool(hd)
                break
        if exec_idx is None:
            skipped["no_trigger"] += 1
            continue
        bar = ohlc.loc[exec_idx]
        exit_idx = exec_idx + horizon_bars  # timeout H баров ПОСЛЕ входа (entry-anchored)
        if exit_idx >= len(ohlc):
            skipped["incomplete_horizon"] += 1
            continue
        exit_price = float(ohlc.loc[exit_idx, "open"])
        cost = spread + slippage  # вход: spread/2 + slippage, выход: spread/2; комиссия/своп = 0
        if hit_up and hit_dn:
            # Пессимистичный whipsaw: считаем PnL обеих сторон и берём ХУДШУЮ.
            # Эвристика «сторона с меньшим пробоем» не годится — она может выбрать прибыльную ногу.
            raw_buy = exit_price - upper
            raw_sell = lower - exit_price
            if raw_buy <= raw_sell:
                side, trigger, raw_gross = "BUY", upper, raw_buy
            else:
                side, trigger, raw_gross = "SELL", lower, raw_sell
        elif hit_up:
            side, trigger = "BUY", upper
            raw_gross = exit_price - upper
        else:
            side, trigger = "SELL", lower
            raw_gross = lower - exit_price
        entry_price = (trigger + spread/2 + slippage) if side == "BUY" else (trigger - spread/2 - slippage)
        gross = float(raw_gross)          # pnl_gross — движение до издержек
        net = gross - cost                # pnl_net — после полного round-trip
        trades.append(OcoTrade(entry_time=bar["time"], exit_time=ohlc.loc[exit_idx,"time"], side=side, entry_price=entry_price, exit_price=exit_price, pnl_gross=gross, pnl_net=net, exit_reason="timeout", d=d, spread_mode=f"spread_{spread}"))
    run_oco_backtest.last_skipped = skipped
    return trades
```

(Сокращено для плана — в реализации добавить `effective_profit_years`, `BS_p05` на net PnL и сравнение с `time+ATR` baseline.)

- [ ] **Step 4: Запустить тесты — PASS**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_stage_b.py -q`
Expected: PASS (11 тестов).

- [ ] **Step 5: Commit**

```bash
git add statistics/oco_straddle/stage_b.py tests/test_oco_straddle_stage_b.py
git commit -m "Add OCO Stage B simulator with pessimistic fill contract and bootstrap"
```

**Обязательные проверки (12, 11):** gross/net раздельно, canonical spread главный gate, stress 2x, `BS_p05` stationary (не iid), yearly PF и `effective_profit_years` пакетом, `ambiguous_same_bar_rate` отчётность.

**Критерий завершения:** скелет проходит синтетические `whipsaw/timeout/gross-net` тесты; `fixed_SL_TP`/`trailing`/placement/one-position/`ambiguous_same_bar_rate`/`compare_vs_baseline` реализованы и покрыты тестами TP/SL/trailing/overlap; PF и `BS_p05` считаются; yearly срезы 2023/2024/2025 доступны.

---

### Task 5: Оркестратор run_oco_straddle.py и артефакты

**Files:**
- Create: `statistics/oco_straddle/run_oco_straddle.py`
- Test: `tests/test_oco_straddle_runner.py`

**Interfaces:**
- Consumes: `frozen_loader`, `stage_a`, `stage_b`, `check_data`.
- Produces: `DATA/oco_straddle/stage_a.json` (метрики already-moved + payoff по `d` и горизонтам H3/H6, вердикт ROOM/NO_ROOM), `DATA/oco_straddle/stage_a_rows.csv` (по-оконные payoff), `DATA/oco_straddle/canonical.json` (2–3 канона из `select_canonical_params`, зафиксированы до просмотра val_eval PnL), `DATA/oco_straddle/stage_b.json` (PF gross/net, `BS_p05` canonical/stress, yearly PF, `effective_profit_years`, сравнение канонов, baseline delta, вердикт CANDIDATE/BELOW_BAR), `DATA/oco_straddle/stage_b_trades.csv`, `DATA/oco_straddle/stage_b_bars.csv` (`trade_id,bars_held,close,mae_so_far_atr,mfe_so_far_atr,momentum_2b_atr` — побаровые траектории из `export_trade_bars`, питают Stage D; аудит У5), `DATA/oco_straddle/stage_c.json` (meta-learner входа, см. Task 6), `DATA/oco_straddle/stage_d.json` (адаптивный выход, см. Task 7), `DATA/oco_straddle/data_check.json` (+ `mfe_mae.csv`, `isotonic.csv`, `hazard.json`).

**Методология:** `09-validation-freeze` (заморозка перед locked_test — здесь заморозка ruchu-фильтра, вторичная заморозка `d_grid/spread/horizon/fill_contract` в этом плане), `10-frozen-test-oos` (оценка только на `val_eval`, `val_select` не участвует в PF), `11-robustness` (bootstrap, yearly), `16-reporting-audit` (structured artifact + сверка отчёта↔JSON).

- [ ] **Step 1: Написать падающие тесты**

```python
# tests/test_oco_straddle_runner.py
import importlib.util, sys, json
from pathlib import Path

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/run_oco_straddle.py"
_spec = importlib.util.spec_from_file_location("run_oco", _MOD)
mod = importlib.util.module_from_spec(_spec)
sys.modules["run_oco"] = mod
_spec.loader.exec_module(mod)

def test_runner_writes_stage_a_json(tmp_path):
    out = tmp_path / "stage_a.json"
    mod.run_stage_a(output_json=out, output_rows=tmp_path/"rows.csv")
    assert out.exists()
    data = json.loads(out.read_text())
    assert "stage_a_kill" in data
    assert "d_grid" in data
    assert "horizons" in data

def test_runner_stage_b_requires_stage_a_pass(tmp_path):
    # если Stage A NO_ROOM — Stage B должен вернуть skipped
    res = mod.run_stage_b_if_passed(stage_a_json=tmp_path/"missing.json", output_json=tmp_path/"stage_b.json")
    assert res["status"] == "SKIPPED_STAGE_A_KILL" or res["status"] == "MISSING_STAGE_A"
```

- [ ] **Step 2: Запустить — FAIL**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_runner.py -q`
Expected: FAIL.

- [ ] **Step 3: Реализовать run_oco_straddle.py**

```python
# statistics/oco_straddle/run_oco_straddle.py
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = REPO_ROOT / "DATA/oco_straddle"

# `statistics/` конфликтует со stdlib-модулем `statistics`, поэтому пакетные импорты
# `statistics.oco_straddle.*` невозможны; используем плоские импорты того же каталога,
# как в statistics/pair_spread/run_pair_spread.py (sys.path.insert + from module import ...).
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(REPO_ROOT))  # frozen_loader импортирует ML.baseline.*

def run_stage_a(output_json: Path, output_rows: Path) -> dict:
    from frozen_loader import load_selected_windows
    from stage_a import summarize_stage_a  # + compute logic
    # 1. загрузить selected windows val_eval
    # 2. подтянуть OHLC + ATR, вычислить already-moved (если нет фрактальных цен — пропустить с disclosure) + idealized payoff по d_grid и H3/H6
    # 3. записать rows CSV и summary JSON с вердиктом ROOM/NO_ROOM
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # ... реализация ...
    summary = {"stage_a_kill": False, "d_grid": [0.5, 1.0, 1.5], "horizons": [3, 6]}
    output_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    if not output_rows.exists():
        output_rows.write_text("", encoding="utf-8")
    return summary

def run_stage_b_if_passed(stage_a_json: Path, output_json: Path) -> dict:
    # читает stage_a.json, если NO_ROOM — пишет SKIPPED и не запускает симуляцию;
    # читает DATA/oco_straddle/data_check.json: если param_stats_status != OK —
    # пишет BLOCKED_NO_STATS (аудит К2) и не запускает симуляцию;
    # иначе читает canonical.json (select_canonical_params, зафиксированы до просмотра
    # val_eval PnL) и запускает stage_b для каждого канона × placement(close/corridor) ×
    # семья окон(3), horizon из канона, spread 0.4/0.8, считает PF/BS_p05/yearly, пишет
    # trades CSV + stage_b_bars.csv (побаровые траектории для Stage D, аудит У5)
    if not Path(stage_a_json).exists():
        return {"status": "MISSING_STAGE_A"}
    # ... реализация: gate NO_ROOM → {"status": "SKIPPED_STAGE_A_KILL"} + запись output_json;
    # gate param_stats_status != OK → {"status": "BLOCKED_NO_STATS"}; иначе полный прогон ...
    gate = json.loads(Path(stage_a_json).read_text(encoding="utf-8"))
    if gate.get("stage_a_kill"):
        Path(output_json).write_text(json.dumps({"status": "SKIPPED_STAGE_A_KILL"}, indent=2), encoding="utf-8")
        return {"status": "SKIPPED_STAGE_A_KILL"}
    return {"status": "READY"}

def run_stage_c(output_json: Path) -> dict:
    # Task 6: split_fit_eval → fit_entry_calibrator на train → frozen_cutoff(0.05) на train →
    # gate C1 (ΔAUC vs hour+ATR на val_select OOS) + C2 (N_val_eval≥100) →
    # downstream: лучший канон Stage B на C-окнах val_eval (одна оценка, тот же fill)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # ... реализация ...
    return {}

def run_stage_d(output_json: Path) -> dict:
    # Task 7: D1 двухрежимный трейлинг (1.5·SL0 бары 1–2, 1.0·SL0 далее) vs timeout_only
    # на тех же входах канона — одна оценка на val_eval; D2 exhaustion-скор диагностически
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # ... реализация ...
    return {}

def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--stage", choices=["a", "b", "c", "d", "all"], default="all")
    args = p.parse_args(argv)
    if args.stage in ("a", "all"):
        run_stage_a(OUT_DIR/"stage_a.json", OUT_DIR/"stage_a_rows.csv")
    if args.stage in ("b", "all"):
        run_stage_b_if_passed(OUT_DIR/"stage_a.json", OUT_DIR/"stage_b.json")
    if args.stage in ("c", "all"):
        run_stage_c(OUT_DIR/"stage_c.json")  # см. Task 6
    if args.stage in ("d", "all"):
        run_stage_d(OUT_DIR/"stage_d.json")  # см. Task 7

if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Запустить — PASS, затем полный прогон**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_runner.py -q`
Run: `./.venv/bin/python statistics/oco_straddle/run_oco_straddle.py --stage a`
Expected: `DATA/oco_straddle/stage_a.json` + `stage_a_rows.csv` созданы; JSON содержит `n_windows=333` (val_eval) + вердикт ROOM/NO_ROOM по уже-состоявшемуся.

- [ ] **Step 5: Commit**

```bash
git add statistics/oco_straddle/run_oco_straddle.py tests/test_oco_straddle_runner.py
git commit -m "Add OCO orchestrator with frozen Stage A/B artifacts"
```

**Обязательные проверки (09, 10, 16):** `val_select` не используется для PF; split disclosure в JSON; `allowed_max_verdict=RESEARCH_ONLY`; `forbidden_interpretations` — «прибыльно/готово/live-ready» запрещены; числа отчёта сверяются со structured artifact.

**Критерий завершения:** `stage_a.json` и `stage_b.json` (или `SKIPPED`) созданы, схемы соответствуют pair-spread артефактам (`screening.json`/`backtest.json`).

---

### Task 6: Ступень C — калиброванный meta-learner входа (Platt-стиль, 2 дня)

**Files:**
- Create: `statistics/oco_straddle/stage_c.py`
- Test: `tests/test_oco_straddle_stage_c.py`

**Interfaces:**
- Consumes: `ML/reports/entry_based_movement_filter_freeze_scores.csv` (все scored строки train+val_select для fit; `entry_movement_3` + ATR той же Nero-строки для таргета), `DATA/Nero_*_labeled.csv` (join по `time`: `ATR` (Atr.Slow), `fractal0` idx 8 = `PwrSum`, idx 9 = `Cnt` — `MT/MQL4/Include/lib_PIC.mqh:266,278`; значения fractal0 в строке на момент `t_i` каузальны, как в live), `DATA/oco_straddle/canonical.json` (параметры стрэддла для downstream-оценки).
- Produces: `fit_entry_calibrator(df_train) -> dict` (sklearn LogisticRegression — 8 весов, это и есть «калибровка с ковариатами», честно считается моделью с бюджетом 1 fit + 1 порог); `ENTRY_FEATURES = ["score","atr_ratio","cnt0","pwrsum0","sin_hour","cos_hour","weekday"]` (fractal_density = `Cnt0`+`PwrSum0` по решению пользователя; `unrealized_pnl` запрещён везде — см. Task 7); `apply_threshold(df, model, cutoff) -> pd.DataFrame` (отбор top-duty-cycle); `DATA/oco_straddle/stage_c.json` (AUC val_select vs hour+ATR baseline, lift, N_val_eval, downstream PF канона на C-окнах).

**Замороженные решения (не менять после просмотра val_eval PnL):**
- Таргет: binary `1 = entry_movement_3 > X·ATR_row`, `X=3.0` (amendment К6, 2026-09-21, PnL не просматривался: X=1.5 давал target_rate≈32% на train+val_select — вне gate 3–15%; измерено: X=1.5→32.1%, 2.0→18.9%, 3.0→7.4%, 4.0→3.3%; p50 mov=3.2 при p50 ATR=3.0. X=3.0 — верхняя треть грида SL/TP 1–3 ATR, target_rate≈7% внутри gate; челленджер X не перебирается). Единицы: `entry_movement_3` и Nero-`ATR` (Atr.Slow) из той же строки, `ATR>0` guard; smoke-лог медиан в `stage_c.json` (`target_rate_train` обязан быть 3–15%, иначе BREAK — таргет вырожден).
- Fit (аудит В2: out-of-sample gate): ТОЛЬКО `train` (split==train, ≤2020, ~44 тыс. строк — достаточно для 7-признакового логиста; target_rate≈7% → ~3 тыс. позитивов). `val_select` (2021–2023) — только для gate C1, в fit не входит (тройное использование validation запрещено, A3). Порог = 95-й перцентиль P на train (тот же 5% duty cycle, сопоставимо с frozen top-5%).
- Gate C1 (не календарная переупаковка `2.12`): `AUC_meta − AUC_hourATR ≥ +0.02` на `val_select` OUT-OF-SAMPLE (обе модели фитятся на train; hour+ATR-only логистическая регрессия — обязательный бейзлайн).
- Gate C2: `N_val_eval ≥ 100` по C-порогу. Оба gate — до просмотра downstream PF.
- Downstream (одна оценка): лучший канон Stage B на C-отобранных окнах val_eval (PF/BS_p05, тот же пессимистичный fill). CANDIDATE: C1+C2 PASS и downstream PF ≥ frozen-PF и ≥1.3 → новый проверочный цикл с frozen C-правилом. Иначе DIAGNOSTIC_ONLY.

**Методология:** `07-baseline-first` (hour+ATR бейзлайн обязателен), `03-feature-contract-leakage` (все признаки — на момент решения; Cnt0/PwrSum0 — fractal0-значения строки, каузальны), `06-temporal-split` (fit ≤2023-01-01, порог frozen, одна оценка на val_eval; вложенный CV не нужен — одна малая модель + временные сплиты; CPCV отклонён как избыточный), `16-reporting-audit` (бюджет: 1 fit + 1 порог + 1 downstream).

- [ ] **Step 1: Написать падающие тесты**

```python
# tests/test_oco_straddle_stage_c.py
import importlib.util, sys
from pathlib import Path
import numpy as np, pandas as pd

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/stage_c.py"
_spec = importlib.util.spec_from_file_location("stage_c", _MOD)
stage_c = importlib.util.module_from_spec(_spec)
sys.modules["stage_c"] = stage_c
_spec.loader.exec_module(stage_c)

def test_feature_contract_no_future_no_pnl():
    assert "unrealized_pnl" not in stage_c.ENTRY_FEATURES
    assert "pnl" not in " ".join(stage_c.ENTRY_FEATURES)
    assert set(stage_c.ENTRY_FEATURES) == {"score","atr_ratio","cnt0","pwrsum0",
                                           "sin_hour","cos_hour","weekday"}

def test_fit_beats_hour_atr_on_synthetic():
    # синтетика: score информативен сверх часа → ΔAUC > 0
    rng = np.random.default_rng(1)
    n = 2000
    hour = rng.integers(0, 24, n)
    score = rng.normal(size=n)
    logit = score * 1.5 + (hour == 8) * 0.3
    y = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(int)
    df = pd.DataFrame({"score": score, "atr_ratio": rng.normal(1, 0.2, n),
                       "cnt0": rng.integers(1, 10, n), "pwrsum0": rng.uniform(0, 5, n),
                       "sin_hour": np.sin(2*np.pi*hour/24), "cos_hour": np.cos(2*np.pi*hour/24),
                       "weekday": rng.integers(0, 7, n), "target": y, "hour": hour})
    res = stage_c.fit_entry_calibrator(df)
    assert res["delta_auc_vs_hour_atr"] > 0.02

def test_threshold_gives_five_percent_duty_cycle():
    import numpy as np, pandas as pd
    rng = np.random.default_rng(2)
    df = pd.DataFrame({"p": rng.uniform(0, 1, 2000)})
    cut = stage_c.frozen_cutoff(df["p"], duty=0.05)
    sel = (df["p"] >= cut).mean()
    assert abs(sel - 0.05) < 0.01

def test_no_time_leakage_fit_before_eval():
    import pandas as pd
    fit = pd.DataFrame({"time": pd.to_datetime(["2021-01-01","2022-06-01"])})
    ev = pd.DataFrame({"time": pd.to_datetime(["2023-06-01"])})
    assert stage_c.validate_time_order(fit, ev) == []

def test_split_fit_eval_separates_frozen_splits():
    # B2: fit=train, gate=val_select — val_select никогда не входит в fit-множество.
    import pandas as pd
    df = pd.DataFrame({"split": ["train","train","val_select","val_eval"],
                       "time": pd.to_datetime(["2020-01-01","2020-06-01","2022-01-01","2024-01-01"])})
    fit, ev = stage_c.split_fit_eval(df)
    assert set(fit["split"]) == {"train"} and set(ev["split"]) == {"val_select"}
    assert stage_c.validate_time_order(fit, ev) == []
```

- [ ] **Step 2: Запустить — FAIL**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_stage_c.py -q`
Expected: FAIL (нет модуля).

- [ ] **Step 3: Реализовать stage_c.py**

```python
# statistics/oco_straddle/stage_c.py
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
```

- [ ] **Step 4: Запустить тесты — PASS**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_stage_c.py -q`
Expected: PASS (5 тестов).

- [ ] **Step 5: Commit**

```bash
git add statistics/oco_straddle/stage_c.py tests/test_oco_straddle_stage_c.py
git commit -m "Add OCO Stage C: calibrated entry meta-learner (Platt-style)"
```

**Обязательные проверки (07, 03, 06):** hour+ATR бейзлайн посчитан тем же кодом (не внешним числом); `target_rate_train ∈ [3%,15%]` иначе BREAK; `validate_time_order == []`; порог frozen на train+val_select; одна downstream-оценка на val_eval.

**Критерий завершения:** C1 (ΔAUC≥+0.02 на val_select) + C2 (N_val_eval≥100) PASS → downstream PF канона на C-окнах; CANDIDATE только при downstream PF≥1.3 и ≥ frozen-PF.

---

### Task 7: Ступень D — адаптивный выход по хазарду (2 дня)

**Files:**
- Create: `statistics/oco_straddle/stage_d.py`
- Test: `tests/test_oco_straddle_stage_d.py`

**Interfaces:**
- Consumes: `DATA/oco_straddle/mfe_mae.csv` + `hazard.json` (Task 2), `DATA/oco_straddle/canonical.json` (SL0/TP/timeout), `DATA/oco_straddle/stage_b_bars.csv` (побаровые MAE/MFE-so-far из `export_trade_bars` Task 4 B5; аудит У5 — производитель зафиксирован).
- Produces: `two_regime_trailing(bars_held, sl0) -> float` (D1, primary: бары 1–2 → trail 1.5·SL0 «даём развернуться», бары 3+ → trail 1.0·SL0 «фиксируем»; множители 1.5/1.0 предзарегистрированы — компромисс ширина/фиксация, не перебираются); `exhaustion_label(trades_bars, epsilon=0.1) -> pd.Series` (D2 diagnostic: иссякание = приращение благоприятного хода за след. 2 бара < epsilon ATR; **решение автора плана: epsilon=0.1 ATR** — порядок доли round-trip издержек в ATR-единицах, ждать меньшего неэкономично; цензура таймаута: continued=0, та же консервативная конвенция что в хазарде Task 2 — survival-оценка отдельной моделью отклонена как избыточная на сотнях сделок); `EXIT_BAR_FEATURES = ["atr_t","momentum_2b_atr","bars_held","mae_so_far_atr","mfe_so_far_atr","sin_hour","cos_hour"]` (**floating PnL исключён сознательно**: доступен, но вырождает модель в «закрывай убыточных» = выученный стоп + сдвиг распределения при смене SL; MAE/MFE-so-far несут ту же информацию без привязки к политике); `DATA/oco_straddle/stage_d.json` (PF D1 vs timeout_only на val_eval, BS_p05 с кластеризацией по сделкам, PF D2 диагностически).

**Замороженные решения:** D1 — primary (правило, не ML): сравнение net PF D1 vs timeout_only канона на val_eval, одна оценка. D2 — diagnostic challenger (побаровый логист `P(exhaustion|features)`, fit на train+val_select сработавших сделках; эффективный N = число сделок, CI — cluster-bootstrap по сделкам, не по барам). CANDIDATE: D-вариант бьёт timeout_only (ΔPF>0 при тех же входах) и PF≥1.3 с BS_p05>1.0 → новый проверочный цикл с frozen D-правилом. Иначе DIAGNOSTIC_ONLY. Энтропийный выход (оценка H) отклонён: плотность на сотнях наблюдений неоценима, direction-MI уже FAIL — хазард покрывает ту же интуицию.

**Методология:** `07-baseline-first` (`docs/reports/2026-04-08-ml-exit-validation-first.md`: timeout_only PF=1.17 — бейзлайн, profit_guard 1.159 фактически ничья), `11-robustness` (cluster-bootstrap по сделкам — бары внутри сделки коррелированы), `12-backtest-costs` (метрика только net PF полного бэктеста с пессимистичным fill, побаровая accuracy — не метрика, урок 2.7).

- [ ] **Step 1: Написать падающие тесты**

```python
# tests/test_oco_straddle_stage_d.py
import importlib.util, sys
from pathlib import Path
import numpy as np, pandas as pd

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/stage_d.py"
_spec = importlib.util.spec_from_file_location("stage_d", _MOD)
stage_d = importlib.util.module_from_spec(_spec)
sys.modules["stage_d"] = stage_d
_spec.loader.exec_module(stage_d)

def test_two_regime_trailing_schedule():
    assert abs(stage_d.two_regime_trailing(1, 1.2) - 1.8) < 1e-9   # 1.5·SL0 рано
    assert abs(stage_d.two_regime_trailing(2, 1.2) - 1.8) < 1e-9
    assert abs(stage_d.two_regime_trailing(3, 1.2) - 1.2) < 1e-9   # 1.0·SL0 поздно
    assert abs(stage_d.two_regime_trailing(6, 1.2) - 1.2) < 1e-9

def test_exhaustion_label_epsilon():
    # приращение fav за 2 бара <0.1 ATR → иссякло (1); иначе 0
    df = pd.DataFrame({"fav_now_atr": [1.0, 1.0], "fav_plus2_atr": [1.05, 1.5]})
    lab = stage_d.exhaustion_label(df)
    assert lab.tolist() == [1, 0]

def test_no_floating_pnl_in_features():
    assert "floating" not in " ".join(stage_d.EXIT_BAR_FEATURES)
    assert "unrealized" not in " ".join(stage_d.EXIT_BAR_FEATURES)
    assert "pnl" not in " ".join(stage_d.EXIT_BAR_FEATURES)

def test_cluster_bootstrap_groups_by_trade():
    # CI по сделкам, не по барам: при дублировании баров внутри сделок интервал не сужается
    rng = np.random.default_rng(3)
    import pandas as pd
    df = pd.DataFrame({"trade_id": [1]*50 + [2]*50, "pnl": list(rng.normal(0.1, 1, 50)) + list(rng.normal(-0.1, 1, 50))})
    lo1 = stage_d.cluster_bootstrap_pf_p05(df, n_resamples=200, seed=0)
    df2 = pd.DataFrame({"trade_id": [1]*500 + [2]*500,
                        "pnl": list(rng.normal(0.1, 1, 500)) + list(rng.normal(-0.1, 1, 500))})
    lo2 = stage_d.cluster_bootstrap_pf_p05(df2, n_resamples=200, seed=0)
    assert abs(lo1 - lo2) < 0.5  # число баров не раздувает уверенность
```

- [ ] **Step 2: Запустить — FAIL**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_stage_d.py -q`
Expected: FAIL (нет модуля).

- [ ] **Step 3: Реализовать stage_d.py**

```python
# statistics/oco_straddle/stage_d.py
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
```

- [ ] **Step 4: Запустить тесты — PASS**

Run: `./.venv/bin/python -m pytest tests/test_oco_straddle_stage_d.py -q`
Expected: PASS (4 теста; cluster-тест — smoke стабильности, границы ±0.5).

- [ ] **Step 5: Commit**

```bash
git add statistics/oco_straddle/stage_d.py tests/test_oco_straddle_stage_d.py
git commit -m "Add OCO Stage D: hazard-based adaptive exit and exhaustion diagnostic"
```

**Обязательные проверки (07, 11, 12):** D1 vs timeout_only на тех же входах (изолируем эффект выхода); net PF единственная метрика; cluster-CI; пессимистичный fill.

**Критерий завершения:** D1 evaluated один раз на val_eval; CANDIDATE при ΔPF>0 vs timeout_only и PF≥1.3 + BS_p05>1.0; D2 — всегда DIAGNOSTIC_ONLY в этом цикле ( challenger для следующего плана при победе над D1).

---

### Task 8: Отчёт, синхронизация документации и верификация

**Files:**
- Create: `docs/reports/2026-09-03-oco-straddle.md`
- Modify: `CHANGELOG.md:1-10`, `CONTEXT_HANDOFF.md`, `wiki/research/oco-straddle.md` (создать), `wiki/index.md`, `wiki/log.md`, `docs/superpowers/roadmap.md` (ACTIVE закрывается только при NO_ROOM на Stage A; CANDIDATE любой стадии — NEXT на проверочный цикл; BELOW_BAR/DIAGNOSTIC_ONLY — ACTIVE остаётся с указанием следующей стадии).

**Interfaces:**
- Consumes: `DATA/oco_straddle/*.json` + `*.csv` + `ML/reports/entry_based_movement_filter_freeze.*` + протоколы брэйншторма.
- Produces: канонический отчёт с секциями `Context / What Was Done / Multiple Testing Context / Results (Stage A table + Stage B PF+BS_p05+yearly) / Conclusions / Limitations / Split Disclosure / Next Step / Related Materials`, decision memo `continue/close/unblock` по каждому `d`/`horizon`, обновление `CHANGELOG.md`/`CONTEXT_HANDOFF.md`/`wiki` через `wiki/wiki.py`.

**Методология:** `16-reporting-audit` (полный набор секций + `lifecycle_status/origin_bias/research_priority/next_probe_freeze/allowed_max_verdict/forbidden_interpretations`), `A3-typical-false-conclusions` (проверка типичных ложных выводов), `A5-post-mortem-diagnostics` (если NO_ROOM/BELOW_BAR — разбор причин по стадиям), `14-forward-test-online` (forward не открывается без нового frozen-правила стадии с CANDIDATE).

- [ ] **Step 1: Запустить полный прогон и собрать числа**

Run: `./.venv/bin/python statistics/oco_straddle/run_oco_straddle.py --stage all`
Run: `cat DATA/oco_straddle/stage_a.json | python -m json.tool | head -100`
Run: `cat DATA/oco_straddle/stage_b.json | python -m json.tool | head -150`
Run: `cat DATA/oco_straddle/stage_c.json | python -m json.tool | head -80`
Run: `cat DATA/oco_straddle/stage_d.json | python -m json.tool | head -80`
Expected: Stage A указывает ROOM или NO_ROOM; Stage B — PF/BS_p05 2–3 канонов из `canonical.json` (не грид d); Stage C — ΔAUC vs hour+ATR + downstream PF; Stage D — PF двухрежимного трейлинга vs timeout_only.

- [ ] **Step 2: Написать отчёт 2026-09-03-oco-straddle.md**

Template (сокращённо, полный — по pair-spread отчёту `docs/reports/2026-08-27-pair-spread.md`):

```markdown
# OCO-стрэддл: поиск прибыльной системы (idea-02)

Дата: 2026-09-03. Ветка: feature/idea-02-oco-straddle.
Уровень: RESEARCH_ONLY. Вердикт максимум: RESEARCH_ONLY.

## Context
Замороженный фильтр ... (hashes, 333 окна val_eval, 59 disclosure).

## What Was Done
Stage A ... Stage B ... (команды, hashes).

## Multiple Testing Context
current_search_budget: Stage B 12–18 оценок канонов (без отбора по результату) + Stage C (1 fit + 1 порог + 1 downstream) + Stage D (2 варианта: правило + challenger); диагностика Task 2 на train+val_select в вердикт не входит; stress-спред 0.8 не умножает сетку (проверка канона); cumulative: movement-filter 32 + freeze 0 + oco ≈20–25 (слепой грид 396 отклонён, см. Task 4) ...

## Results
### Stage A (already-moved / потолок)
| d | H3 median payoff net (0.4) | H6 ... | median already share | share≥50% | verdict ROOM/NO_ROOM |
### Stage B (каноны)
| канон (d/SL/TP/timeout) | placement | семья окон | spread | N trades | PF gross | PF net | BS_p05 net | yearly 2023/2024/2025 | effective_profit_years | verdict |
### Stage C (калибровка входа)
| AUC_meta | AUC_hourATR | ΔAUC | target_rate | N_val_eval | downstream PF канона | verdict |
### Stage D (адаптивный выход)
| вариант | PF net | BS_p05 cluster | ΔPF vs timeout_only | verdict |

## Conclusions
CANDIDATE / BELOW_BAR / DIAGNOSTIC_ONLY по каждой стадии; семейный вердикт по exit_decisions шапки.

## Limitations
top_fraction batch vs live cutoff; fill-контракт пессимистичный; OHLC mid-конвенция; 2023-2025 малые N; 141 бар scores отсутствует в H1-экспорте (все selected покрыты, entry_match_rate=1.0 — разные барные срезы источников, причина не установлена); двойной ATR: геометрия сделок в atr14-единицах (p50≈3.4), таргет Stage C в Nero-ATR-единицах (p50≈3.0) — масштабы близки (×1.1), эквивалентность не предполагается, влияние на вердикт не оценивалось.

## Split Disclosure
train≤2020 / val_select 2021-2023 (выбор фильтра) / val_eval 2023-2025 OOS (OCO) / 2026 disclosure / locked_test not_opened

## Next Step
Если CANDIDATE (любая стадия: B-канон, C-отбор, D-выход с PF≥1.3 + BS_p05>1.0) → новый проверочный цикл с frozen правилом + тиковая fill-диагностика. Если NO_ROOM (Stage A) → чинить вход (Stage C уже исполнена как диагностика — смотреть её downstream) или другой инструмент, переход к идее 3 (детектор смены режима). Если BELOW_BAR/DIAGNOSTIC_ONLY → в отчёте направление «что улучшить» по стадиям, ACTIVE остаётся.

## Related Materials
ML/reports/entry_based_movement_filter_freeze.json, DATA/oco_straddle/*.json, docs/audit/best_ideas.md
```

- [ ] **Step 3: Обновить CHANGELOG.md / CONTEXT_HANDOFF.md / roadmap.md**

В `CHANGELOG.md` в начало добавить запись `2026-09-03 OCO-стрэддл Stage A/B/C/D ...`.
В `CONTEXT_HANDOFF.md` — батон-пасс: где мы, что дальше, что читать.
В `docs/superpowers/roadmap.md`: NO_ROOM на Stage A — перенести ACTIVE в CLOSED с итогом и направлением; CANDIDATE любой стадии — оставить ACTIVE и добавить `NEXT` на проверочный цикл с frozen правилом; BELOW_BAR/DIAGNOSTIC_ONLY — ACTIVE остаётся с указанием следующей стадии.

- [ ] **Step 4: Wiki-синхронизация**

```bash
./.venv/bin/python wiki/wiki.py status
./.venv/bin/python wiki/wiki.py generate
./.venv/bin/python wiki/wiki.py status  # ожидаем "Wiki is up to date"
```

- [ ] **Step 5: Верификация перед сдачей (verification-before-completion)**

```bash
./.venv/bin/python -m pytest tests/test_oco_straddle_*.py -q
./.venv/bin/python -m pytest tests/test_entry_based_movement_filter_freeze.py -q
test -f DATA/oco_straddle/stage_a.json && echo "stage_a exists"
test -f DATA/oco_straddle/canonical.json && echo "canonical exists"
test -f DATA/oco_straddle/stage_b.json && echo "stage_b exists" || echo "stage_b skipped (Stage A NO_ROOM)"
test -f DATA/oco_straddle/stage_c.json && echo "stage_c exists"
test -f DATA/oco_straddle/stage_d.json && echo "stage_d exists"
test -f DATA/oco_straddle/mfe_mae.csv && echo "mfe_mae exists"
test -f docs/reports/2026-09-03-oco-straddle.md && echo "report exists"
```

- [ ] **Step 6: Commit**

```bash
git add docs/reports/2026-09-03-oco-straddle.md CHANGELOG.md CONTEXT_HANDOFF.md docs/superpowers/roadmap.md wiki/
git commit -m "Close OCO-straddle Stage A/B: report and handoff"
```

**Обязательные проверки (16, A3, A4):** отчёт отделяет факты от гипотез, указывает `RESEARCH_ONLY`, раскрывает `current/cumulative search budget`, подтверждает `locked_test not_opened`, сверяет ключевые числа отчёт↔JSON, список limitations, `forbidden_interpretations` («прибыльно/готово/live-ready»).

**Критерий завершения:** отчёт воспроизводим по командам, `wiki status` чист, `pytest` зелёный, `roadmap.md` отражает итоговый ACTIVE/CLOSED.

---

## Открытые вопросы и неизвестные (явно зафиксированы для исполнителя)

1. **Live-порог vs batch top-5% vs дневной топ-5%.** Замороженный фильтр — batch-сегментация (`top_fraction` per split). Для OCO нужен один замороженный live-порог. Предрегистрация плана выбирает два параллельных варианта: (а) глобальный `top-5% per split` (`selected=true` из `scores.csv`, `val_eval cutoff 14.31`) — primary, (б) дневной `топ-5%` — внутри каждых календарных суток берутся топ-5% `score` суток (новый `compute_daily_top5_windows`; если в сутках <10 строк — `skip`; иначе `ceil(0.05·N_sutr)`; порог 10 исправлен с 20 до первого прогона: в `scores.csv` медиана 10 строк/сутки и max 16, порог 20 обнулял ветку — 0 из 636 дней val_eval). Freeze-отчёт явно предупреждает что `top_fraction` нельзя честно трактовать как фиксированный cutoff без нового плана, поэтому оба варианта batch-семантики — primary и дневной — равноправны и не меняются после просмотра PF.

2. **Обратная стратегия «затишье перед бурей».** Идея пользователя: ждать когда `ATR_short < ATR_long / x`. Источник зафиксирован (см. `load_quiet_ratio`): `ATR_short = fractal_atr` (idx 21 в `fractal0` Nero), `ATR_long = ATR` (Atr.Slow, Nero); `XAUUSD_*_OHLC.csv` этих колонок не содержит. `x` выбирается статистикой в Task 2 до просмотра PnL: распределение `ratio = ATR_long / ATR_short` строится строго на `train+val_select` (`time ≤ 2023-01-01`, без подсмотра OOS), выбирается `x` где `доля затишья ∈ [5%,20%]` и прогноз `N_val_eval ≥ 100`. Если ни один `x` не проходит — ветка помечается `DIAGNOSTIC_ONLY`; `data_check.json` пишет `quiet_status`. Те же варианты размещения стопов (`close ± d·ATR` и `corridor ± d·ATR`) и те же выходы `SL/TP/trailing/H` перебираются и для затишья — это вторая семья окон, не смешивается с амплитудной в одном PF (два отчёта Stage A/B per семья).

3. **Внутрибаровая хронология fill.** Нерешённая проблема `2.12` — главный блокер. План предрегистрирует пессимистичный контракт `SL first / pessimistic_whipsaw_loss` и `M5` lower-timeframe diagnostic вместо тиков (по уточнению пользователя, `docs/methodology/12-backtest-costs.md:78-110`). Если какая-либо стадия покажет `CANDIDATE` — `M5` уточнение и stress-спред уже учтены, дополнительный тиковый прогон не требуется до проверочного цикла.

4. **OHLC price convention.** Не задокументировано, является ли `MT/MQL4/Files/XAUUSD_H1_OHLC.csv` bid/mid/ask. План фиксирует `mid`-конвенцию (как в pair-spread спеке §4) и формулу `trigger ± spread/2 + slippage`. Если конвенция иная — PF будет систематически сдвинут (методология 12: проверка SL-триггера по подходящей цене).

5. **Hold/выход и трейлинг.** Пользователь: `трейлинг равен стопу` — это дефолт Stage B (канон: `trailing = SL` выбранного `SL`). Детализация в Task 4: `SL` — начальная дистанция от входа, `trailing` — дистанция от текущего экстремума до подтянутого стопа. При `trailing = SL` стоп подтягивается на том же расстоянии что и начальный стоп (консервативно). Развитие — Stage D (Task 7): двухрежимный трейлинг 1.5·SL0 (бары 1–2) → 1.0·SL0 (бары 3+) из статистики MAE-по-барам + диагностический побаровый скор иссякания. `SL/TP` канонов берутся из `summarize_exit_stats` (SL=q90 MAE победителей, TP=медиана MFE), а не из слепого грида `1–3 ATR` — грид сохранён только как диагностическое пространство Task 2/Stage A.

6. **Почему не «×2 spread» для вердикта и не грид 396.** В первой версии плана `spread` умножал сетку (каждая конфигурация ×2) и вердикт искался максимумом PF из ~396. По решению пользователя (2026-09-21, цель — прибыльная ТС, а не закрытие темы): для вердикта на `canonical 0.4` оцениваются 2–3 статистических канона из Task 2 (`select_canonical_params`), затем лучший проверяется `backtest` + `stress 0.8`/`BS_p05`/yearly. `Stress` не умножает пространство поиска, а лишь отвечает «убивают ли издержки уже найденного канона» (методология 12); максимум из 396 запрещён как проклятие победителя на 333 окнах.

7. **Инструмент и ATR-источник.** Freeze обучался на XAUUSD — подтверждается именами источников, а НЕ ключом `run_config.instrument` (аудит У2: такого ключа нет в `run_config`; проверено 2026-09-21): `freeze.json: source_*_path` → `ML/reports/entry_based_*.json`, данные — `DATA/Nero_XAUUSD_*_labeled.csv` + `MT/MQL4/Files/XAUUSD_H1_OHLC.csv`. Инструмент зафиксирован: XAUUSD; ATR-роли разделены (см. Task 2 Consumes, аудит У6). Менять до запуска запрещено.

## Self-Review

- Spec coverage: каждый раздел best_ideas.md §2 (две ступени, d_grid, spread 0.4/0.8, H3/H6, freeze-фильтр SHA-256, PF≥1.3/BS_p05>1.0, yearly, bootstrap, top_fraction limitation) отражён в Tasks 1-6.
- Placeholder scan: код Task 4 — сознательный скелет (`fixed_H`); остальные режимы выхода (`fixed_SL_TP`, `trailing`), placement, one-position, M5-диагностика и `compare_vs_baseline` перечислены как обязательные добавления Task 4 (см. Produces) и не маскируются под «нет TBD/TODO». Task 5 `run_stage_a`/`run_stage_b_if_passed` — каркас с явной реализацией в шагах, а не готовый к прогону код.
- Type consistency: `load_selected_windows -> DataFrame[split,split_row_id,time,year,score,entry_movement_3,selected]` (ATR/close — join вызывающего, аудит В3), `idealized_payoff_for_row -> dict[d,payoff_gross,payoff_net]`, `run_oco_backtest -> list[OcoTrade]`, `profit_factor/BS_p05/yearly_pf` — сигнатуры едины across Tasks 3-5.

## Execution Handoff

Plan complete and saved to `docs/superpowers/plans/2026-09-03-oco-straddle.md`. Two execution options:

**1. Subagent-Driven (recommended)** — диспетчер отправляет свежую подзадачу per Task, ревью между задачами, быстрая итерация

**2. Inline Execution** — исполнение задач в этой сессии через executing-plans, батч с чекпоинтами

Which approach?
