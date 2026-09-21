# Wiki Index — SoSimple
> LLM-maintained catalog of synthesized wiki pages.
> Auto-generated integrity map of the whole repo: [REPO_integrity.md](REPO_integrity.md).
> Module registry (canonical, do not duplicate here): [MODULE_INDEX.md](../MODULE_INDEX.md).

## How to use (agents)
- This file is the entry point for synthesized knowledge. Read it before answering questions.
- For modules and code: use [MODULE_INDEX.md](../MODULE_INDEX.md), not wiki pages.
- For pipeline/architecture: use [docs/DATA_FLOW.md](../docs/DATA_FLOW.md) and [AGENTS.md](../AGENTS.md).
- For current operational state: use [CONTEXT_HANDOFF.md](../CONTEXT_HANDOFF.md).
- For docs/ artifacts: use [docs/README.md](../docs/README.md).
- Wiki pages below represent synthesis that has no canonical home in the project files.

---

## Research

Cross-report synthesis of experiment results and evolution of approaches.

| Page | Covers | Reports |
|------|--------|---------|
| [signal-quality-research.md](research/signal-quality-research.md) | V2 -> V3 -> Path Atlas -> Quality Filter -> Archetype Bridge: main research arc | 7 reports (04-01 — 04-04) |
| [execution-tracks-overview.md](research/execution-tracks-overview.md) | Обзорная страница execution-треков: сравнение треков, открытые вопросы, навигация по подстраницам | 40 reports |
| &nbsp;&nbsp;↳ [execution-tracks-early-research.md](research/execution-tracks-early-research.md) | §1-3: Exit Policy, Outcome-Aligned, Triple Barrier | 4 reports (04-08) |
| &nbsp;&nbsp;↳ [execution-tracks-entry-path-v1.md](research/execution-tracks-entry-path-v1.md) | §4: Entry Path v1 + quantile research + cross-instrument + PF uplift | 14 reports (04-08 — 04-24) |
| &nbsp;&nbsp;↳ [execution-tracks-take-skip-v2.md](research/execution-tracks-take-skip-v2.md) | §5: Take/Skip v1 matrix + v2 handoff + trailing stop + execution policy + feature ablation | 10 reports (04-17 — 04-22) |
| &nbsp;&nbsp;↳ [execution-tracks-robustness-plus-portfolio.md](research/execution-tracks-robustness-plus-portfolio.md) | §6-7: Cross-Instrument Robustness + Portfolio Correlation | 2 reports (04-24) |
| &nbsp;&nbsp;↳ [execution-tracks-telemetry-plus-mql.md](research/execution-tracks-telemetry-plus-mql.md) | §8-9: Telemetry Demo + MQL Runtime Architecture + Contract Hardening | 2 reports (04-27 — 04-29) |
| &nbsp;&nbsp;↳ [execution-tracks-live-safe-audit.md](research/execution-tracks-live-safe-audit.md) | §10-13: Live-Safe ML Audit + Retrain + Quantile + Take/Skip Probe | 4 reports (05-05) |
| &nbsp;&nbsp;↳ [execution-tracks-reproducibility-plus-parity.md](research/execution-tracks-reproducibility-plus-parity.md) | §14-17: CPU/GPU Reproducibility + Live-Safe Reproducibility + MT4 Parity | 4 reports (05-07) |
| &nbsp;&nbsp;↳ [execution-tracks-reconciliation-plus-audit.md](research/execution-tracks-reconciliation-plus-audit.md) | §18-20: Online/Tester Reconciliation + Candidate-Source Audit + Direct Direction Improvement | 3 reports (05-12 — 05-15) |
| &nbsp;&nbsp;↳ [execution-tracks-direct-direction-audit.md](research/execution-tracks-direct-direction-audit.md) | §21: Direct Direction Audit + Rebuild + Transformer Encoder | 4 reports (05-15 — 05-21) |
| &nbsp;&nbsp;↳ [methodology-cycle-candidate-source-v2.md](research/methodology-cycle-candidate-source-v2.md) | Candidate-source v2 methodology cycle: live-safe protocol, Stage 09/10 invalidation | 1 report (05-25) |
| &nbsp;&nbsp;↳ [limit-order-feature-foundation.md](research/limit-order-feature-foundation.md) | Limit-order entry, feature ablation, direction-only signal, fractal channel ablation, RF GridSearch | 5 reports (05-29 — 06-05) |
| [fractal-stop-research.md](research/fractal-stop-research.md) | Stage 1—6.3 + Regression Up/Dn target line: breach, fav, exit, walk-forward, Transformer, A7-аудит, profile screening, time-to-breach reformulation, price/ATR ablation, outcome-based triple-barrier, H12/H6 geometry and price-action parity check, `range_w1_atr` post-mortem, target foundation, ratio audit, already-moved audit, next-open entry target foundation, entry-based price-feature matrix, fractal selection ablation, closeout, powerful tabular capacity check, ordered sequence Transformer, amplitude movement-regime audit, bounded movement filter, freeze-репликация, repaired direction-inside-mask reject, rich-features full grid, narrow seed-stability replication, `fractal0_price` retest-zone oracle, полный Fractal0 entry/exit grid, stop-policy grid, entry-quality filter, rich-entry quality search, normalized rich-entry rerun, [time-only robustness audit](../docs/reports/2026-07-23-time-only-robustness-audit.md), [leaderboard robustness audit](../docs/reports/2026-07-23-fractal0-rich-entry-leaderboard-robustness-audit.md), [leaderboard closure audit](../docs/reports/2026-07-23-fractal0-leaderboard-cost-calendar-sequential-multiseed-closure.md), [fixed11 internal closure rerun](../docs/reports/2026-07-23-fractal0-fixed11-internal-closure-rerun.md), [fixed11 locked test](../docs/reports/2026-07-24-fractal0-fixed11-locked-test.md), [fixed11 candidate audit](../docs/reports/2026-07-25-fractal0-fixed11-candidate-audit.md), [fixed11 mutual-correlation pruning](../docs/reports/2026-07-27-fractal0-fixed11-mutual-correlation-pruning.md), [fixed11 retained-subset MT4 parity diagnostic](../docs/reports/2026-07-27-fractal0-fixed11-retained-subset-mt4-parity.md), [fixed11 fill chronology audit](../docs/reports/2026-07-29-fixed11-python-mt4-fill-chronology.md), [fixed11 current-history OHLC rerun](../docs/reports/2026-07-29-fixed11-current-history-rerun.md), [fixed11 Python H1 chronology fix](../docs/reports/2026-07-29-fixed11-python-h1-chronology-fix.md) и [MT5 execution-loop diagnostic prototype](../docs/reports/2026-07-29-mt5-execution-loop-migration.md). Итог: corrected Python chronology убрала same-H1 `ML_CLOSE`, но diagnostic rerun уничтожил старый edge (`PF max=0.938880`, `kept_candidates=0`); MT5 prototype подготовлен как новый execution-контур, но `Nero.csv` parity и tester metrics ещё не получены. | 66 report updates (06-10 — 07-29) |
| [mt5-execution-loop.md](research/mt5-execution-loop.md) | MT5 Strategy Tester diagnostic contour: feasibility/runbook/design, single-rule run, OnTradeTransaction lifecycle, Nero parity, batch selection, execution hygiene, post-batch diagnostics and explicit timing contract | 9 reports (07-29 — 08-01) |
| [mi-upper-bound.md](research/mi-upper-bound.md) | MI-потолок предсказуемости XAUUSD H1: amplitude предсказуема (p=0.005), direction нет (p=0.229); диагностический R²-потолок 0.006–0.030 кратно ниже legacy R²; rolling MI стабилен 2004–2026 | 1 report (08-11) |
| [pair-spread-kill-test.md](research/pair-spread-kill-test.md) | Pair-spread kill-test (idea-01): предрегистрированный двухступенчатый тест парного стат. арбитража на 7 кандидатах — все убиты на Stage 1 (EG p, half-life, эпизоды/год); decision `close`, тема закрыта | 1 report (08-27) |
| [oco-straddle.md](research/oco-straddle.md) | OCO-стрэддл (idea-02): четырёхступенчатый поиск прибыльной амплитудной OCO-системы на окнах замороженного movement-фильтра — Stage A ROOM, Stage B BELOW_BAR (PF_net 1.230 / BS_p05 0.831), Stage C/D DIAGNOSTIC_ONLY; CANDIDATE нет, `locked_test` не открывался | 1 report (09-03) |

## Concepts

Synthesized domain knowledge extracted from multiple reports.

| Page | Description |
|------|-------------|
| [signal-archetypes.md](concepts/signal-archetypes.md) | Bimodal signal structure: 64% failure / 36% flat drift. Key insight of the project. |
| [folded-mov-channels.md](concepts/folded-mov-channels.md) | Свёртка 10 up_X/dn_X → 5 mov_X: убирает 87-90% шумовых нулей, концепт и границы применимости |
| [mi-upper-bound.md](concepts/mi-upper-bound.md) | Диагностический R²-потолок из маргинального MI (bits): gate — permutation p-value, fold-CI — только стабильность, не joint-граница |
