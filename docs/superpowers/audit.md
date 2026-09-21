# Аудит плана `docs/superpowers/plans/2026-09-03-oco-straddle.md`

Дата аудита: 2026-09-21. Аудитор: opencode (qwen3.8-max).
Метод: точечная проверка утверждений плана против первоисточников (freeze-артефакты, методология, отчёты, код pair_spread, реальные данные) + эмпирическое воспроизведение заявленных чисел скриптами на `./.venv/bin/python`.

## Итоговая оценка

| Критерий | Оценка | Комментарий |
|---|---|---|
| Локальная корректность | **НЕ ПРОЙДЕНА** | 7 критичных дефектов: 2 бага в коде Task 2 (NameError, мёртвая ветка параметрической статистики), 3 сломанных теста Task 2, предрегистрированный таргет Stage C противоречит реальным данным, N-проекция противоречит execution-контракту |
| Целостность | **ЧАСТИЧНО** | Каркас (цель → exit_decisions → задачи → отчёт) согласован; но интерфейсы Produces расходятся с кодом (Task 1/2/3), roadmap-блок противоречит содержанию плана, Stage D потребляет данные, которые Stage B не экспортирует |
| Обоснованность подхода | **ПРОЙДЕНА с оговорками** | Дизайн сильный: предрегистрация, каноны вместо грида 396, пессимистичный fill-контракт, честные раскрытия Q1/U8, all ключевые числа проекта цитируются точно. Оговорки: in-sample gate C1, нефиксированный TTL ордеров, порядок использования val_eval (Stage A → Stage B) не обоснован по 06b |

Все числовые факты плана, которые можно было проверить, воспроизведены **точно** (см. «Подтверждённые утверждения»). Проблемы сосредоточены в исполняемом коде/тестах внутри плана и в двух предрегистрационных противоречиях.

---

## Замечания

### КРИТИЧНО

#### К1. `check_oco_data()` — NameError: `spread`/`slippage` не определены в hazard-блоке
- **Место:** план, Task 2 Step 3, код `statistics/oco_straddle/check_data.py`, hazard-цикл (`hz_recs.append({... "continued": int(fav - (spread + slippage) > 0)})`, строка ~605 плана).
- **Суть:** переменные `spread` и `slippage` — параметры-дефолты функции `compute_trigger_mfe_mae`, но в `check_oco_data()` они не определены ни как локальные, ни как константы модуля. Первый же реальный прогон (`Step 4: ./.venv/bin/python statistics/oco_straddle/check_data.py`) упадёт с NameError.
- **Доказательство:** в коде модуля (план, строки 339–622) на уровне модуля объявлены только `REPO_ROOT`, `SCORES`, `OHLC_CANDIDATES`; в теле `check_oco_data` присваиваний `spread`/`slippage` нет. Проверено чтением полного кода задачи.
- **Почему важно:** Step 4 Task 2 (smoke-прогон, создающий `data_check.json` — вход для канонов Task 4) неработоспособен.
- **Исправление:** добавить константы модуля `SPREAD_CANON = 0.4; SLIPPAGE = 0.2` (или локальные переменные в `check_oco_data`) и использовать их в hazard-блоке и в вызове `compute_trigger_mfe_mae`.

#### К2. Параметрическая статистика Task 2 молча вырождается: `past[["time"]]` без ATR → все окна пропускаются
- **Место:** план, Task 2 Step 3: вызов `compute_trigger_mfe_mae(past[["time"]], ohlc, ...)` (строка ~585) и комментарий «close/ATR подтягиваются из OHLC fallback-веткой compute_trigger_mfe_mae (atr14>0, иначе пропуск со счётчиком)» (строки 577–579).
- **Суть:** в `compute_trigger_mfe_mae` есть fallback только для `close` (`o.loc[i,"close"]`), но НЕ для ATR: при отсутствии колонки `ATR` в windows `atr = np.nan` → `if not (atr > 0): continue` → пропускаются **все** окна. Заявленный в комментарии fallback на `atr14` (который существует только в `run_oco_backtest` Task 4) в этой функции отсутствует. Результат: `mfe_mae.csv` пуст, `isotonic` даёт `d_star` = fallback середины сетки, `summarize_exit_stats` → `NO_WINNERS_FALLBACK` (SL=1.5, TP=2.0), hazard → дефолт timeout=6. `canonical.json` будет собран из фабрикованных констант, а не из статистики train+val_select — это разрушает центральное обещание плана «2–3 статистически обоснованных канона, зафиксированных до просмотра val_eval PnL».
- **Доказательство:** код `compute_trigger_mfe_mae` (план, строки 396–452): `atr = float(w["ATR"]) if ("ATR" in w ...) else np.nan` — ветки чтения `atr14` из ohlc нет. Сравнить с `run_oco_backtest` (строки 1053–1062), где fallback `atr14` реализован.
- **Почему важно:** весь контур выбора канонов (d_star, SL/TP, timeout) и, следовательно, вердикт Stage B опирается на эти статистики; молчаливый fallback маскирует отказ под `DIAGNOSTIC_ONLY`.
- **Исправление:** либо передавать в `compute_trigger_mfe_mae` окна с колонкой ATR (join `atr14` из OHLC по `time` до вызова), либо добавить в функцию тот же `atr14`-fallback, что в `run_oco_backtest`, и считать счётчик пропусков; при `n_clean == 0` — статус `ABORT`, а не fallback-значения.

#### К3. Тест `test_check_oco_data_smoke` обращается к несуществующему ключу
- **Место:** план, Task 2 Step 1: `assert res["val_eval"]["selected_n"] == 333`.
- **Суть:** реализация `check_oco_data()` возвращает `{"coverage": {split: {...}}, ...}` — правильный доступ `res["coverage"]["val_eval"]["selected_n"]`. Тест как написан упадёт с KeyError, тогда как Step 4 обещает PASS.
- **Доказательство:** код `check_oco_data` (план, строки 529–548): `res = {"coverage": cov, ...}`.
- **Почему важно:** TDD-контракт плана (Step 2 FAIL → Step 4 PASS) ломается: исполнитель не отличит «тест ещё не реализован» от «тест написан неверно».
- **Исправление:** `res["coverage"]["val_eval"]["selected_n"]`.

#### К4. Тест `test_trigger_mfe_mae_from_trigger_not_close` ожидает MAE=0.1, реализация даст 0.3
- **Место:** план, Task 2 Step 1, тест B7: `assert abs(df.loc[0,"mae_atr"] - 0.1) < 1e-9`.
- **Суть:** реализация считает MAE по минимуму `low` всего окна `o.iloc[i+1 : i+1+horizon_bars]` = бары t+1..t+3 с `low = [104,103,102]` → `mae = (105−102)/10 = 0.3`. Комментарий теста («MAE=(105−104)/10=0.1») использует только бар t+1. Тест и реализация противоречат друг другу; семантика окна MAE (включает ли полный горизонт удержания) в плане не определена.
- **Доказательство:** арифметика по данным теста: `ohlc.low = [99,104,103,102,101,107]`, `horizon_bars=3`, `win = iloc[1:4]`; код `mae = (trig - float(win["low"].min())) / atr` (план, строка 441).
- **Почему важно:** MAE-статистика — вход для `SL = q90 MAE победителей`; неопределённость окна измерения меняет SL канона.
- **Исправление:** зафиксировать семантику (MAE/MFE на полном горизонте удержания — логично для выбора SL) и исправить ожидание теста на 0.3, либо сузить окно до фактического выхода и пересчитать фикстуру.

#### К5. Тест `test_ohlc_time_join_real_smoke` гарантированно падает на реальных данных: 141 отсутствующих бара
- **Место:** план, Task 2 Step 1: `assert res["missing_n"] == 0`.
- **Суть:** эмпирически 141 timestamp из `entry_based_movement_filter_freeze_scores.csv` отсутствует в `MT/MQL4/Files/XAUUSD_H1_OHLC.csv` (125 в val_eval 2023-07-18..2025-10-24, 21 в low_n_disclosure, все — `selected=false`). Тест на полном scores.csv не может дать `missing_n == 0`.
- **Доказательство:** скрипт: `set(scores.time) - set(ohlc.time)` → 141; из них selected: 0. (Команда воспроизведения сохранена в истории сессии; данные: `ML/reports/entry_based_movement_filter_freeze_scores.csv`, `MT/MQL4/Files/XAUUSD_H1_OHLC.csv`, 128594 строки, 2004-06-11..2026-08-27.)
- **Почему важно:** для selected-окон coverage полный (333/333 val_eval join-ятся, проверено), но тест как написан блокирует Step 4; расхождение также означает, что OHLC-экспорт и scores построены из немного разных барных срезов — это нужно знать до Stage B.
- **Исправление:** ограничить тест выбранными окнами (`scores[scores.selected]`) и/или заменить `== 0` на документированный допуск с раскрытием (например, `missing among selected == 0`, `missing overall` — в warnings `data_check.json`).

#### К6. Stage C: предрегистрированный таргет (X=1.5) несовместим с gate `target_rate ∈ [3%,15%]` — на реальных данных ~32%
- **Место:** план, Task 6 «Замороженные решения»: таргет `1 = entry_movement_3 > 1.5·ATR_row`, smoke-лог «`target_rate_train` обязан быть 3–15%, иначе BREAK — таргет вырожден».
- **Суть:** эмпирически на train+val_select (56 915 строк после join scores ↔ Nero labeled по time): доля `entry_movement_3 > 1.5·ATR` = **31.9%** (ATR из Nero, Atr.Slow) или **35.8%** (atr14 из OHLC). Медиана `entry_movement_3` = 3.2 при медиане ATR = 3.0 — таргет-рейт ~32% неизбежен. Gate 3–15% сработает как BREAK при первом же прогоне, хотя таргет не вырожден — просто константа X=1.5 и диапазон гейта не согласованы с распределением данных.
- **Доказательство:** скрипт на реальных файлах (`ML/reports/entry_based_movement_filter_freeze_scores.csv`, `DATA/Nero_XAUUSD_{train,validation}_labeled.csv`): `target rate = 31.88%` (Nero ATR), `35.8%` (atr14); p50 `entry_movement_3` = 3.2, p50 ATR = 3.0.
- **Почему важно:** план запрещает менять замороженные числа после просмотра PnL, но здесь BREAK наступит до всякого PnL — исполнитель окажется в тупике: либо нарушить предрегистрацию, либо остановить Stage C. Оба исхода не заложены в exit_decisions.
- **Исправление:** ДО первого прогона (что план сам разрешает: «изменение после просмотра PnL — только документированным решением»; PnL ещё не просматривался) либо пересчитать X так, чтобы target_rate попал в 3–15% (по медианам это X≈3–4·ATR), либо расширить/обосновать диапазон гейта, зафиксировав решение письменным amendment в плане.

#### К7. N-проекция (строка 640) не соответствует предрегистрированному execution-контракту: TTL ордера не зафиксирован
- **Место:** план, Global Constraints («цена входа — триггер `entry ± d·ATR` ... **на следующем баре** после сигнала»), Task 4 `run_oco_backtest` (триггер проверяется только на баре `t+1`), строка 640 «Проекция N (Q2)».
- **Суть:** процитированные в строке 640 trigger-доли «d=0.5: 99% (H3) / 100% (H6), d=1.0: 80%/94%, d=1.5: 51%/75%» воспроизводятся **только** если ордер живёт всё окно H (вход на любом баре t+1..t+H) — я проверил, числа совпадают точно. Но контракт и код-скелет допускают вход лишь на баре t+1. При next-bar-only семантике фактические trigger-доли: **d=0.5: 80% (N=266), d=1.0: 36% (N=120), d=1.5: 13% (N=44)** из 333 окон — до вычета overlap-ограничения «одна позиция» (−~35% по greedy-оценке плана). Для d≥1.0 gate `N≥100` под угрозой, для d=1.5 недостижим; при этом d_star из isotonic Task 2 (тоже считается только по t+1-триггерам) может указать именно на большие d.
- **Доказательство:** скрипт-репродукция на `XAUUSD_H1_OHLC.csv` + 333 selected окна val_eval: window-семантика → 99/100, 80/94, 51/75 (совпадает с планом); t+1-семантика → 80/36/13. Код скелета: `bar = ohlc.loc[exec_idx]` — единственный бар проверки (план, строки 1073–1077).
- **Почему важно:** от TTL ордера зависят N-гейт, состав канонов и интерпретация whipsaw-контракта; это параметр execution-контракта, который по методологии 12 и правилам самого плана должен быть предрегистрирован до запуска. Сейчас план предрегистрировал две несовместные вещи.
- **Исправление:** явно зафиксировать в Global Constraints одно из двух: (а) ордер живёт H баров (тогда согласовать `run_oco_backtest`/`compute_trigger_mfe_mae` с window-семантикой и определить порядок снятия OCO при касании обеих ног на разных барах), либо (б) only-next-bar (тогда пересчитать проекцию N: 266/120/44 до overlap) и признать, что каноны с d≥1.0 не пройдут N-гейт.

### ВАЖНО

#### В1. Whipsaw-числа в строке 640 измерены по окну H3, но подписаны «в баре t+1»
- **Место:** план, строка 640: «Whipsaw (оба триггера в баре t+1, H3): d=0.5 — 37.5%, d=1.0 — 7.5%, d=1.5 — 1.2%».
- **Суть:** числа 37.5/7.5/1.2% воспроизводятся точно как «обе ноги сработали в пределах окна H3»; для бара t+1 реальные значения: **12.0% / 0% / 0%**. Пессимистичный whipsaw-контракт Task 4 применяется именно к бару t+1 (`hit_up and hit_dn` на exec-баре), поэтому фраза «пессимистичный контракт наиболее нагружен на d=0.5» верна качественно, но количественно нагрузка завышена втрое, а для d≥1.0 whipsaw на exec-баре не наблюдался вовсе.
- **Доказательство:** скрипт-репродукция: bar-t+1 whipsaw 12.0/0.0/0.0%; H3-window whipsaw 37.5/7.5/1.2% (точно как в плане).
- **Почему важно:** whipsaw-доля — аргумент предрегистрации пессимистичного контракта и будущей интерпретации результатов Stage B; некорректная атрибуция исказит отчёт. Взаимосвязано с К7 (семантика окна).
- **Исправление:** переподписать число как «оба триггера в окне H3» и добавить реальный bar-t+1 whipsaw rate; в `ambiguous_same_bar_rate` Stage B считать именно exec-бар.

#### В2. Gate C1 (ΔAUC на val_select) — in-sample: модель фитуется на тех же строках val_select
- **Место:** план, Task 6: «Fit: все scored строки `train+val_select`», «Gate C1: `AUC_meta − AUC_hourATR ≥ +0.02` на `val_select`»; docstring `fit_entry_calibrator` («in-sample для gate C1 используется val_select-срез вызывающим кодом»).
- **Суть:** если fit включает val_select, то AUC на val_select — in-sample метрика; gate +0.02 систематически завышен для обеих моделей, но не обязательно одинаково (meta-модель с 7 признаками переобучается сильнее hour+ATR-бейзлайна с 3). Методология 03/06 и урок A3 («тройное использование одного validation») требуют out-of-sample для отборочного гейта.
- **Доказательство:** текст Task 6 (fit-множество = train+val_select; gate = val_select). В коде `fit_entry_calibrator` AUC считается на том же `d`, на котором был fit.
- **Почему важно:** C1 — отборочный gate, решающий судьбу Stage C; in-sample ΔAUC — ровно тот класс ошибок, которые A3 перечисляет как типовые.
- **Исправление:** fit на train (≤2020), ΔAUC на val_select (2021–2023) out-of-sample; порог duty-cycle — на fit-множестве. Это сохраняет «1 fit + 1 порог» бюджета.

#### В3. `load_selected_windows` обещает поля, которых нет в источнике
- **Место:** план, Task 1 Produces: «с `decision_time`/`score`/`cutoff`/ATR»; Self-Review: «load_selected_windows -> DataFrame[time,score,selected,ATR,close]».
- **Суть:** колонки `entry_based_movement_filter_freeze_scores.csv` — `split,split_row_id,time,year,score,entry_movement_3,selected` (проверено); ни `decision_time`, ни `cutoff`, ни `ATR`, ни `close` там нет, и код-скелет возвращает их как есть. Downstream (Task 2/3/4) зависят от ATR/close — источник не подключён (частично это же корень К2).
- **Доказательство:** `head -1` scores.csv; код `load_selected_windows` (план, строки 196–202).
- **Почему важно:** расхождение интерфейса и реализации — источник скрытых пропусков/фабрикаций при исполнении (см. К2).
- **Исправление:** либо документировать реальный состав колонок и явный join ATR/close из OHLC/Nero на стороне вызывающего, либо расширить загрузчик join-ом с фиксацией источника ATR.

#### В4. Task 2 Produces не соответствует реализации (контракт времени входа не проверяется)
- **Место:** план, Task 2 Produces: `validate_entry_time_contract(df) -> list[str]` с проверкой `feature_time <= signal_time < feature_available_time <= decision_time <= entry_open`; `time_alignment_rate`, `gap_hours`, `compute_daily_top5_coverage`, `atr_ratio_stats`; «Обязательные проверки»: `entry_match_rate≥0.99`, `time_position_mismatches==0`.
- **Суть:** реализация `validate_entry_time_contract(scores, ohlc) -> dict` проверяет только наличие бара; функций `compute_daily_top5_coverage`, `atr_ratio_stats` (как отдельной), полей `time_alignment_rate`, `gap_hours`, метрик `entry_match_rate`/`time_position_mismatches` в коде нет. Term-контракт времени входа (ключевая защита от leakage исполнения) фактически не проверяется нигде в Task 2.
- **Доказательство:** сопоставление Produces (план, строка 244) и кода (строки 339–622); `entry_match_rate`/`time_position_mismatches` в коде плана отсутствуют (grep по документу).
- **Почему важно:** «Обязательные проверки» ссылаются на метрики preflight аудита 07-02 (`docs/reports/2026-07-02-regression-updn-already-moved-audit.md:41-42` — там они есть: `time_position_mismatches = 0`, `entry_match_rate = 1.0`), но код их не производит — проверка останется декларацией.
- **Исправление:** привести Produces и код в соответствие: либо удалить необещанные метрики, либо добавить реализацию (join-рейты, gap_hours, term-контракт).

#### В5. Roadmap-блок (уже закоммичен) противоречит плану: «двухступенчатый», «без ML-обучения»
- **Место:** план, Task 0 Step 1 (цитата ACTIVE-блока); фактический `docs/superpowers/roadmap.md` (commit `9a82bc4`); Goal плана («четырёхступенчатый поиск», ступень C — «калиброванный meta-learner входа»).
- **Суть:** зарегистрированный трек описан как «двухступенчатый kill-тест ... без ML-обучения», тогда как план — четырёхступенчатый (A/B/C/D) и Stage C обучает `LogisticRegression` (1 fit + порог). Блок в roadmap и в плане дословно совпадают, т.е. противоречие внесено самим планом.
- **Доказательство:** `docs/superpowers/roadmap.md` строки ACTIVE-блока; план Task 6 (`fit_entry_calibrator`, sklearn LogisticRegression).
- **Почему важно:** roadmap — точка навигации для следующих сессий; «без ML-обучения» занижает search budget и ожидания от трека (в budgets плана Stage C учтён как «1 meta-learner + порог»).
- **Исправление:** обновить roadmap-блок (и цитату в Task 0) на «четырёхступенчатый (A/B/C/D), RESEARCH_ONLY, Stage C — одна калиброванная логистическая модель».

### УЛУЧШЕНИЕ

#### У1. Неточные ссылки на строки/файлы
- `statistics/pair_spread/backtest.py:123` — cap `min(pf, 1e6)` фактически на строке **145** (123 — `def stationary_bootstrap_ci`). Паттерн воспроизведён верно, номер строки нет.
- `freeze.json:99,122` — `locked_test: not_opened` на строках 99, 116, **120**, 127, 514; строка 122 его не содержит.
- `docs/dataset_description.md:15,72` — строка 72 верна (`fractal_atr`, idx 21, Atr.Fast); `ATR = Atr.Slow` — строка **21**, строка 15 — заголовок таблицы.
- `load_quiet_ratio` docstring: «idx 21 = fractal_atr ... (p50=0.90, NaN=0)» — измеренный p50 самого `fractal_atr` = **3.4** (цена), NaN=0 ✓; 0.90 ≈ p50 отношения ratio (0.938). Фраза читается как статистика fractal_atr и вводит в заблуждение.
- **Исправление:** поправить номера строк и переформулировать docstring («p50 ratio ≈ 0.94»).

#### У2. Открытый вопрос 7 ссылается на несуществующий ключ `run_config.instrument`
- **Место:** план, «Открытые вопросы», п.7: «проверить по `ML/reports/entry_based_amplitude_movement.json: run_config.instrument`».
- **Суть:** ключи `run_config`: `schema_version, profiles, models, seeds, horizons, target_family, target_unit_contract, selection_policy, split_policy, output_prefix, requested_threads, effective_threads` — `instrument` отсутствует (проверено парсингом JSON).
- **Исправление:** указать реальный источник инструмента (например, `source_*_path` в `freeze.json` / файлы `Nero_XAUUSD*`, `XAUUSD_H1_OHLC.csv`).

#### У3. Task 3: расхождение Produces и кода; «дополнительные» функции не перечислены в обязательных добавлениях
- **Место:** план, Task 3 Produces: `idealized_payoff(row, ohlc_window, d_grid=(0.5,1.0,1.5), ...) -> dict[d, payoff]`; код: `idealized_payoff_for_row(row, window, d, ...) -> dict` (один d). Тесты используют `idealized_payoff_for_row` — т.е. код/тесты согласованы, Produces нет. `compute_daily_top5_windows` и `compute_quiet_windows` заявлены в Produces, но в скелете их нет и (в отличие от Task 4, где B5-добавления перечислены явно) они не помечены как «реализуется дополнительно».
- **Исправление:** синхронизировать имя/сигнатуру в Produces; добавить для Task 3 явный список «реализуется до прогона» (daily top-5%, quiet-окна, placement-разрез), по образцу B5 в Task 4.

#### У4. Task 4 Step 4: «Expected: PASS (5 тестов)» — в файле 8 тестов
- **Доказательство:** подсчёт `def test_` в листинге `tests/test_oco_straddle_stage_b.py`: single_long, whipsaw_pessimistic, whipsaw_worst_side, gross_net, no_trigger, pf_bootstrap, yearly_pf, select_canonical = 8.
- **Исправление:** «PASS (8 тестов)».

#### У5. Stage D потребляет побаровые MAE/MFE-so-far, которые Stage B не экспортирует
- **Место:** план, Task 7 Consumes: «сделки Stage B (MAE/MFE-so-far по барам)»; Task 4 B5-добавления: поля `placement/sl/tp/exit_mode` в `OcoTrade` — побаровых рядов нет; `stage_b_trades.csv` в схеме Task 5 тоже не описывает побаровые колонки.
- **Исправление:** добавить в Task 4 (B5) требование: экспорт побаровой траектории сделки (bars_held, mae_so_far_atr, mfe_so_far_atr, momentum_2b_atr) в `stage_b_trades.csv` или отдельный артефакт — иначе D2 нечем фитить.

#### У6. ATR для геометрии ног (atr14 OHLC) и ATR для таргета Stage C (Nero `ATR` = Atr.Slow) — разные индикаторы
- **Место:** план, Task 4 (fallback `atr14`), Task 2 Consumes («ATR_short (fractal_atr / ATR 14), ATR_long (ATR / Atr.Slow)»), Task 6 (таргет `1.5·ATR_row` из Nero-строки).
- **Суть:** эмпирически p50 atr14 = 2.83, p50 Nero ATR = 3.0 — близки, но это разные инструменты (ATR(14) OHLC vs Atr.Slow MT4-индикатора). SL/TP-каноны выражены в atr14-единицах (Task 2/4), таргет Stage C — в Atr.Slow-единицах; кросс-семейная сопоставимость «1.5 ATR» молчаливо предполагает их эквивалентность.
- **Статус:** факт различия подтверждён; влияние на результат — **неподтверждённая гипотеза** (масштабы близки).
- **Исправление:** зафиксировать в плане один ATR-источник для всей геометрии сделок и таргетов либо раскрыть подмену в Limitations.

### ВОПРОС / НЕПОДТВЕРЖДЁННОЕ

#### ВО1. «~396 при слепом гриде» — арифметика не воспроизводится
- **Место:** план, Task 4 Search budget; Открытый вопрос 6.
- **Суть:** из перечисленных осей (d=3 × SL=4 × TP=4 × H=2 × placement=2 × семья=3 = 1152; ×2 spread = 2304) число 396 не выводится. Возможно, оно из более ранней версии плана (без семей окон/стресса). Утверждение приблизительное («~»), на решения не влияет, но проверить его по текущим осям нельзя.
- **Статус:** неподтверждённое число; не ошибка в строгом смысле.
- **Исправление:** либо привести расчёт 396, либо заменить на «>1000».

#### ВО2. Stage A (oracle) принимает ROOM/NO_ROOM решение на val_eval — соотношение с 06b не раскрыто
- **Место:** план, Task 3 «Обязательные проверки»: «median payoff считается на frozen OOS (val_eval)»; `docs/methodology/06b-oracle-preflight.md:61` («Test split не используется для oracle-выбора»), :46 («Выбрать лучшие зоны только внутри разрешённого research split»).
- **Суть:** Stage A не выбирает параметры (d_star/SL/TP берутся из train+val_select — соответствует 06b), а применяет предрегистрированное бинарное правило, и вердикт ограничен RESEARCH_ONLY. Но формально oracle-метрика на OOS-сплите участвует в решении «запускать ли Stage B на том же сплите». План это явно не обосновывает; best_ideas.md и протокол брэйншторма предполагали kill-тест именно на frozen-окне, так намерение, вероятно, сознательное.
- **Статус:** вопрос, не подтверждённая ошибка.
- **Исправление:** добавить в план одну фразу-обоснование со ссылкой на 06b (kill-gate ≠ oracle-выбор зон; параметры не выбираются на val_eval).

#### ВО3. «Stage B дополнительно требует ≥3 месяца покрытия» — источник
- Подтверждено: `docs/methodology/06-temporal-split.md:64` («сделки покрывают минимум 3 календарных месяца; иначе regime-local diagnostic»). План цитирует как «методология 06» — верно. Замечаний нет; фиксирую как подтверждённое.

---

## Подтверждённые утверждения (проверено эмпирически, расхождений нет)

Хэши и контракт:
- sha256 `entry_based_movement_filter_freeze.json` = `52c33401...abaa` ✓; `entry_based_movement_filter.json` = `b72f088c...` ✓ (совпадает с `source_movement_filter_hash` — трактовка плана верна); `entry_based_amplitude_movement.json` = `b79c7cc6...` ✓.
- `rule_hash` = `56361f12...deaf` ✓, `frozen_config_hash` = `ee2701d0...86b6` ✓, `contract_status.status = PASS` ✓, `locked_test = not_opened` ✓ (строка 99 и др.), `verdict = FROZEN_MOVEMENT_FILTER_FOR_NEXT_RESEARCH_PLAN` ✓, `frozen_rule` побайтно равен `FROZEN_RULE_EXPECTED` из Task 1 ✓.
- Ключ `score_cutoffs` в freeze.json = null ✓; значения из cutoffs CSV: train 7.77124142635351, val_select 9.01539654586606, val_eval 14.313095375478142 ✓ (тест Task 1 пройдёт).
- `freeze_gate_failures(metrics)` на композиции из плана возвращает `[]` ✓ (тест `test_validate_splits_no_failures` пройдёт); `freeze_gate_failures` существует в `ML/baseline/benchmark_entry_based_movement_filter_freeze.py:399` ✓; импорт namespace-пакетом работает без `__init__.py` ✓.
- val_eval: selected_n=333, total 6646 ✓; low_n_disclosure: 59 ✓; `random_baseline.p95_movement_lift` = 1.091 < 1.15 ✓; `validation_metrics.val_eval.movement_lift` = 2.48 > 2.0 ✓; yearly selected_n ≥ 50 (гейт freeze) ✓.
- 21 существующий freeze-тест ✓ (`tests/test_entry_based_movement_filter_freeze.py`).

Числа строки 640 «Проекция N (Q2)» (воспроизведены скриптом на реальных данных):
- Trigger-доли от close в window-семантике: d=0.5: 99%/100%, d=1.0: 80%/94%, d=1.5: 51%/75% ✓ точно. (См. К7: семантика окна vs контракт next-bar.)
- Corridor N=20 (включая бар t), H6: d=0.5: 43%, d=1.0: 34% ✓ точно.
- Доля окон с зазором <6ч: 60.5% (план: 60.4%) ✓; greedy non-overlap: 217 (3h) / 145 (6h) ✓ точно.
- Whipsaw 37.5/7.5/1.2% ✓ точно — но как «в окне H3», см. В1.

Данные и форматы:
- Daily top-5%: медиана 10 строк/сутки, max 16 (val_eval), дней n≥20 в val_eval нет, train 33 из 3835, n≥10 покрывает 452 из 636 дней val_eval ✓ всё точно (колонки scores.csv = `split,split_row_id,time,year,score,entry_movement_3,selected` ✓).
- Quiet-ratio: pre-OOS N=53821, p50=0.938, p95=1.375, p99=1.647 ✓ (план: 0.94/1.38/1.65); новая сетка x: 17.0/13.0/9.5/7.5% ✓ точно; старая сетка: 2.09/0.31/0.17/0.02% ✓ (план: 2.1/0.3/0.2/0.02).
- Raw Nero_XAUUSD.csv: 22 поля в fractal0 ✓; labeled: 23 поля ✓; idx 21 = FractalAtr, NaN rate 0 ✓; idx 8 = Pwr(PwrSum), idx 9 = Cnt ✓ (`docs/dataset_description.md` раскладка + `lib_PIC.mqh:266` Cnt, `:278` PwrSum ✓).
- `XAUUSD_H1_OHLC.csv`: sep `;`, колонки time/open/high/low/close/volume/atr14 ✓, 2004–2026, atr14≤0 в 0.01% строк; M1 в проекте нет, только `<SYM>_M5_OHLC.csv` ✓; `XAUUSD_M5_OHLC.csv` покрывает 2004–2026 (1.49M строк) — M5-диагностика возможна ✓; `DATA/XAUUSD_H1_OHLC.csv` (второй кандидат) существует ✓.
- Все 333 selected окна val_eval join-ятся с H1 OHLC и имеют atr14>0 ✓.

Источники решений и методология:
- `docs/audit/best_ideas.md` Тир 1 §2 = OCO-стрэддл ✓; kill-пороги (≥0.5 already / payoff≤0 при всех d; PF<1.3 / CI≤1.0) ✓; строка 47 (цитата в коде Task 3) ✓; идея 3 = «Детектор смены режима» ✓.
- `docs/archive/qoder/brainstorm-protocols.md:1425+` = секция «Амплитудный OCO-стрэддл» ✓; frozen test 2022-12..2026-06 (расхождение Q1 раскрыто честно) ✓; «плечо k·ATR + 2×спред» (U8: план использует 0.6 и раскрывает расхождение 0.2) ✓.
- Retrospective: 2.11 «57% строк ≥50% движения» ✓; 2.12 «spread 0.2→PF 3.27, 0.8→1.32» ✓; chronology fix 07-29 убил locked-кандидата (PF 2.82–3.42→0.82–0.94) ✓; «150 экспериментов, 0 прохождений PF≥1.3» ✓; автовыбор 2.4/2.12 (A3:13) ✓.
- `docs/reports/2026-07-02-regression-updn-already-moved-audit.md`: H3 median already_up_share 0.4356, share≥50% 0.5729 ✓ точно; preflight `time_position_mismatches=0`, `entry_match_rate=1.0` в отчёте есть ✓ (но см. В4 — код плана их не считает).
- `docs/reports/2026-04-08-ml-exit-validation-first.md`: timeout_only PF 1.1699 (≈1.17) ✓, profit_guard 1.1593 (≈1.159, «фактически ничья») ✓.
- `11-robustness.md`: `effective_profit_years = 1/sum(share_y²)`, порог `≥ max(1.5, 0.6·n_years)` ✓ (строки 85, 91); stationary/block bootstrap вместо iid ✓ (строка 40).
- `12-backtest-costs.md:78-110`: M5 как execution diagnostic, fallback «SL first», ambiguous_same_bar_rate обязателен ✓ — план цитирует корректно; spread grid 1x canonical / 2x stress ✓; missed opens <5% ✓.
- `06-temporal-split.md`: sample gates (validation trades ≥100, ≥30 на сторону) ✓; 3 месяца покрытия (:64) ✓; embargo 24h в freeze-config ✓.
- `A4-verdicts-stop-conditions.md`: статусы `diagnostic_only/research_only/candidate/production_candidate` ✓; «переход из поискового в проверочный требует нового плана» ✓ — конструкция «CANDIDATE → новый проверочный цикл» плана согласована.
- `16-reporting-audit.md`: секции Multiple Testing Context / Split Disclosure / lifecycle_status / origin_bias / allowed_max_verdict / forbidden_interpretations ✓ — шаблон отчёта Task 8 соответствует.
- Pair-spread: spec `2026-08-17-pair-spread-design.md` §3.3 (таймфреймы) ✓, §4 (mid-конвенция, «вход и выход — на открытии следующего бара») ✓; отчёт `2026-08-27-pair-spread.md` со структурой Context/What Was Done/Conclusions/Limitations/Next Step ✓; `run_pair_spread.py` sys.path-паттерн ✓; `tests/test_pair_spread_*.py` importlib-паттерн ✓; `check_data.py` в pair_spread существует ✓.
- Search budget: `filter_search_budget.evaluated_candidates = 32` в freeze.json ✓ («movement-filter 32»).
- Task 0: commit `9a82bc4` существует, меняет только `roadmap.md`, ACTIVE-блок дословно совпадает с цитатой плана ✓; pair-spread в CLOSED с датой 2026-08-27 ✓.
- `available_at_decision_time=true` в `entry_based_amplitude_movement.json` ✓; `decision_time: pre_entry_decision` в selection_policy freeze.json ✓.
- Аналитически прогнаны все синтетические тесты Tasks 3, 4, 6, 7 против кода-скелета: ожидаемо PASS (включая whipsaw-worst-side B4, gross/net B6, канон-селектор B8, two-regime trailing, exhaustion epsilon, cluster bootstrap). Исключения — Task 2 (К3, К4, К5).

---

## Сводка

План методологически сильный и опирается на точно процитированные первоисточники: все проверенные числовые факты (хэши, cutoffs, 333/6646/59, 0.4356/0.5729, 57%, 3.27→1.32, 1.17/1.159, quiet-распределение, daily-статистика, trigger/corridor/greedy-проекции) воспроизведены без расхождений. Раскрытия Q1/U8/search-budget честные, замена грида 396 на 2–3 статистических канона обоснована A3/11/12.

Блокирующие проблемы — в исполняемом содержимом: код Task 2 не запускается (К1) и молча фабрикует канонические параметры (К2), три теста Task 2 не могут пройти (К3–К5), предрегистрация Stage C внутренне противоречива (К6), а execution-контракт не фиксирует TTL ордера, из-за чего N-проекция и whipsaw-статистика описывают другую стратегию, чем симулятор (К7, В1). Все семь критичных пунктов исправимы до первого прогона без нарушения правила «числа заморожены до Stage A/B» — PnL ещё не просматривался, и план сам допускает документированные pre-run-исправления (как уже сделано для x_grid и дневного порога).

Рекомендация: внести amendment в план (К1–К7, В1–В5), затем исполнять Task 1+ по TDD; Task 0 не трогать (исполнен), кроме синхронизации формулировки roadmap (В5).
