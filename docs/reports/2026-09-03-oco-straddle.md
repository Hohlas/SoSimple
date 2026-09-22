# OCO-стрэддл: поиск прибыльной амплитудной системы (idea-02): отчёт этапа

> **Дата**: 2026-09-03 (регистрация плана/трека), исполнено 2026-09-21
> **Статус**: Completed
> **Вердикт**: BELOW_BAR / DIAGNOSTIC_ONLY (Stage A ROOM; Stage B лучший канон PF_net 1.23 при BS_p05 0.83; Stage C ΔAUC +0.0017; Stage D D1 хуже timeout_only). Ни одного CANDIDATE.
> **Уровень**: RESEARCH_ONLY. **Максимум допустимый вердикт**: RESEARCH_ONLY.
> **Цель**: исполнить пункт 2 роэдмэпа `docs/audit/best_ideas.md` — предрегистрированный четырёхступенчатый поиск прибыльной амплитудной OCO-системы (A-потолок → B-каноны → C-калибровка входа → D-адаптивный выход) на окнах замороженного movement-фильтра, без предсказания знака.
> **Related plan/spec**: `docs/superpowers/plans/2026-09-03-oco-straddle.md`

- Ветка: `feature/idea-02-oco-straddle`
- `locked_test`: **not_opened** (`ML/reports/entry_based_movement_filter_freeze.json`)

### Уровень этапа и Multiple Testing Context

- **lifecycle_status**: RESEARCH_ONLY / DIAGNOSTIC_ONLY (по стадиям)
- **origin_bias**: idea-02 из `docs/audit/best_ideas.md` §2 (тир 1), `docs/archive/qoder/brainstorm-protocols.md`
- **research_priority**: конверсия амплитудного сигнала в прибыль после издержек (главное узкое место проекта, 2.11/2.12)
- **current_search_budget**: Stage B — 12 прогонов (2 канона × placement 2 × семья окон 3; без отбора по результату) + stress-спред 0.8 (1 проверка) + baseline (1); Stage C — 1 fit + 1 порог + 1 downstream; Stage D — 2 варианта выхода + 1 диагностический fit. Диагностика Task 2 (isotonic по k, квантили MAE/MFE, хазард по 4 барам) потрачена на train+val_select и в вердикт не входит.
- **cumulative_search_budget**: movement-filter 32 + freeze 0 + oco ≈ 20–25 оценочных конфигураций (слепой грид 396 отклонён как проклятие победителя на 333 окнах)
- **next_probe_freeze**: нет — ни одна стадия не дала CANDIDATE; для нового цикла нужно новое frozen-правило
- **allowed_max_verdict**: RESEARCH_ONLY
- **forbidden_interpretations**: «прибыльно», «готово», «live-ready»; `val_eval`/`low_n_disclosure` PnL — не кандидат без нового проверочного цикла с отдельным frozen OCO-правилом (методология 00, A4)

## 1. Context

Главное узкое место проекта — не детекция, а конверсия амплитуды в прибыль: 2.11 (у 57%
строк H3 ≥50% движения уже состоялось к сигналу), 2.12 (спред 0.8 режет PF 3.27→1.32, хронология fill убила
locked-кандидата). Идея 2 — забрать амплитуду без предсказания знака: в окнах замороженного
movement-фильтра выставить парные разнонаправленные стоп-ордера (OCO-стрэддл).

Замороженный фильтр (`ML/reports/entry_based_movement_filter_freeze.json`, `rule_hash`
`56361f12…`, `contract_status=PASS`, `locked_test=not_opened`): `simple_combined` /
`extra_trees_small` / H3 / `entry_movement` / top-5% / seeds 42–44. Окна OCO — строки
`…_freeze_scores.csv` с `selected=true` (глобальный top-5% per split). OOS — `val_eval`
(333 окна, 6646 строк, 2023–2025); `low_n_disclosure` (59 окон, 2026) — disclosure.

## 2. What Was Done

- Реализован план `docs/superpowers/plans/2026-09-03-oco-straddle.md` (Tasks 1–8).
- Код в `statistics/oco_straddle/` (6 плоских модулей без `__init__.py` + оркестратор): `frozen_loader.py`, `check_data.py`, `stage_a.py`, `stage_b.py`, `stage_c.py`, `stage_d.py`, `run_oco_straddle.py`.
- 74 теста PASS (`tests/test_oco_straddle_*.py` + 21 существующий freeze-тест).
- Собраны артефакты `DATA/oco_straddle/*.json` + `*.csv`.
- Ни одна стадия не открывала `locked_test`; ни один результат не заявлен как прибыльный.

## 3. Данные и подготовка (Task 1–2)

- Загрузчик `frozen_loader.py` сверяет `rule_hash`, `frozen_config_hash`, `contract_status`, `locked_test`, `frozen_rule` и sha256 исходных артефактов фильтра (`source_movement_filter_hash`/`source_amplitude_hash`); при расхождении — `AssertionError`. `validate_oco_splits` → `[]` (все freeze-гейты PASS).
- `data_check.json`: `entry_match_rate=1.0`; дубли времени: OHLC 0, scores 3557 (легитимные разные фрактальные события одного бара); `warnings=["overall_missing_ohlc_bars=141"]` (все — non-selected; разные барные срезы источников).
- Покрытие: train 2208/44159, val_select 333/6648, val_eval 333/6646, low_n_disclosure 59/1162.
- Статистика параметров (только train+val_select, `time ≤ 2023-01-01`): `n_triggered=7335`, `n_clean=6111`, `d_star=0.3` (нижняя граница сетки isotonic — кривая вырождена, см. Limitations), `SL_atr=3.789`, `TP_atr=1.458` (q90 MAE / медиана MFE победителей), hazard timeout = 6 баров (hazard не падает ниже 10% за 6 баров).
- «Затишье»: `x=1.25` (доля pre-OOS 9.5%, прогноз N_val_eval 629); статус `OK`.

## 4. Results

### Stage A — already-moved / идеализированный потолок (val_eval, 333 окна)

| горизонт | median already-share | share ≥50% | median payoff_net d0.5 | d1.0 | d1.5 | вердикт |
|---|---|---|---|---|---|---|
| H3 | 0.408 | 0.414 | +13.91 | +6.79 | −0.18 | — |
| H6 | 0.338 | 0.324 | +23.37 | +16.18 | +8.37 | — |

Размещение `corridor` (границы за N=20 баров ± d·ATR): медианный `payoff_net` = −0.6 при
всех d и обоих H (уровни за коридором в окне не пробиваются). Порог уже-движения 0.5 не
достигнут (H3 0.408), payoff при `close` положителен → **ROOM** (Stage B разрешён).
`spread+slippage=0.6` — оптимистичный oracle-потолок (раскрытие U8).

### Stage B — OCO-симуляция канонов (val_eval, canonical spread 0.4, pessimistic fill)

Каноны из Task 2: `d_star=0.3` + челленджер `d=0.8` (d_star−0.5 отфильтрован границей
0.3; канонов 2, а не 3), `SL=3.789`, `TP=1.458`, timeout 6. Семьи окон: global (top-5%),
daily (дневной top-5%), quiet (затишье x=1.25). Прогоны (отсортированы по PF_net):

| d | placement | семья | N | PF gross | PF net | BS_p05 | мес | EPY | whipsaw |
|---|---|---|---|---|---|---|---|---|---|
| 0.8 | close | quiet | 146 | 1.463 | **1.230** | 0.831 | 15 | 2.38 | 0.007 |
| 0.3 | corridor | global | 88 | 1.098 | 1.034 | 0.658 | 7 | 1.00 | 0.000 |
| 0.8 | corridor | global | 68 | 1.047 | 0.985 | 0.630 | 7 | 1.00 | 0.000 |
| 0.8 | close | daily | 448 | 1.077 | 0.957 | 0.781 | 30 | 2.09 | 0.107 |
| 0.3 | corridor | quiet | 70 | 1.111 | 0.924 | 0.598 | 15 | 2.77 | 0.000 |
| 0.8 | close | global | 160 | 0.964 | 0.905 | 0.697 | 7 | 1.00 | 0.050 |
| 0.8 | corridor | quiet | 52 | 0.958 | 0.816 | 0.472 | 15 | 2.74 | 0.000 |
| 0.8 | corridor | daily | 236 | 0.914 | 0.806 | 0.538 | 30 | 2.22 | 0.004 |
| 0.3 | corridor | daily | 295 | 0.911 | 0.800 | 0.621 | 30 | 2.28 | 0.014 |
| 0.3 | close | quiet | 170 | 0.879 | 0.746 | 0.568 | 15 | 2.39 | 0.182 |
| 0.3 | close | global | 172 | 0.668 | 0.627 | 0.439 | 7 | 1.00 | 0.297 |
| 0.3 | close | daily | 452 | 0.560 | 0.504 | 0.404 | 30 | 2.00 | 0.425 |

Лучший канон (`d=0.8`, close, quiet): **PF_net 1.230** (PF_gross 1.463), N=146, BS_p05
0.831, 15 месяцев, EPY 2.38, `ambiguous_same_bar_rate=0.007`. Stress spread 0.8: PF_net
1.092. Baseline (та же геометрия на всех окнах val_eval, `fixed_H`): PF_net 0.866 →
delta +0.364. Вердикт **BELOW_BAR** (PF < 1.3 и BS_p05 < 1.0; N≥100, месяцы≥3 и EPY 2.38 ≥ 1.8 пройдены).
Издержки съедают канон: PF_gross 1.46 → PF_net 1.23, при stress 0.8 → 1.09.

### Stage C — калиброванный meta-learner входа (Platt-стиль)

| метрика | значение | гейт |
|---|---|---|
| target_rate (train, X=3.0·ATR) | 0.0750 | 3–15% PASS |
| AUC meta (OOS val_select) | 0.8231 | — |
| AUC hour+ATR (OOS val_select) | 0.8215 | baseline |
| ΔAUC | **+0.0017** | ≥+0.02 FAIL |
| N_val_eval по порогу | 700 | ≥100 PASS |
| downstream PF (лучший канон) | 0.843 | ≥ frozen 1.230 FAIL |

Вердикт **DIAGNOSTIC_ONLY**: `score`+fractal-признаки не дают прироста над календарём+ATR
(ΔAUC +0.0017), downstream PF хуже frozen-канона. Калибровка входа не спасает отбор.

### Stage D — адаптивный выход по хазарду

| вариант | PF net | BS_p05 (cluster) | ΔPF vs timeout |
|---|---|---|---|
| timeout_only (baseline) | 1.214 (N=131) | — | — |
| D1 two_regime_trailing (1.5·SL0 → 1.0·SL0) | 1.020 | 0.667 | **−0.194** |
| D2 exhaustion (diagnostic) | — | — | AUC 0.741, база 0.70 |

Вердикт **DIAGNOSTIC_ONLY**: двухрежимный трейлинг хуже timeout_only (ΔPF −0.194), BS_p05
0.667. D2 (иссякание) — только диагностика, выход не выводится.

## 5. Conclusions

- **Stage A**: ROOM — потолок не убит (already-доля 0.408 < 0.5, oracle-payoff положителен).
- **Stage B**: BELOW_BAR — лучший канон PF_net 1.230 при BS_p05 0.831 (ниже 1.3/1.0). Сигнал
  замороженного фильтра не конвертируется в прибыль после canonical-издержек; stress 0.8
  дополнительно ослабляет канон.
- **Stage C**: DIAGNOSTIC_ONLY — meta-learner входа не бьёт hour+ATR (ΔAUC +0.0017) и ухудшает downstream.
- **Stage D**: DIAGNOSTIC_ONLY — адаптивный выход не бьёт timeout_only.
- **Семейный вердикт**: CANDIDATE нет ни на одной стадии. `locked_test` не открывался.
  Результаты `val_eval` — RESEARCH_ONLY/DIAGNOSTIC_ONLY, не торговый кандидат.

## 6. Limitations

- `top_fraction` (batch top-5% per split) — не фиксированный live-порог; freeze-отчёт прямо предупреждает об этом. Глобальный и дневной варианты batch-семантики равноправны.
- Внутрибаровая хронология fill — пессимистичный контракт (`SL first`/whipsaw по худшей стороне); `M5`-уточнение не использовано (в проекте нет M1). Реальная хронология может отличаться.
- OHLC трактуется как `mid`; конвенция bid/mid/ask источника не задокументирована.
- Малые N: лучший канон 146 сделок, 15 месяцев; yearly-разрез по годам слабый (EPY считается по gross_profit годов).
- 141 бар `scores` отсутствует в H1-экспорте (все selected покрыты, `entry_match_rate=1.0`) — разные барные срезы источников, причина не установлена.
- Двойной ATR: геометрия сделок и MFE/MAE — `atr14` (p50≈3.4), таргет Stage C и «затишье» — Nero `ATR` (p50≈3.0); масштабы близки (×1.1), эквивалентность не предполагается.
- **Isotonic-кривая вырождена**: `P(MFE_net>0 | breakout>k) = 1.0` на всех k сетки [0.3;2.0] (все 3980 clean-строк с `breakout>0.3` — «победы»; все 241 проигравших имеют `breakout ≤ 0.256`). Причина: порог победы `0.6/ATR` (≈0.12 ATR при exec-ATR p50≈5.0) ниже `k_min=0.3`, а `MFE ≥ breakout` по построению (exec-бар входит в окно удержания). Поэтому `d_star=0.3` — не результат анализа, а детерминированная нижняя граница сетки; кривая не несёт информации о выборе d. Оба канона (`d=0.3`, `d=0.8`) предрегистрированы, а не «обоснованы» кривой. Для следующего эксперимента нужно согласовать сетку k с порогом издержек (`k_min < 0.6/ATR`) либо изменить определение «победы». Канонов 2, а не 3.
- `n_resamples=2000` в stationary/cluster bootstrap (`run_oco_straddle.py:204,436`) вместо 10000 из скелета плана; внесено на этапе оркестратора (до просмотра PnL). Влияния на BS_p05 не обнаружено (значения согласованы между runs/stress/D1).
- Выбор лучшего канона Stage B — максимум PF_net из 12 прогонов (мягкое проклятие победителя); вердикт от этого не меняется (BELOW_BAR даже у максимума).
- Расхождение U8: Stage A вычитает `spread+slippage=0.6`, тогда как протокол брэйншторма предписывал `2×спред` (0.8 при canonical 0.4); 0.6 — оптимистичный oracle-потолок, разница 0.2/окно.
- Расширение загрузчика: `load_quiet_ratio(pre_oos_only=False)` добавлен, чтобы применить замороженный x на val_eval (исходный loader возвращал только pre-OOS, quiet-семья была бы пуста); x по-прежнему выбран на pre-OOS.

## 7. Split Disclosure

`train ≤2020` (фактически 2004-07-06…2019-06-20; далее разрыв ≈18.5 мес до `val_select`
2021-01-04 — свойство исходного датасета, причина не установлена) / `val_select 2021-2023`
(выбор правила фильтра) / `val_eval 2023-2025`
(primary OOS для OCO) / `low_n_disclosure 2026` (disclosure) / `locked_test not_opened`.
**Q1 (расхождение с протоколом брэйншторма)**: протокол предлагал `frozen test 2022-12…2026-06`;
план использует `val_eval 2023-2025` (primary OOS по `split.freeze`) + `2026` как disclosure —
раскрывается явно. Ни одна test-OOS строка не участвовала в переоценке β/μ/σ/порогов;
единственная адаптация к `val_eval` — выбор лучшего канона из 12 прогонов (максимум PF_net,
раскрыто в Limitations).

## 8. Next Step

Ни одна стадия не дала CANDIDATE, поэтому ACTIVE-трек **остаётся** с указанием следующей
стадии/направления (BELOW_BAR/DIAGNOSTIC_ONLY). Варианты направления:
1. Издержки — узкое место (PF_gross 1.46 → net 1.23; stress 1.09): без снижения round-trip
   (спред/слиппедж) или без более редких/крупных сделок конверсия не проходит.
2. Вход — Stage C показал, что `score`+fractal не добавляет к hour+ATR; другой инструмент/иная
   геометрия входа (не top-5% batch) требует нового плана.
3. Другая идея роэдмэпа (например, детектор смены режима, идея 3) — по решению пользователя.
4. Проверочный цикл с frozen правилом возможен только при CANDIDATE; сейчас его нет.

## 9. Related Materials

- План: `docs/superpowers/plans/2026-09-03-oco-straddle.md`
- Замороженный фильтр: `ML/reports/entry_based_movement_filter_freeze.json` (+ scores/cutoffs/selected)
- Артефакты: `DATA/oco_straddle/{data_check,stage_a,canonical,stage_b,stage_c,stage_d}.json`, `stage_a_rows.csv`, `stage_b_trades.csv`, `stage_b_bars.csv`, `mfe_mae.csv`, `isotonic.csv`, `hazard.json`
- Код: `statistics/oco_straddle/{frozen_loader,check_data,stage_a,stage_b,stage_c,stage_d,run_oco_straddle}.py`
- Тесты: `tests/test_oco_straddle_*.py`
- Идея: `docs/audit/best_ideas.md` §2; протоколы: `docs/archive/qoder/brainstorm-protocols.md`
