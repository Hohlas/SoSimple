# CONTEXT HANDOFF

## Current Active State

- **active track**: OCO-straddle kill-test (idea-02) — Stage A/B/C/D исполнены 2026-09-21 (план/трек зарегистрированы 2026-09-03), CANDIDATE нет (BELOW_BAR/DIAGNOSTIC_ONLY); ACTIVE остаётся с указанием направления
- latest report: `docs/reports/2026-09-03-oco-straddle.md`
- latest plan (исполнен): `docs/superpowers/plans/2026-09-03-oco-straddle.md`
- ветка: `feature/idea-02-oco-straddle` (не замёрджена в `main`)
- артефакты: `DATA/oco_straddle/{data_check,stage_a,canonical,stage_b,stage_c,stage_d}.json` + `*.csv`; код `statistics/oco_straddle/*.py` (74 теста PASS)

## Decision

OCO-straddle (`RESEARCH_ONLY`, без `locked_test`):

- **Stage A — ROOM**: медиана already-доли 0.408 (H3) < 0.5, oracle-payoff при `close` положителен; corridor-размещение не пробивается (median payoff_net −0.6).
- **Stage B — BELOW_BAR**: лучший канон `d=0.8`, placement `close`, семья «затишье» (x=1.25): PF_net 1.230 при BS_p05 0.831, N=146, 15 месяцев, EPY 2.38. PF_gross 1.463 → издержки съедают канон; stress spread 0.8 → PF 1.092. Baseline (без фильтра) PF 0.866.
- **Stage C — DIAGNOSTIC_ONLY**: ΔAUC +0.0017 над hour+ATR (гейт ≥+0.02 FAIL); N_val_eval 700; downstream PF 0.843 < frozen 1.230.
- **Stage D — DIAGNOSTIC_ONLY**: two_regime_trailing PF 1.020 против timeout_only 1.214 (ΔPF −0.194); D2 exhaustion AUC 0.741 — только диагностика.
- **Итог**: ни одного CANDIDATE; `locked_test=not_opened`; allowed_max_verdict=RESEARCH_ONLY. Проверочный цикл с frozen OCO-правилом не открывается.

Pair-spread kill-test (idea-01, закрыт 2026-08-27, decision `close`): все 7 пар убиты на Stage 1, Stage 2 не запускалась. Не переоткрывать пересмотром порогов.

## Current Diagnostic Facts (OCO)

- `data_check.json`: `entry_match_rate=1.0`; дубли времени OHLC 0 / scores 3557 (разные фрактальные события бара); `overall_missing_ohlc_bars=141` (все non-selected).
- Параметры Task 2 (train+val_select): `d_star=0.3` — нижняя граница сетки (isotonic-кривая вырождена: `P(win)=1` на всех k, выбор d не аналитический, а по построению), `SL=3.789`, `TP=1.458`, timeout 6; hazard не падает ниже 10% за 6 баров. Bootstrap — `n_resamples=2000` (не 10000 из скелета плана; внесено до PnL, влияния не обнаружено).
- Издержки — узкое место: PF_gross→net падает 1.463→1.230, stress 0.8 → 1.092.
- Stage C: `score`+fractal (cnt0/pwrsum0) не добавляют к календарю+ATR.
- Раскрытия: Q1 (val_eval 2023-2025 vs протокол 2022-12…2026-06), U8 (Stage A cost 0.6 vs 2×спред 0.8), двойной ATR-источник, лучший канон выбран максимумом PF из 12 прогонов (мягкое прокручивание победителя; вердикт не меняет).

## Do Not Do

- Не трактовать Stage B PF_net 1.230 как прибыльную систему: BS_p05 0.831 < 1.0, PF < 1.3, stress 0.8 < 1.1.
- Не открывать `locked_test` для нового выбора winner без frozen protocol.
- Не делать торговых выводов из RESEARCH_ONLY/DIAGNOSTIC_ONLY результатов.
- Не переоткрывать pair-spread пересмотром порогов/окон/состава пар.

## Next Step

1. Направление для ACTIVE OCO: издержки (снижение round-trip или более редкие/крупные сделки), либо другой вход/инструмент (Stage C не помогает), либо идея 3 роэдмэпа (детектор смены режима) по решению пользователя.
2. Опционально: замёрджить `feature/idea-02-oco-straddle` в `main` (код стабилен, 74 теста PASS).
3. Pre-existing: `tests/test_mql_telemetry_params_csv_contract.py::test_tester_ini_selects_telemetry_backtest_row` (дрейф tester .ini, к этапу не относится).

## Verification

- `./.venv/bin/python -m pytest tests/test_oco_straddle_*.py tests/test_entry_based_movement_filter_freeze.py -q` → 74 passed.
- Полный прогон воспроизводим: `./.venv/bin/python statistics/oco_straddle/run_oco_straddle.py --stage all` → `DATA/oco_straddle/stage_{a,b,c,d}.json`.
- `./.venv/bin/python statistics/oco_straddle/check_data.py` → `DATA/oco_straddle/data_check.json`.
