---
last_updated: 2026-09-21
sources: 1
status: completed
---

# OCO-стрэддл (idea-02)

> Предрегистрированный четырёхступенчатый поиск прибыльной амплитудной OCO-системы (без предсказания знака) на окнах замороженного movement-фильтра (`simple_combined`/H3/top5%/`extra_trees_small`). Итог: Stage A ROOM, Stage B BELOW_BAR (лучший канон PF_net 1.230, BS_p05 0.831), Stage C/D DIAGNOSTIC_ONLY. CANDIDATE нет; `locked_test` не открывался.

## Хронология

- **2026-09-03**: написан план `docs/superpowers/plans/2026-09-03-oco-straddle.md`; трек зарегистрирован как ACTIVE (Task 0).
- **2026-09-21**: amendments B5/К1–К7 (формулировки, TTL=H, cost-константы, ATR-роли) до просмотра PnL.
- **2026-09-21 (исполнение)**: реализованы 6 модулей + оркестратор `statistics/oco_straddle/` + 74 теста; Stage A/B/C/D прогнаны; отчёт `docs/reports/2026-09-03-oco-straddle.md`; ACTIVE остаётся (BELOW_BAR/DIAGNOSTIC_ONLY).

## Ключевые результаты

### Stage A — потолок (val_eval, 333 окна)

| горизонт | median already-share | share ≥50% | payoff_net d0.5 | d1.0 | d1.5 |
|---|---|---|---|---|---|
| H3 | 0.408 | 0.414 | +13.91 | +6.79 | −0.18 |
| H6 | 0.338 | 0.324 | +23.37 | +16.18 | +8.37 |

Вердикт **ROOM** (already < 0.5, oracle-payoff при `close` > 0). `corridor`-размещение не
пробивается (median payoff_net −0.6 при всех d/H).

### Stage B — каноны (canonical spread 0.4, pessimistic fill)

Лучший канон: `d=0.8`, placement `close`, семья «затишье» (x=1.25) — PF_gross 1.463 →
**PF_net 1.230**, BS_p05 0.831, N=146, 15 месяцев, EPY 2.38 (гейт 1.8 пройден), whipsaw 0.7%.
Stress spread 0.8 → PF_net 1.092. Baseline без фильтра PF_net 0.866. Вердикт **BELOW_BAR**.

Параметры Task 2: isotonic-кривая **вырождена** (`P(win)=1` на всех k; `d_star=0.3` — нижняя
граница сетки, а не результат анализа), `SL=3.789`, `TP=1.458`, timeout 6; bootstrap `n=2000`.

### Stage C — meta-learner входа

ΔAUC над hour+ATR на OOS val_select **+0.0017** (гейт ≥+0.02 FAIL); N_val_eval 700 (PASS);
downstream PF 0.843 < frozen 1.230. **DIAGNOSTIC_ONLY**.

### Stage D — адаптивный выход

two_regime_trailing PF 1.020 против timeout_only 1.214 (ΔPF −0.194, cluster BS_p05 0.667).
D2 exhaustion AUC 0.741 — диагностика. **DIAGNOSTIC_ONLY**.

## Выводы

- Потолок Stage A не убит, но конверсия в прибыль после canonical-издержек не проходит:
  PF_gross 1.463 → net 1.230, stress 0.8 → 1.092. Издержки — узкое место (согласуется с 2.12).
- `score`+fractal-признаки не добавляют к календарю+ATR (Stage C ΔAUC +0.0017) — входной
  meta-learner не спасает отбор.
- Адаптивный выход (Stage D) не бьёт timeout_only.
- Ни одного CANDIDATE; результаты RESEARCH_ONLY/DIAGNOSTIC_ONLY, `locked_test=not_opened`.

## Открытые вопросы

- Снижение round-trip (спред/слиппедж) или более редкие/крупные сделки — единственный путь,
  который данные не закрыли; требует нового плана.
- Другая геометрия входа (не batch top-5%) и другой инструмент — вне рамок этого протокола.
- Внутрибаровая хронология fill — пессимистичный контракт без M5-уточнения (в проекте нет M1).

## Источники

- [docs/reports/2026-09-03-oco-straddle.md](../../docs/reports/2026-09-03-oco-straddle.md) — полный отчёт этапа.
- `docs/superpowers/plans/2026-09-03-oco-straddle.md` — план (Tasks 0–8).
- `DATA/oco_straddle/{data_check,stage_a,canonical,stage_b,stage_c,stage_d}.json` — structured artifacts.
- `ML/reports/entry_based_movement_filter_freeze.json` — замороженный фильтр (`locked_test=not_opened`).
- Ветка `feature/idea-02-oco-straddle` (не замёрджена в `main`).
