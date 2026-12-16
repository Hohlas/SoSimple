# REPO Integrity Map — SoSimple
> Auto-generated 2026-12-16 17:01 UTC · git `87ae3a5a`
> Refresh: `python wiki/wiki.py generate`  ·  Verify: `python wiki/wiki.py verify`

## Agent Access Protocol

1. Read this file first to get a project map (what exists, where, integrity hash).
2. Run `python wiki/wiki.py verify` to detect files changed since last index.
3. Navigate via paths in the tables; use `wiki/research/` and `wiki/concepts/` for synthesized knowledge.
4. After modifying significant files, run `generate` and commit `REPO_integrity.md`.

**Tracked**: 1466 files  ·  **Commit**: `87ae3a5a`  ·  **Generated**: 2026-12-16 17:01 UTC

## Root Docs

| Path | Description | Modified | Size | Hash |
|------|-------------|----------|------|------|
| [AGENTS.md](../AGENTS.md) |  | 2026-12-16 | 10KB | `8b0976f5` |
| [CHANGELOG.md](../CHANGELOG.md) |  | 2026-12-16 | 181KB | `a9768b78` |
| [CLAUDE.md](../CLAUDE.md) |  | 2026-12-16 | 288B | `9c4cf5c6` |
| [CONTEXT_HANDOFF.md](../CONTEXT_HANDOFF.md) |  | 2026-12-16 | 5KB | `eb6d0981` |
| [MODULE_INDEX.md](../MODULE_INDEX.md) |  | 2026-12-16 | 62KB | `7a86b5b9` |
| [README.md](../README.md) |  | 2026-12-16 | 1KB | `1b96a51c` |

## Documentation

| Path | Description | Modified | Size | Hash |
|------|-------------|----------|------|------|
| [docs/API/api_server.py.md](../docs/API/api_server.py.md) | Документация экспериментального REST API inference-пути | 2026-12-16 | 1KB | `c7573738` |
| [docs/API/telemetry_signal_watcher.py.md](../docs/API/telemetry_signal_watcher.py.md) |  | 2026-12-16 | 20KB | `bb5a5097` |
| [docs/DATA_FLOW.md](../docs/DATA_FLOW.md) | Поток данных + навигация по этапам | 2026-12-16 | 26KB | `e29295c8` |
| [docs/ML/analyze_stage6_2_range_w1_postmortem.py.md](../docs/ML/analyze_stage6_2_range_w1_postmortem.py.md) |  | 2026-12-16 | 1KB | `24414c2c` |
| [docs/ML/audit_fractal0_fixed11_candidate.py.md](../docs/ML/audit_fractal0_fixed11_candidate.py.md) |  | 2026-12-16 | 2KB | `97f60ae2` |
| [docs/ML/audit_leaderboard_closure.py.md](../docs/ML/audit_leaderboard_closure.py.md) |  | 2026-12-16 | 2KB | `f9139c2f` |
| [docs/ML/audit_leaderboard_robustness.py.md](../docs/ML/audit_leaderboard_robustness.py.md) |  | 2026-12-16 | 2KB | `45f5565a` |
| [docs/ML/audit_time_only_robustness.py.md](../docs/ML/audit_time_only_robustness.py.md) |  | 2026-12-16 | 2KB | `aeafc3d7` |
| [docs/ML/baseline_candidate_source.py.md](../docs/ML/baseline_candidate_source.py.md) |  | 2026-12-16 | 906B | `405058a5` |
| [docs/ML/baseline_experiments.py.md](../docs/ML/baseline_experiments.py.md) |  | 2026-12-16 | 2KB | `8dc50028` |
| [docs/ML/benchmark_cross_instrument_robustness.py.md](../docs/ML/benchmark_cross_instrument_robustness.py.md) | Benchmark устойчивости при смене провайдера и переносе на новые инструменты | 2026-12-16 | 3KB | `facaa586` |
| [docs/ML/benchmark_direction_inside_frozen_movement_regime.py.md](../docs/ML/benchmark_direction_inside_frozen_movement_regime.py.md) |  | 2026-12-16 | 3KB | `7e0fdf41` |
| [docs/ML/benchmark_direction_inside_frozen_movement_regime_rich_features.py.md](../docs/ML/benchmark_direction_inside_frozen_movement_regime_rich_features.py.md) |  | 2026-12-16 | 9KB | `95daba6d` |
| [docs/ML/benchmark_entry_based_amplitude_movement.py.md](../docs/ML/benchmark_entry_based_amplitude_movement.py.md) |  | 2026-12-16 | 3KB | `e3cb4d50` |
| [docs/ML/benchmark_entry_based_movement_filter.py.md](../docs/ML/benchmark_entry_based_movement_filter.py.md) |  | 2026-12-16 | 4KB | `7dde5fcc` |
| [docs/ML/benchmark_entry_based_movement_filter_freeze.py.md](../docs/ML/benchmark_entry_based_movement_filter_freeze.py.md) |  | 2026-12-16 | 6KB | `89fd386a` |
| [docs/ML/benchmark_entry_based_next_open_closeout.py.md](../docs/ML/benchmark_entry_based_next_open_closeout.py.md) |  | 2026-12-16 | 4KB | `07a4b4b8` |
| [docs/ML/benchmark_entry_based_powerful_tabular.py.md](../docs/ML/benchmark_entry_based_powerful_tabular.py.md) |  | 2026-12-16 | 2KB | `36dab164` |
| [docs/ML/benchmark_entry_based_sequence_transformer.py.md](../docs/ML/benchmark_entry_based_sequence_transformer.py.md) |  | 2026-12-16 | 3KB | `0977f096` |
| [docs/ML/benchmark_entry_based_updn_fractal_selection_ablation.py.md](../docs/ML/benchmark_entry_based_updn_fractal_selection_ablation.py.md) |  | 2026-12-16 | 4KB | `69b30968` |
| [docs/ML/benchmark_entry_path_all_rows_ranking.py.md](../docs/ML/benchmark_entry_path_all_rows_ranking.py.md) | All-rows ranking benchmark без offline `signal != 0` gate | 2026-12-16 | 1KB | `0bc4a19a` |
| [docs/ML/benchmark_entry_path_causal_surrogate.py.md](../docs/ML/benchmark_entry_path_causal_surrogate.py.md) | Causal surrogate benchmark для offline `label_all().signal` | 2026-12-16 | 1KB | `2fd85fde` |
| [docs/ML/benchmark_entry_path_direct_bar_model.py.md](../docs/ML/benchmark_entry_path_direct_bar_model.py.md) | Direct BUY/SELL/SKIP benchmark для каждого бара | 2026-12-16 | 1KB | `531300e8` |
| [docs/ML/benchmark_entry_path_signal_only_ablation.py.md](../docs/ML/benchmark_entry_path_signal_only_ablation.py.md) | Ablation benchmark вклада offline `signal != 0` | 2026-12-16 | 2KB | `f5a2fa77` |
| [docs/ML/benchmark_execution_policy_v2.py.md](../docs/ML/benchmark_execution_policy_v2.py.md) | Benchmark вариантов выхода для готовых ML-сигналов | 2026-12-16 | 4KB | `03bec021` |
| [docs/ML/benchmark_fractal0_entry_exit_grid.py.md](../docs/ML/benchmark_fractal0_entry_exit_grid.py.md) |  | 2026-12-16 | 8KB | `980c4582` |
| [docs/ML/benchmark_fractal0_entry_quality_filter.py.md](../docs/ML/benchmark_fractal0_entry_quality_filter.py.md) |  | 2026-12-16 | 14KB | `56a42e1e` |
| [docs/ML/benchmark_fractal0_price_entry_mechanics.py.md](../docs/ML/benchmark_fractal0_price_entry_mechanics.py.md) |  | 2026-12-16 | 1KB | `ffe4c83f` |
| [docs/ML/benchmark_signal_export_parity.py.md](../docs/ML/benchmark_signal_export_parity.py.md) | Диагностика соответствия exported `ml_signals.csv` и MT4 tester log | 2026-12-16 | 2KB | `5c430c60` |
| [docs/ML/benchmark_stage4_6_clean_cycle.py.md](../docs/ML/benchmark_stage4_6_clean_cycle.py.md) |  | 2026-12-16 | 1KB | `b7950d61` |
| [docs/ML/benchmark_stage5_transformer_breach.py.md](../docs/ML/benchmark_stage5_transformer_breach.py.md) |  | 2026-12-16 | 15KB | `3ebbe683` |
| [docs/ML/benchmark_stage6_2_price_action.py.md](../docs/ML/benchmark_stage6_2_price_action.py.md) |  | 2026-12-16 | 1KB | `a58e9a24` |
| [docs/ML/benchmark_system_correlation.py.md](../docs/ML/benchmark_system_correlation.py.md) | Pairwise benchmark совместимости торговых систем по сделкам и PnL-рядам | 2026-12-16 | 4KB | `a0880c32` |
| [docs/ML/benchmark_take_skip_lib_pic_selection.py.md](../docs/ML/benchmark_take_skip_lib_pic_selection.py.md) | Внешний отбор `take_skip_v2` по признакам `lib_PIC` | 2026-12-16 | 2KB | `a183b6d5` |
| [docs/ML/benchmark_telemetry_frequency_calibration.py.md](../docs/ML/benchmark_telemetry_frequency_calibration.py.md) | Калибровка частого diagnostic telemetry режима | 2026-12-16 | 2KB | `ca3c7c56` |
| [docs/ML/conformal_prediction.md](../docs/ML/conformal_prediction.md) | Conformal Prediction: реализация, результаты, выводы | 2026-12-16 | 5KB | `dca1ea47` |
| [docs/ML/diagnose_stage4_3.py.md](../docs/ML/diagnose_stage4_3.py.md) |  | 2026-12-16 | 2KB | `32c8cbf2` |
| [docs/ML/diagnose_stage4_4.py.md](../docs/ML/diagnose_stage4_4.py.md) |  | 2026-12-16 | 2KB | `300d2a52` |
| [docs/ML/diagnose_stage4_5_exit_mechanics.py.md](../docs/ML/diagnose_stage4_5_exit_mechanics.py.md) |  | 2026-12-16 | 1KB | `eb573597` |
| [docs/ML/diagnose_stage5_prep.py.md](../docs/ML/diagnose_stage5_prep.py.md) |  | 2026-12-16 | 1KB | `c02a4faa` |
| [docs/ML/export_entry_path_predictions.py.md](../docs/ML/export_entry_path_predictions.py.md) | Inference entry_path-моделей на arbitrary labeled CSV без переобучения | 2026-12-16 | 4KB | `594cc77b` |
| [docs/ML/feature_bank_comparison_diagnostics.py.md](../docs/ML/feature_bank_comparison_diagnostics.py.md) | Сравнение baseline/geometry/path feature-bank вариантов | 2026-12-16 | 2KB | `5bfce017` |
| [docs/ML/feature_importance_diagnostics.py.md](../docs/ML/feature_importance_diagnostics.py.md) | Диагностика важности групп текущих fractal-признаков | 2026-12-16 | 2KB | `fd76dcaf` |
| [docs/ML/fractal0_fixed11_internal_closure_rerun.py.md](../docs/ML/fractal0_fixed11_internal_closure_rerun.py.md) |  | 2026-12-16 | 2KB | `cbe7c6f0` |
| [docs/ML/fractal_breach_transformer.py.md](../docs/ML/fractal_breach_transformer.py.md) |  | 2026-12-16 | 1KB | `46f52377` |
| [docs/ML/lib_pic_feature_profiles.py.md](../docs/ML/lib_pic_feature_profiles.py.md) | Единая сборка профилей признаков `lib_PIC` | 2026-12-16 | 2KB | `3947bb49` |
| [docs/ML/lib_pic_geometry_feature_bank.py.md](../docs/ML/lib_pic_geometry_feature_bank.py.md) | Производные признаки геометрии уровней `lib_PIC` | 2026-12-16 | 3KB | `1da45c79` |
| [docs/ML/lib_pic_path_reaction_feature_bank.py.md](../docs/ML/lib_pic_path_reaction_feature_bank.py.md) | Производные признаки исторической реакции цены `Up/Dn` после уровней | 2026-12-16 | 2KB | `9d18b5e1` |
| [docs/ML/live_safe_audit.py.md](../docs/ML/live_safe_audit.py.md) | Core-типы live-safe audit и свод feature verdict → system verdict | 2026-12-16 | 556B | `8341abc1` |
| [docs/ML/live_safe_audit_registry.py.md](../docs/ML/live_safe_audit_registry.py.md) | Реестр прибыльных ML-систем для повторного live-safe audit | 2026-12-16 | 469B | `8d81d796` |
| [docs/ML/model_sweep_candidate_source.py.md](../docs/ML/model_sweep_candidate_source.py.md) |  | 2026-12-16 | 970B | `8867924b` |
| [docs/ML/mt5_execution_loop.md](../docs/ML/mt5_execution_loop.md) |  | 2026-12-16 | 4KB | `9793ae9f` |
| [docs/ML/neural_networks.md](../docs/ML/neural_networks.md) | ML pipeline: архитектуры, обучение, метрики | 2026-12-16 | 26KB | `6eca467d` |
| [docs/ML/online_tester_reconciliation.py.md](../docs/ML/online_tester_reconciliation.py.md) |  | 2026-12-16 | 3KB | `28aa6c93` |
| [docs/ML/prepare_entry_path_mt4_parity.py.md](../docs/ML/prepare_entry_path_mt4_parity.py.md) | Подготовка frozen `entry_path_v1_live_safe + A @ 7.5%` export для MT4 parity | 2026-12-16 | 1KB | `5e881e55` |
| [docs/ML/prune_fractal0_fixed11_mutual_correlation.py.md](../docs/ML/prune_fractal0_fixed11_mutual_correlation.py.md) | Read-only pruning 11 fixed Fractal0 rules by mutual overlap | 2026-12-16 | 1KB | `81ee8c21` |
| [docs/ML/run_entry_path_live_safe_retrain.py.md](../docs/ML/run_entry_path_live_safe_retrain.py.md) |  | 2026-12-16 | 2KB | `72abe04a` |
| [docs/ML/run_entry_path_quantile_live_safe_retrain.py.md](../docs/ML/run_entry_path_quantile_live_safe_retrain.py.md) |  | 2026-12-16 | 2KB | `82076ca6` |
| [docs/ML/run_fractal0_fixed11_rich_entry_locked_test.py.md](../docs/ML/run_fractal0_fixed11_rich_entry_locked_test.py.md) |  | 2026-12-16 | 2KB | `663a2e64` |
| [docs/ML/run_live_safe_ml_audit.py.md](../docs/ML/run_live_safe_ml_audit.py.md) | CLI для audit inventory, feature trace, legacy replay и verdict | 2026-12-16 | 708B | `445a83ae` |
| [docs/ML/run_take_skip_lib_pic_feature_matrix.py.md](../docs/ML/run_take_skip_lib_pic_feature_matrix.py.md) | Training matrix для `take_skip_v2` с признаками `lib_PIC` внутри модели | 2026-12-16 | 4KB | `b53a0da6` |
| [docs/ML/run_take_skip_original_contour_feature_matrix.py.md](../docs/ML/run_take_skip_original_contour_feature_matrix.py.md) | Training matrix для старого single-tensor `take_skip_v2` контура + `lib_PIC` признаки | 2026-12-16 | 6KB | `b4b1cf78` |
| [docs/ML/stage09_stability_refreeze.py.md](../docs/ML/stage09_stability_refreeze.py.md) |  | 2026-12-16 | 1KB | `833582b8` |
| [docs/ML/stage10_frozen_test_oos.py.md](../docs/ML/stage10_frozen_test_oos.py.md) |  | 2026-12-16 | 1KB | `9fc4ae1d` |
| [docs/ML/telemetry_daily_reconciliation.py.md](../docs/ML/telemetry_daily_reconciliation.py.md) | Ежедневная сверка telemetry ML-сигналов и MT4 MLP-логов | 2026-12-16 | 4KB | `b02fd806` |
| [docs/MT/lib_PIC.mqh.md](../docs/MT/lib_PIC.mqh.md) | Описание библиотеки PIC | 2026-12-16 | 8KB | `e40ecf3c` |
| [docs/MT/ml_signal_integration.md](../docs/MT/ml_signal_integration.md) | Архитектура ML ↔ MT4 (файловый обмен) | 2026-12-16 | 30KB | `663c1deb` |
| [docs/MT/trading_strategy.md](../docs/MT/trading_strategy.md) | Полный алгоритм торгового эксперта MAIN() | 2026-12-16 | 51KB | `db3b04db` |
| [docs/PRD.md](../docs/PRD.md) | Product Requirements Document | 2026-12-16 | 4KB | `dba0c943` |
| [docs/README.md](../docs/README.md) | Карта артефактов `docs/` и правила обновления | 2026-12-16 | 4KB | `48d1282c` |
| [docs/audit/README.md](../docs/audit/README.md) | Карта audit-артефактов и правил их обновления | 2026-12-16 | 1KB | `67407e17` |
| [docs/audit/best_ideas.md](../docs/audit/best_ideas.md) |  | 2026-12-16 | 17KB | `aef44328` |
| [docs/audit/brainstorm-raw.json](../docs/audit/brainstorm-raw.json) |  | 2026-12-16 | 39KB | `b2238a21` |
| [docs/audit/next.md](../docs/audit/next.md) | Текущий research-план после Stage 4.3 | 2026-12-16 | 8KB | `45af13ec` |
| [docs/audit/project_structure_modernisation.md](../docs/audit/project_structure_modernisation.md) |  | 2026-12-16 | 5KB | `d94835a0` |
| [docs/audit/retrospective.md](../docs/audit/retrospective.md) |  | 2026-12-16 | 28KB | `53839851` |
| [docs/audit/to_do.md](../docs/audit/to_do.md) |  | 2026-12-16 | 1KB | `b90447c9` |
| [docs/dataset_description.md](../docs/dataset_description.md) | Описание структуры датасета Nero.csv | 2026-12-16 | 14KB | `11dc384e` |
| [docs/methodology/00-research-management.md](../docs/methodology/00-research-management.md) |  | 2026-12-16 | 10KB | `96323966` |
| [docs/methodology/01-raw-data-inventory.md](../docs/methodology/01-raw-data-inventory.md) |  | 2026-12-16 | 6KB | `e4dad714` |
| [docs/methodology/02-data-pipeline.md](../docs/methodology/02-data-pipeline.md) |  | 2026-12-16 | 7KB | `3edd87b0` |
| [docs/methodology/03-feature-contract-leakage.md](../docs/methodology/03-feature-contract-leakage.md) |  | 2026-12-16 | 31KB | `a1757847` |
| [docs/methodology/03b-feature-selection.md](../docs/methodology/03b-feature-selection.md) |  | 2026-12-16 | 6KB | `bcb8487f` |
| [docs/methodology/04-labeling.md](../docs/methodology/04-labeling.md) |  | 2026-12-16 | 10KB | `b6ff44a6` |
| [docs/methodology/05-eda-data-quality.md](../docs/methodology/05-eda-data-quality.md) |  | 2026-12-16 | 7KB | `345e9aa3` |
| [docs/methodology/06-temporal-split.md](../docs/methodology/06-temporal-split.md) |  | 2026-12-16 | 9KB | `23deff38` |
| [docs/methodology/06b-oracle-preflight.md](../docs/methodology/06b-oracle-preflight.md) | Предварительная oracle-проверка теоретического потолка торговой постановки | 2026-12-16 | 9KB | `da8d2f19` |
| [docs/methodology/07-baseline-first.md](../docs/methodology/07-baseline-first.md) |  | 2026-12-16 | 6KB | `4b375800` |
| [docs/methodology/07b-predictability-gate.md](../docs/methodology/07b-predictability-gate.md) |  | 2026-12-16 | 13KB | `86744d96` |
| [docs/methodology/08-model-development.md](../docs/methodology/08-model-development.md) |  | 2026-12-16 | 15KB | `8f893540` |
| [docs/methodology/09-validation-freeze.md](../docs/methodology/09-validation-freeze.md) |  | 2026-12-16 | 11KB | `d394dfe6` |
| [docs/methodology/10-frozen-test-oos.md](../docs/methodology/10-frozen-test-oos.md) |  | 2026-12-16 | 3KB | `17fd2a84` |
| [docs/methodology/11-robustness.md](../docs/methodology/11-robustness.md) |  | 2026-12-16 | 11KB | `bf60036a` |
| [docs/methodology/12-backtest-costs.md](../docs/methodology/12-backtest-costs.md) |  | 2026-12-16 | 12KB | `03a3ec5a` |
| [docs/methodology/13-export-mt4-parity.md](../docs/methodology/13-export-mt4-parity.md) |  | 2026-12-16 | 5KB | `2f0c7aa0` |
| [docs/methodology/13b-mt5-execution-parity.md](../docs/methodology/13b-mt5-execution-parity.md) |  | 2026-12-16 | 10KB | `d852badf` |
| [docs/methodology/14-forward-test-online.md](../docs/methodology/14-forward-test-online.md) |  | 2026-12-16 | 2KB | `25d2c512` |
| [docs/methodology/15-monitoring-retraining.md](../docs/methodology/15-monitoring-retraining.md) |  | 2026-12-16 | 3KB | `c463688b` |
| [docs/methodology/16-reporting-audit.md](../docs/methodology/16-reporting-audit.md) |  | 2026-12-16 | 8KB | `33c362bc` |
| [docs/methodology/A1-checklist-dev.md](../docs/methodology/A1-checklist-dev.md) |  | 2026-12-16 | 3KB | `1adbbef0` |
| [docs/methodology/A2-checklist-audit.md](../docs/methodology/A2-checklist-audit.md) |  | 2026-12-16 | 5KB | `fa741eb4` |
| [docs/methodology/A3-typical-false-conclusions.md](../docs/methodology/A3-typical-false-conclusions.md) |  | 2026-12-16 | 5KB | `0b8f610b` |
| [docs/methodology/A4-verdicts-stop-conditions.md](../docs/methodology/A4-verdicts-stop-conditions.md) |  | 2026-12-16 | 5KB | `5c52891f` |
| [docs/methodology/A5-post-mortem-diagnostics.md](../docs/methodology/A5-post-mortem-diagnostics.md) | Post-mortem диагностика FAIL/reject | 2026-12-16 | 30KB | `1fe0bd1d` |
| [docs/methodology/A6-fractal-feature-profile-catalog.md](../docs/methodology/A6-fractal-feature-profile-catalog.md) | Каталог fractal feature profiles | 2026-12-16 | 15KB | `968752dc` |
| [docs/methodology/A7-feature-distribution-audit.md](../docs/methodology/A7-feature-distribution-audit.md) |  | 2026-12-16 | 17KB | `4e827324` |
| [docs/methodology/A8-feature-target-catalog.md](../docs/methodology/A8-feature-target-catalog.md) |  | 2026-12-16 | 19KB | `c3844712` |
| [docs/methodology/README.md](../docs/methodology/README.md) | Методика разработки и аудита ML-моделей ТС (16 этапов + oracle-preflight + приложения) | 2026-12-16 | 9KB | `acfecfe4` |
| [docs/processing/fractal_preprocessing.py.md](../docs/processing/fractal_preprocessing.py.md) | Документация общей сортировки фракталов | 2026-12-16 | 856B | `876e71c9` |
| [docs/processing/label_main.py.md](../docs/processing/label_main.py.md) | Документация оркестратора | 2026-12-16 | 4KB | `22a08f92` |
| [docs/processing/label_signals.py.md](../docs/processing/label_signals.py.md) | Логика маркировки signal/predict | 2026-12-16 | 2KB | `8f996d16` |
| [docs/processing/normalize.py.md](../docs/processing/normalize.py.md) | Методы нормализации признаков | 2026-12-16 | 5KB | `5e8f661c` |
| [docs/processing/online_causal_preprocessing.py.md](../docs/processing/online_causal_preprocessing.py.md) | Документация online-safe preprocessing | 2026-12-16 | 2KB | `a59d1bf7` |
| [docs/schemas/fractal_v23.schema.json](../docs/schemas/fractal_v23.schema.json) |  | 2026-12-16 | 4KB | `deb79fbb` |
| [docs/schemas/fractal_v24_raw_price.schema.json](../docs/schemas/fractal_v24_raw_price.schema.json) |  | 2026-12-16 | 5KB | `e3539efe` |
| [docs/schemas/mt5_nero_csv_contract.md](../docs/schemas/mt5_nero_csv_contract.md) |  | 2026-12-16 | 2KB | `84b44f2b` |
| [docs/schemas/mt5_open_position_feature_contract.md](../docs/schemas/mt5_open_position_feature_contract.md) |  | 2026-12-16 | 2KB | `dda9fc21` |
| [docs/statistics/EDA.ipynb.md](../docs/statistics/EDA.ipynb.md) | Отчет по разведочному анализу | 2026-12-16 | 17KB | `914b3a5e` |
| [docs/statistics/mi_upper_bound.py.md](../docs/statistics/mi_upper_bound.py.md) | KSG-оценка MI и диагностический потолок R²: API и соглашения | 2026-12-16 | 3KB | `b7be7ff9` |
| [docs/statistics/run_mi_upper_bound.py.md](../docs/statistics/run_mi_upper_bound.py.md) | Runner MI-этапа: запуск, входы/выходы, ограничения | 2026-12-16 | 2KB | `76dd8611` |
| [docs/statistics/signal_tracer.py.md](../docs/statistics/signal_tracer.py.md) | Trade-level reconciliation: диагностика Python PF vs MT4 PF | 2026-12-16 | 7KB | `052eb4f7` |
| [docs/statistics/statistics.py.md](../docs/statistics/statistics.py.md) | Справка по потоковой статистике | 2026-12-16 | 6KB | `9835a477` |
| [docs/superpowers/README.md](../docs/superpowers/README.md) |  | 2026-12-16 | 1KB | `46894f42` |
| [docs/superpowers/audit.md](../docs/superpowers/audit.md) |  | 2026-12-16 | 21KB | `b735440b` |
| [docs/superpowers/plans/2026-03-22-triple-barrier.md](../docs/superpowers/plans/2026-03-22-triple-barrier.md) |  | 2026-12-16 | 28KB | `fe31fa4e` |
| [docs/superpowers/plans/2026-03-25-updn-denormalization.md](../docs/superpowers/plans/2026-03-25-updn-denormalization.md) |  | 2026-12-16 | 19KB | `f534d645` |
| [docs/superpowers/plans/2026-03-27-pf-improvement-phase-a.md](../docs/superpowers/plans/2026-03-27-pf-improvement-phase-a.md) |  | 2026-12-16 | 22KB | `ba50388e` |
| [docs/superpowers/plans/2026-03-27-pf-improvement-phase-b.md](../docs/superpowers/plans/2026-03-27-pf-improvement-phase-b.md) |  | 2026-12-16 | 9KB | `7ed11b5f` |
| [docs/superpowers/plans/2026-04-01-signal-research-variant-2.md](../docs/superpowers/plans/2026-04-01-signal-research-variant-2.md) |  | 2026-12-16 | 29KB | `d6c07c5d` |
| [docs/superpowers/plans/2026-04-02-layered-context-stage-reporting.md](../docs/superpowers/plans/2026-04-02-layered-context-stage-reporting.md) |  | 2026-12-16 | 20KB | `930e015c` |
| [docs/superpowers/plans/2026-04-02-signal-research-variant-3-prep.md](../docs/superpowers/plans/2026-04-02-signal-research-variant-3-prep.md) |  | 2026-12-16 | 19KB | `918c6af0` |
| [docs/superpowers/plans/2026-04-02-signal-research-variant-3.md](../docs/superpowers/plans/2026-04-02-signal-research-variant-3.md) |  | 2026-12-16 | 3KB | `3b40fae8` |
| [docs/superpowers/plans/2026-04-03-signal-path-atlas.md](../docs/superpowers/plans/2026-04-03-signal-path-atlas.md) |  | 2026-12-16 | 39KB | `f70bfc2f` |
| [docs/superpowers/plans/2026-04-03-signal-quality-filter.md](../docs/superpowers/plans/2026-04-03-signal-quality-filter.md) |  | 2026-12-16 | 39KB | `6518f11b` |
| [docs/superpowers/plans/2026-04-07-ml-exit-and-position-management.md](../docs/superpowers/plans/2026-04-07-ml-exit-and-position-management.md) |  | 2026-12-16 | 7KB | `636d1a67` |
| [docs/superpowers/plans/2026-04-07-outcome-aligned-retraining.md](../docs/superpowers/plans/2026-04-07-outcome-aligned-retraining.md) |  | 2026-12-16 | 7KB | `af4ec829` |
| [docs/superpowers/plans/2026-04-07-triple-barrier-hardening.md](../docs/superpowers/plans/2026-04-07-triple-barrier-hardening.md) |  | 2026-12-16 | 11KB | `44d803a8` |
| [docs/superpowers/plans/2026-04-07-validation-first-research.md](../docs/superpowers/plans/2026-04-07-validation-first-research.md) |  | 2026-12-16 | 10KB | `c0b29ff8` |
| [docs/superpowers/plans/2026-04-08-entry-path-v1.md](../docs/superpowers/plans/2026-04-08-entry-path-v1.md) |  | 2026-12-16 | 28KB | `86fb358e` |
| [docs/superpowers/plans/2026-04-08-triple-barrier-runtime-verdict.md](../docs/superpowers/plans/2026-04-08-triple-barrier-runtime-verdict.md) |  | 2026-12-16 | 15KB | `e9cb346d` |
| [docs/superpowers/plans/2026-04-09-entry-path-conformal-filter.md](../docs/superpowers/plans/2026-04-09-entry-path-conformal-filter.md) |  | 2026-12-16 | 22KB | `0a35f491` |
| [docs/superpowers/plans/2026-04-09-entry-path-trade-filter.md](../docs/superpowers/plans/2026-04-09-entry-path-trade-filter.md) |  | 2026-12-16 | 29KB | `1ab66152` |
| [docs/superpowers/plans/2026-04-09-mt4-execution-trade-selection.md](../docs/superpowers/plans/2026-04-09-mt4-execution-trade-selection.md) |  | 2026-12-16 | 26KB | `9b5a8151` |
| [docs/superpowers/plans/2026-04-10-entry-path-adaptive-conformal.md](../docs/superpowers/plans/2026-04-10-entry-path-adaptive-conformal.md) |  | 2026-12-16 | 31KB | `155a7325` |
| [docs/superpowers/plans/2026-04-10-entry-path-cqr.md](../docs/superpowers/plans/2026-04-10-entry-path-cqr.md) |  | 2026-12-16 | 24KB | `6ac68547` |
| [docs/superpowers/plans/2026-04-10-llm-wiki-improvements.md](../docs/superpowers/plans/2026-04-10-llm-wiki-improvements.md) |  | 2026-12-16 | 15KB | `4c3673b1` |
| [docs/superpowers/plans/2026-04-11-entry-path-v1-quantile-production-path.md](../docs/superpowers/plans/2026-04-11-entry-path-v1-quantile-production-path.md) |  | 2026-12-16 | 14KB | `5b49271e` |
| [docs/superpowers/plans/2026-04-13-early-timeout-bar12.md](../docs/superpowers/plans/2026-04-13-early-timeout-bar12.md) |  | 2026-12-16 | 36KB | `b1ba5d5a` |
| [docs/superpowers/plans/2026-04-13-fav-3-vs-12-standalone.md](../docs/superpowers/plans/2026-04-13-fav-3-vs-12-standalone.md) |  | 2026-12-16 | 19KB | `36106c40` |
| [docs/superpowers/plans/2026-04-13-label-convention-audit.md](../docs/superpowers/plans/2026-04-13-label-convention-audit.md) |  | 2026-12-16 | 31KB | `ea55d54a` |
| [docs/superpowers/plans/2026-04-13-ny-session-filter.md](../docs/superpowers/plans/2026-04-13-ny-session-filter.md) |  | 2026-12-16 | 2KB | `325f4e90` |
| [docs/superpowers/plans/2026-04-13-pf-uplift-beyond-ml.md](../docs/superpowers/plans/2026-04-13-pf-uplift-beyond-ml.md) |  | 2026-12-16 | 29KB | `74578dba` |
| [docs/superpowers/plans/2026-04-13-pred-adv-cap.md](../docs/superpowers/plans/2026-04-13-pred-adv-cap.md) |  | 2026-12-16 | 2KB | `51f3e15c` |
| [docs/superpowers/plans/2026-04-13-quantile-execution-improvement.md](../docs/superpowers/plans/2026-04-13-quantile-execution-improvement.md) |  | 2026-12-16 | 14KB | `4d3c4407` |
| [docs/superpowers/plans/2026-04-13-quantile-fav-composition.md](../docs/superpowers/plans/2026-04-13-quantile-fav-composition.md) |  | 2026-12-16 | 25KB | `20186b5d` |
| [docs/superpowers/plans/2026-04-13-quantile-forward-validation.md](../docs/superpowers/plans/2026-04-13-quantile-forward-validation.md) |  | 2026-12-16 | 12KB | `fd68b60b` |
| [docs/superpowers/plans/2026-04-15-direct-trade-decision-model.md](../docs/superpowers/plans/2026-04-15-direct-trade-decision-model.md) |  | 2026-12-16 | 11KB | `f64ed8f1` |
| [docs/superpowers/plans/2026-04-15-higher-frequency-entry-path.md](../docs/superpowers/plans/2026-04-15-higher-frequency-entry-path.md) |  | 2026-12-16 | 18KB | `c75cca8d` |
| [docs/superpowers/plans/2026-04-15-relaxed-baseline-composition.md](../docs/superpowers/plans/2026-04-15-relaxed-baseline-composition.md) |  | 2026-12-16 | 21KB | `d3624d48` |
| [docs/superpowers/plans/2026-04-15-track-a-max-out.md](../docs/superpowers/plans/2026-04-15-track-a-max-out.md) |  | 2026-12-16 | 26KB | `112490d8` |
| [docs/superpowers/plans/2026-04-16-trailing-stop-target-quantile.md](../docs/superpowers/plans/2026-04-16-trailing-stop-target-quantile.md) |  | 2026-12-16 | 31KB | `528b30b0` |
| [docs/superpowers/plans/2026-04-16-trailing-stop-target-retraining.md](../docs/superpowers/plans/2026-04-16-trailing-stop-target-retraining.md) |  | 2026-12-16 | 21KB | `29cc48ea` |
| [docs/superpowers/plans/2026-04-17-multi-horizon-take-skip-feature-track.md](../docs/superpowers/plans/2026-04-17-multi-horizon-take-skip-feature-track.md) |  | 2026-12-16 | 15KB | `fe734e9c` |
| [docs/superpowers/plans/2026-04-17-take-skip-trailing-stop.md](../docs/superpowers/plans/2026-04-17-take-skip-trailing-stop.md) |  | 2026-12-16 | 32KB | `d4ab658b` |
| [docs/superpowers/plans/2026-04-18-mt4-trailing-stop-execution.md](../docs/superpowers/plans/2026-04-18-mt4-trailing-stop-execution.md) |  | 2026-12-16 | 2KB | `0617b8a6` |
| [docs/superpowers/plans/2026-04-18-take-skip-frequency-followup.md](../docs/superpowers/plans/2026-04-18-take-skip-frequency-followup.md) |  | 2026-12-16 | 9KB | `6880dd7e` |
| [docs/superpowers/plans/2026-04-19-current-feature-importance-diagnostics.md](../docs/superpowers/plans/2026-04-19-current-feature-importance-diagnostics.md) |  | 2026-12-16 | 2KB | `d3f1a358` |
| [docs/superpowers/plans/2026-04-19-feature-bank-comparison-diagnostics.md](../docs/superpowers/plans/2026-04-19-feature-bank-comparison-diagnostics.md) |  | 2026-12-16 | 2KB | `23a84682` |
| [docs/superpowers/plans/2026-04-19-lib-pic-feature-source-audit.md](../docs/superpowers/plans/2026-04-19-lib-pic-feature-source-audit.md) |  | 2026-12-16 | 6KB | `35ba356d` |
| [docs/superpowers/plans/2026-04-19-lib-pic-geometry-feature-bank.md](../docs/superpowers/plans/2026-04-19-lib-pic-geometry-feature-bank.md) |  | 2026-12-16 | 2KB | `53f8ce75` |
| [docs/superpowers/plans/2026-04-19-lib-pic-path-reaction-feature-bank.md](../docs/superpowers/plans/2026-04-19-lib-pic-path-reaction-feature-bank.md) |  | 2026-12-16 | 2KB | `e0278dfc` |
| [docs/superpowers/plans/2026-04-20-lib-pic-feature-training-track.md](../docs/superpowers/plans/2026-04-20-lib-pic-feature-training-track.md) |  | 2026-12-16 | 5KB | `661fe8cd` |
| [docs/superpowers/plans/2026-04-20-take-skip-original-contour-feature-ablation.md](../docs/superpowers/plans/2026-04-20-take-skip-original-contour-feature-ablation.md) |  | 2026-12-16 | 13KB | `dcc10d01` |
| [docs/superpowers/plans/2026-04-23-cross-instrument-robustness-check.md](../docs/superpowers/plans/2026-04-23-cross-instrument-robustness-check.md) |  | 2026-12-16 | 18KB | `a2f706d6` |
| [docs/superpowers/plans/2026-04-24-entry-path-cross-instrument-robustness.md](../docs/superpowers/plans/2026-04-24-entry-path-cross-instrument-robustness.md) |  | 2026-12-16 | 12KB | `9dce2437` |
| [docs/superpowers/plans/2026-04-24-system-correlation-and-portfolio-check.md](../docs/superpowers/plans/2026-04-24-system-correlation-and-portfolio-check.md) |  | 2026-12-16 | 15KB | `5f85893f` |
| [docs/superpowers/plans/2026-04-27-telemetry-frequency-demo-launch.md](../docs/superpowers/plans/2026-04-27-telemetry-frequency-demo-launch.md) |  | 2026-12-16 | 25KB | `115736bf` |
| [docs/superpowers/plans/2026-05-05-live-safe-ml-audit.md](../docs/superpowers/plans/2026-05-05-live-safe-ml-audit.md) |  | 2026-12-16 | 12KB | `b588445d` |
| [docs/superpowers/plans/2026-05-15-entry-path-all-rows-level-signal.md](../docs/superpowers/plans/2026-05-15-entry-path-all-rows-level-signal.md) | План реализации live-safe `signal_candidate` по всей строке фракталов | 2026-12-16 | 38KB | `e504adff` |
| [docs/superpowers/plans/2026-05-15-entry-path-fractal-level-direct-direction.md](../docs/superpowers/plans/2026-05-15-entry-path-fractal-level-direct-direction.md) | План реализации direct `SELL/SKIP/BUY` модели по всей строке фракталов | 2026-12-16 | 20KB | `8c855590` |
| [docs/superpowers/plans/2026-05-15-improving-direct-direction-results.md](../docs/superpowers/plans/2026-05-15-improving-direct-direction-results.md) |  | 2026-12-16 | 29KB | `fda9e697` |
| [docs/superpowers/plans/2026-05-21-transformer-encoder-direction.md](../docs/superpowers/plans/2026-05-21-transformer-encoder-direction.md) |  | 2026-12-16 | 12KB | `82edd7a2` |
| [docs/superpowers/plans/2026-05-27-limit-order-entry-implementation.md](../docs/superpowers/plans/2026-05-27-limit-order-entry-implementation.md) |  | 2026-12-16 | 54KB | `5177783b` |
| [docs/superpowers/plans/2026-05-30-limit-order-hypothesis-testing.md](../docs/superpowers/plans/2026-05-30-limit-order-hypothesis-testing.md) |  | 2026-12-16 | 10KB | `0759cd9a` |
| [docs/superpowers/plans/2026-06-01-feature-foundation-rebuild.md](../docs/superpowers/plans/2026-06-01-feature-foundation-rebuild.md) |  | 2026-12-16 | 23KB | `182d5eea` |
| [docs/superpowers/plans/2026-06-10-fractal-stop-breach-plan.md](../docs/superpowers/plans/2026-06-10-fractal-stop-breach-plan.md) | План Stage 1 Fractal Stop Breach: разметка пробоя уровня, baseline и frozen test | 2026-12-16 | 40KB | `2e962d0d` |
| [docs/superpowers/plans/2026-06-10-fractal-stop-fav-plan.md](../docs/superpowers/plans/2026-06-10-fractal-stop-fav-plan.md) | План Stage 2 Fractal Stop + Fav Target: торговый слой поверх breach-сигнала | 2026-12-16 | 38KB | `c6c34f52` |
| [docs/superpowers/plans/2026-06-14-stage4_3-diagnostics.md](../docs/superpowers/plans/2026-06-14-stage4_3-diagnostics.md) |  | 2026-12-16 | 28KB | `80ec1ba1` |
| [docs/superpowers/plans/2026-06-15-stage4_4-micro-check.md](../docs/superpowers/plans/2026-06-15-stage4_4-micro-check.md) |  | 2026-12-16 | 27KB | `d3b5dc25` |
| [docs/superpowers/plans/2026-06-15-stage4_5-trailing-partial-exit.md](../docs/superpowers/plans/2026-06-15-stage4_5-trailing-partial-exit.md) |  | 2026-12-16 | 7KB | `273125e8` |
| [docs/superpowers/plans/2026-06-15-stage4_6-clean-candidate-cycle.md](../docs/superpowers/plans/2026-06-15-stage4_6-clean-candidate-cycle.md) |  | 2026-12-16 | 6KB | `12342f1d` |
| [docs/superpowers/plans/2026-06-15-stage4_remaining-hypotheses-master.md](../docs/superpowers/plans/2026-06-15-stage4_remaining-hypotheses-master.md) |  | 2026-12-16 | 9KB | `cc159e05` |
| [docs/superpowers/plans/2026-06-15-stage5_prep-diagnostics.md](../docs/superpowers/plans/2026-06-15-stage5_prep-diagnostics.md) |  | 2026-12-16 | 7KB | `136f54dc` |
| [docs/superpowers/plans/2026-06-16-stage5_0-transformer-breach-holdout.md](../docs/superpowers/plans/2026-06-16-stage5_0-transformer-breach-holdout.md) | План Stage 5.0 Transformer Breach | 2026-12-16 | 30KB | `bae3c711` |
| [docs/superpowers/plans/2026-06-18-stage5_0a-corridor-full-preflight.md](../docs/superpowers/plans/2026-06-18-stage5_0a-corridor-full-preflight.md) | План Stage 5.0a Corridor Full Preflight | 2026-12-16 | 14KB | `ef48d3ce` |
| [docs/superpowers/plans/2026-06-18-stage5_0a-feature-preflight.md](../docs/superpowers/plans/2026-06-18-stage5_0a-feature-preflight.md) | План Stage 5.0a Feature Preflight: A7-аудит профилей признаков до повторного обучения Transformer | 2026-12-16 | 16KB | `b6cad904` |
| [docs/superpowers/plans/2026-06-21-stage5_0a-transform-comparison.md](../docs/superpowers/plans/2026-06-21-stage5_0a-transform-comparison.md) |  | 2026-12-16 | 3KB | `93189c70` |
| [docs/superpowers/plans/2026-06-21-stage5_0b-asinh-rerun.md](../docs/superpowers/plans/2026-06-21-stage5_0b-asinh-rerun.md) |  | 2026-12-16 | 31KB | `6962ea4f` |
| [docs/superpowers/plans/2026-06-22-stage5_0c-cross-target-rerun.md](../docs/superpowers/plans/2026-06-22-stage5_0c-cross-target-rerun.md) |  | 2026-12-16 | 55KB | `17c2f7c1` |
| [docs/superpowers/plans/2026-06-23-stage5_0d-diagnostic-screening.md](../docs/superpowers/plans/2026-06-23-stage5_0d-diagnostic-screening.md) |  | 2026-12-16 | 46KB | `581c76bc` |
| [docs/superpowers/plans/2026-06-23-stage5_0e-small-transformer-overfit-check.md](../docs/superpowers/plans/2026-06-23-stage5_0e-small-transformer-overfit-check.md) |  | 2026-12-16 | 18KB | `4168bc01` |
| [docs/superpowers/plans/2026-06-23-stage5_0f-signal-stationarity.md](../docs/superpowers/plans/2026-06-23-stage5_0f-signal-stationarity.md) |  | 2026-12-16 | 57KB | `215639fb` |
| [docs/superpowers/plans/2026-06-24-stage5_1-structural-field-ablation.md](../docs/superpowers/plans/2026-06-24-stage5_1-structural-field-ablation.md) |  | 2026-12-16 | 61KB | `206eeaa5` |
| [docs/superpowers/plans/2026-06-24-stage5_1b-updn-field-ablation.md](../docs/superpowers/plans/2026-06-24-stage5_1b-updn-field-ablation.md) |  | 2026-12-16 | 72KB | `c0fac99a` |
| [docs/superpowers/plans/2026-06-25-stage5_2-time-to-breach-regression.md](../docs/superpowers/plans/2026-06-25-stage5_2-time-to-breach-regression.md) |  | 2026-12-16 | 57KB | `db7d429b` |
| [docs/superpowers/plans/2026-06-26-stage5_3-time-to-breach-target-reformulation.md](../docs/superpowers/plans/2026-06-26-stage5_3-time-to-breach-target-reformulation.md) |  | 2026-12-16 | 53KB | `ff2c4787` |
| [docs/superpowers/plans/2026-06-29-stage5_4-fast-price-atr-ablation.md](../docs/superpowers/plans/2026-06-29-stage5_4-fast-price-atr-ablation.md) |  | 2026-12-16 | 71KB | `e8302278` |
| [docs/superpowers/plans/2026-06-29-stage6_0-outcome-based-triple-barrier-foundation.md](../docs/superpowers/plans/2026-06-29-stage6_0-outcome-based-triple-barrier-foundation.md) |  | 2026-12-16 | 59KB | `0938de7a` |
| [docs/superpowers/plans/2026-06-29-stage6_1-baseline-plus-geometry-delta.md](../docs/superpowers/plans/2026-06-29-stage6_1-baseline-plus-geometry-delta.md) |  | 2026-12-16 | 18KB | `44ae1cf9` |
| [docs/superpowers/plans/2026-06-29-stage6_1-h12-relative-fractal-geometry.md](../docs/superpowers/plans/2026-06-29-stage6_1-h12-relative-fractal-geometry.md) |  | 2026-12-16 | 51KB | `9a0874f6` |
| [docs/superpowers/plans/2026-06-30-regression-updn-target-foundation.md](../docs/superpowers/plans/2026-06-30-regression-updn-target-foundation.md) |  | 2026-12-16 | 30KB | `e53b90e4` |
| [docs/superpowers/plans/2026-06-30-stage6_2-h12-price-action-feature-family.md](../docs/superpowers/plans/2026-06-30-stage6_2-h12-price-action-feature-family.md) |  | 2026-12-16 | 60KB | `83351232` |
| [docs/superpowers/plans/2026-06-30-stage6_2-range-w1-postmortem.md](../docs/superpowers/plans/2026-06-30-stage6_2-range-w1-postmortem.md) |  | 2026-12-16 | 36KB | `a4adca03` |
| [docs/superpowers/plans/2026-06-30-stage6_3-h6-feature-parity-check.md](../docs/superpowers/plans/2026-06-30-stage6_3-h6-feature-parity-check.md) |  | 2026-12-16 | 9KB | `77ba0972` |
| [docs/superpowers/plans/2026-07-02-entry-based-updn-price-feature-matrix.md](../docs/superpowers/plans/2026-07-02-entry-based-updn-price-feature-matrix.md) |  | 2026-12-16 | 22KB | `467bd49b` |
| [docs/superpowers/plans/2026-07-02-next-open-entry-updn-foundation.md](../docs/superpowers/plans/2026-07-02-next-open-entry-updn-foundation.md) |  | 2026-12-16 | 22KB | `44b4a44c` |
| [docs/superpowers/plans/2026-07-02-regression-updn-already-moved-audit.md](../docs/superpowers/plans/2026-07-02-regression-updn-already-moved-audit.md) |  | 2026-12-16 | 57KB | `085a51d6` |
| [docs/superpowers/plans/2026-07-03-fractal-selection-ablation-entry-based-target.md](../docs/superpowers/plans/2026-07-03-fractal-selection-ablation-entry-based-target.md) |  | 2026-12-16 | 34KB | `b3050713` |
| [docs/superpowers/plans/2026-07-04-entry-based-next-open-closeout.md](../docs/superpowers/plans/2026-07-04-entry-based-next-open-closeout.md) |  | 2026-12-16 | 49KB | `4e328f17` |
| [docs/superpowers/plans/2026-07-05-entry-based-powerful-tabular-models.md](../docs/superpowers/plans/2026-07-05-entry-based-powerful-tabular-models.md) |  | 2026-12-16 | 63KB | `2df74471` |
| [docs/superpowers/plans/2026-07-06-entry-based-fractal-sequence-transformer.md](../docs/superpowers/plans/2026-07-06-entry-based-fractal-sequence-transformer.md) |  | 2026-12-16 | 44KB | `a90560aa` |
| [docs/superpowers/plans/2026-07-07-entry-based-amplitude-movement-regime-audit.md](../docs/superpowers/plans/2026-07-07-entry-based-amplitude-movement-regime-audit.md) |  | 2026-12-16 | 72KB | `6cc1d967` |
| [docs/superpowers/plans/2026-07-07-entry-based-movement-filter-design.md](../docs/superpowers/plans/2026-07-07-entry-based-movement-filter-design.md) |  | 2026-12-16 | 20KB | `15fae646` |
| [docs/superpowers/plans/2026-07-08-direction-inside-frozen-mask-rich-features.md](../docs/superpowers/plans/2026-07-08-direction-inside-frozen-mask-rich-features.md) |  | 2026-12-16 | 19KB | `cd9c7d72` |
| [docs/superpowers/plans/2026-07-08-direction-inside-frozen-movement-regime.md](../docs/superpowers/plans/2026-07-08-direction-inside-frozen-movement-regime.md) |  | 2026-12-16 | 55KB | `76b5b4e7` |
| [docs/superpowers/plans/2026-07-08-entry-based-movement-filter-replication-freeze.md](../docs/superpowers/plans/2026-07-08-entry-based-movement-filter-replication-freeze.md) |  | 2026-12-16 | 30KB | `e3869a19` |
| [docs/superpowers/plans/2026-07-10-direction-inside-frozen-mask-narrow-replication.md](../docs/superpowers/plans/2026-07-10-direction-inside-frozen-mask-narrow-replication.md) |  | 2026-12-16 | 41KB | `5647980d` |
| [docs/superpowers/plans/2026-07-10-fractal0-price-entry-mechanics.md](../docs/superpowers/plans/2026-07-10-fractal0-price-entry-mechanics.md) |  | 2026-12-16 | 55KB | `a3ae710a` |
| [docs/superpowers/plans/2026-07-10-research-first-methodology-sync.md](../docs/superpowers/plans/2026-07-10-research-first-methodology-sync.md) |  | 2026-12-16 | 17KB | `9c8ea4c0` |
| [docs/superpowers/plans/2026-07-20-fractal0-entry-exit-grid.md](../docs/superpowers/plans/2026-07-20-fractal0-entry-exit-grid.md) |  | 2026-12-16 | 60KB | `61bf4737` |
| [docs/superpowers/plans/2026-07-21-fractal0-entry-quality-filter.md](../docs/superpowers/plans/2026-07-21-fractal0-entry-quality-filter.md) |  | 2026-12-16 | 25KB | `aef9533b` |
| [docs/superpowers/plans/2026-07-21-fractal0-rich-entry-quality.md](../docs/superpowers/plans/2026-07-21-fractal0-rich-entry-quality.md) |  | 2026-12-16 | 59KB | `4f1c49f6` |
| [docs/superpowers/plans/2026-07-21-fractal0-stop-grid-m5.md](../docs/superpowers/plans/2026-07-21-fractal0-stop-grid-m5.md) |  | 2026-12-16 | 25KB | `58b0a6e6` |
| [docs/superpowers/plans/2026-07-22-fractal0-rich-entry-quality-normalized-rerun.md](../docs/superpowers/plans/2026-07-22-fractal0-rich-entry-quality-normalized-rerun.md) |  | 2026-12-16 | 81KB | `e2847072` |
| [docs/superpowers/plans/2026-07-22-fractal0-rich-entry-shortlist-replication-probe.md](../docs/superpowers/plans/2026-07-22-fractal0-rich-entry-shortlist-replication-probe.md) |  | 2026-12-16 | 14KB | `07746cec` |
| [docs/superpowers/plans/2026-07-23-fractal0-fixed11-internal-closure-rerun.md](../docs/superpowers/plans/2026-07-23-fractal0-fixed11-internal-closure-rerun.md) |  | 2026-12-16 | 61KB | `c5276367` |
| [docs/superpowers/plans/2026-07-23-fractal0-fixed11-locked-test-protocol.md](../docs/superpowers/plans/2026-07-23-fractal0-fixed11-locked-test-protocol.md) |  | 2026-12-16 | 32KB | `721c5f02` |
| [docs/superpowers/plans/2026-07-23-fractal0-leaderboard-cost-calendar-sequential-multiseed-closure.md](../docs/superpowers/plans/2026-07-23-fractal0-leaderboard-cost-calendar-sequential-multiseed-closure.md) |  | 2026-12-16 | 54KB | `fc6a5e9a` |
| [docs/superpowers/plans/2026-07-23-fractal0-rich-entry-leaderboard-robustness-audit.md](../docs/superpowers/plans/2026-07-23-fractal0-rich-entry-leaderboard-robustness-audit.md) |  | 2026-12-16 | 80KB | `32dd4131` |
| [docs/superpowers/plans/2026-07-23-time-only-robustness-audit.md](../docs/superpowers/plans/2026-07-23-time-only-robustness-audit.md) |  | 2026-12-16 | 53KB | `958b565b` |
| [docs/superpowers/plans/2026-07-25-fractal0-fixed11-candidate-audit.md](../docs/superpowers/plans/2026-07-25-fractal0-fixed11-candidate-audit.md) |  | 2026-12-16 | 15KB | `e52b9233` |
| [docs/superpowers/plans/2026-07-27-fixed11-mutual-correlation-pruning.md](../docs/superpowers/plans/2026-07-27-fixed11-mutual-correlation-pruning.md) |  | 2026-12-16 | 14KB | `ac1038f1` |
| [docs/superpowers/plans/2026-07-27-fixed11-retained-subset-mt4-parity.md](../docs/superpowers/plans/2026-07-27-fixed11-retained-subset-mt4-parity.md) |  | 2026-12-16 | 31KB | `8a7257f3` |
| [docs/superpowers/plans/2026-07-29-fixed11-current-history-rerun.md](../docs/superpowers/plans/2026-07-29-fixed11-current-history-rerun.md) |  | 2026-12-16 | 29KB | `490b1a9e` |
| [docs/superpowers/plans/2026-07-29-fixed11-python-h1-chronology-fix.md](../docs/superpowers/plans/2026-07-29-fixed11-python-h1-chronology-fix.md) |  | 2026-12-16 | 63KB | `550fbc1e` |
| [docs/superpowers/plans/2026-07-29-mt5-execution-loop-migration.md](../docs/superpowers/plans/2026-07-29-mt5-execution-loop-migration.md) |  | 2026-12-16 | 64KB | `5425d95a` |
| [docs/superpowers/plans/2026-07-30-mt5-single-rule-diagnostic-run.md](../docs/superpowers/plans/2026-07-30-mt5-single-rule-diagnostic-run.md) |  | 2026-12-16 | 22KB | `b8aded0c` |
| [docs/superpowers/plans/2026-07-31-mt5-batch-selection.md](../docs/superpowers/plans/2026-07-31-mt5-batch-selection.md) |  | 2026-12-16 | 23KB | `347e3be1` |
| [docs/superpowers/plans/2026-07-31-mt5-nero-parity-v2.md](../docs/superpowers/plans/2026-07-31-mt5-nero-parity-v2.md) |  | 2026-12-16 | 3KB | `590be343` |
| [docs/superpowers/plans/2026-07-31-mt5-nero-parity.md](../docs/superpowers/plans/2026-07-31-mt5-nero-parity.md) |  | 2026-12-16 | 23KB | `5da03558` |
| [docs/superpowers/plans/2026-07-31-mt5-ontradetransaction-lifecycle.md](../docs/superpowers/plans/2026-07-31-mt5-ontradetransaction-lifecycle.md) |  | 2026-12-16 | 10KB | `ceb6bd5a` |
| [docs/superpowers/plans/2026-08-01-mt5-diagnostic-timing-contract.md](../docs/superpowers/plans/2026-08-01-mt5-diagnostic-timing-contract.md) |  | 2026-12-16 | 61KB | `07e42c9d` |
| [docs/superpowers/plans/2026-08-01-mt5-execution-hygiene-postbatch.md](../docs/superpowers/plans/2026-08-01-mt5-execution-hygiene-postbatch.md) |  | 2026-12-16 | 49KB | `d57c2826` |
| [docs/superpowers/plans/2026-08-01-mt5-saved-batch-fill-rate-probe.md](../docs/superpowers/plans/2026-08-01-mt5-saved-batch-fill-rate-probe.md) |  | 2026-12-16 | 40KB | `eec8d139` |
| [docs/superpowers/plans/2026-08-02-mt5-multi-position-refactor.md](../docs/superpowers/plans/2026-08-02-mt5-multi-position-refactor.md) |  | 2026-12-16 | 20KB | `c9107b1e` |
| [docs/superpowers/plans/2026-08-03-mt5-multi-position-closeout.md](../docs/superpowers/plans/2026-08-03-mt5-multi-position-closeout.md) |  | 2026-12-16 | 77KB | `57776d58` |
| [docs/superpowers/plans/2026-08-03-mt5-per-magic-multiplexing.md](../docs/superpowers/plans/2026-08-03-mt5-per-magic-multiplexing.md) |  | 2026-12-16 | 45KB | `555783ce` |
| [docs/superpowers/plans/2026-08-10-position-ordinal-pnl-diagnostic.md](../docs/superpowers/plans/2026-08-10-position-ordinal-pnl-diagnostic.md) |  | 2026-12-16 | 26KB | `c2a83172` |
| [docs/superpowers/plans/2026-08-11-mi-upper-bound.md](../docs/superpowers/plans/2026-08-11-mi-upper-bound.md) |  | 2026-12-16 | 59KB | `01b4d21d` |
| [docs/superpowers/plans/2026-08-12-predictability-gate-raw-fractals.md](../docs/superpowers/plans/2026-08-12-predictability-gate-raw-fractals.md) |  | 2026-12-16 | 59KB | `f3b3f5cf` |
| [docs/superpowers/plans/ME13_Diagnostics_Plan.md](../docs/superpowers/plans/ME13_Diagnostics_Plan.md) |  | 2026-12-16 | 5KB | `10a0c4ea` |
| [docs/superpowers/roadmap.md](../docs/superpowers/roadmap.md) |  | 2026-12-16 | 9KB | `0428d4f6` |
| [docs/superpowers/specs/2026-03-22-triple-barrier-design.md](../docs/superpowers/specs/2026-03-22-triple-barrier-design.md) |  | 2026-12-16 | 12KB | `82b0860f` |
| [docs/superpowers/specs/2026-03-27-pf-improvement-design.md](../docs/superpowers/specs/2026-03-27-pf-improvement-design.md) |  | 2026-12-16 | 18KB | `85d548d9` |
| [docs/superpowers/specs/2026-04-01-signal-research-variant-2-design.md](../docs/superpowers/specs/2026-04-01-signal-research-variant-2-design.md) |  | 2026-12-16 | 13KB | `477a2843` |
| [docs/superpowers/specs/2026-04-01-signal-research-variant-2-findings.md](../docs/superpowers/specs/2026-04-01-signal-research-variant-2-findings.md) |  | 2026-12-16 | 10KB | `db9fb094` |
| [docs/superpowers/specs/2026-04-02-layered-context-stage-reporting-design.md](../docs/superpowers/specs/2026-04-02-layered-context-stage-reporting-design.md) |  | 2026-12-16 | 21KB | `dcb5dcd3` |
| [docs/superpowers/specs/2026-04-02-signal-research-variant-3-design.md](../docs/superpowers/specs/2026-04-02-signal-research-variant-3-design.md) |  | 2026-12-16 | 3KB | `15368fbf` |
| [docs/superpowers/specs/2026-04-02-signal-research-variant-3-prep-design.md](../docs/superpowers/specs/2026-04-02-signal-research-variant-3-prep-design.md) |  | 2026-12-16 | 10KB | `88d9ca83` |
| [docs/superpowers/specs/2026-04-03-signal-path-atlas-design.md](../docs/superpowers/specs/2026-04-03-signal-path-atlas-design.md) |  | 2026-12-16 | 10KB | `81b0a31f` |
| [docs/superpowers/specs/2026-04-03-signal-quality-filter-claude.md](../docs/superpowers/specs/2026-04-03-signal-quality-filter-claude.md) |  | 2026-12-16 | 8KB | `60e115b4` |
| [docs/superpowers/specs/2026-04-03-signal-quality-filter-design.md](../docs/superpowers/specs/2026-04-03-signal-quality-filter-design.md) |  | 2026-12-16 | 7KB | `119b59e0` |
| [docs/superpowers/specs/2026-04-08-entry-path-v1-design.md](../docs/superpowers/specs/2026-04-08-entry-path-v1-design.md) |  | 2026-12-16 | 17KB | `deafd06e` |
| [docs/superpowers/specs/2026-04-09-entry-path-conformal-filter-design.md](../docs/superpowers/specs/2026-04-09-entry-path-conformal-filter-design.md) |  | 2026-12-16 | 12KB | `e771d628` |
| [docs/superpowers/specs/2026-04-09-entry-path-trade-filter-design.md](../docs/superpowers/specs/2026-04-09-entry-path-trade-filter-design.md) |  | 2026-12-16 | 12KB | `402001b6` |
| [docs/superpowers/specs/2026-04-10-entry-path-cqr-design.md](../docs/superpowers/specs/2026-04-10-entry-path-cqr-design.md) |  | 2026-12-16 | 12KB | `1a877fcd` |
| [docs/superpowers/specs/2026-04-10-entry-path-v1-quantile-design.md](../docs/superpowers/specs/2026-04-10-entry-path-v1-quantile-design.md) |  | 2026-12-16 | 13KB | `2ef88bef` |
| [docs/superpowers/specs/2026-04-13-fav-3-vs-12-standalone-design.md](../docs/superpowers/specs/2026-04-13-fav-3-vs-12-standalone-design.md) |  | 2026-12-16 | 8KB | `8272fe58` |
| [docs/superpowers/specs/2026-04-13-quantile-execution-improvement-design.md](../docs/superpowers/specs/2026-04-13-quantile-execution-improvement-design.md) |  | 2026-12-16 | 7KB | `7fede3fc` |
| [docs/superpowers/specs/2026-04-13-quantile-forward-validation-design.md](../docs/superpowers/specs/2026-04-13-quantile-forward-validation-design.md) |  | 2026-12-16 | 6KB | `f1f6cae8` |
| [docs/superpowers/specs/2026-04-15-quantile-next-research-design.md](../docs/superpowers/specs/2026-04-15-quantile-next-research-design.md) |  | 2026-12-16 | 20KB | `8ac77369` |
| [docs/superpowers/specs/2026-04-15-track-a-max-out-design.md](../docs/superpowers/specs/2026-04-15-track-a-max-out-design.md) |  | 2026-12-16 | 12KB | `2b4ee2f7` |
| [docs/superpowers/specs/2026-04-16-trailing-stop-target-design.md](../docs/superpowers/specs/2026-04-16-trailing-stop-target-design.md) |  | 2026-12-16 | 13KB | `299a938f` |
| [docs/superpowers/specs/2026-04-16-trailing-stop-target-quantile-design.md](../docs/superpowers/specs/2026-04-16-trailing-stop-target-quantile-design.md) |  | 2026-12-16 | 10KB | `48c918e2` |
| [docs/superpowers/specs/2026-04-17-multi-horizon-take-skip-feature-track-design.md](../docs/superpowers/specs/2026-04-17-multi-horizon-take-skip-feature-track-design.md) |  | 2026-12-16 | 7KB | `0f97c51d` |
| [docs/superpowers/specs/2026-04-17-take-skip-trailing-stop-design.md](../docs/superpowers/specs/2026-04-17-take-skip-trailing-stop-design.md) |  | 2026-12-16 | 7KB | `f7f0940d` |
| [docs/superpowers/specs/2026-04-27-telemetry-frequency-demo-launch-design.md](../docs/superpowers/specs/2026-04-27-telemetry-frequency-demo-launch-design.md) |  | 2026-12-16 | 17KB | `b852c2fa` |
| [docs/superpowers/specs/2026-04-28-central-inference-service-design.md](../docs/superpowers/specs/2026-04-28-central-inference-service-design.md) |  | 2026-12-16 | 7KB | `ecc8e915` |
| [docs/superpowers/specs/2026-05-05-live-safe-ml-audit-design.md](../docs/superpowers/specs/2026-05-05-live-safe-ml-audit-design.md) |  | 2026-12-16 | 13KB | `b3d2235f` |
| [docs/superpowers/specs/2026-05-14-entry-path-all-rows-level-signal-design.md](../docs/superpowers/specs/2026-05-14-entry-path-all-rows-level-signal-design.md) | Спецификация поиска live-safe `signal_candidate` по всей строке фракталов | 2026-12-16 | 43KB | `d9f3365c` |
| [docs/superpowers/specs/2026-05-15-entry-path-fractal-level-direct-direction-design.md](../docs/superpowers/specs/2026-05-15-entry-path-fractal-level-direct-direction-design.md) | Спецификация direct `SELL/SKIP/BUY` модели по всей строке фракталов | 2026-12-16 | 12KB | `3bba26aa` |
| [docs/superpowers/specs/2026-05-27-limit-order-entry-design.md](../docs/superpowers/specs/2026-05-27-limit-order-entry-design.md) |  | 2026-12-16 | 18KB | `1c33e671` |
| [docs/superpowers/specs/2026-06-08-fractal-stop-fav-target-design.md](../docs/superpowers/specs/2026-06-08-fractal-stop-fav-target-design.md) | Спецификация Fractal Stop + Fav Target: этап только на пробой уровня и торговый слой | 2026-12-16 | 17KB | `44df96a5` |
| [docs/superpowers/specs/2026-06-23-stage5_0f-signal-stationarity-design.md](../docs/superpowers/specs/2026-06-23-stage5_0f-signal-stationarity-design.md) |  | 2026-12-16 | 22KB | `7e3289aa` |
| [docs/superpowers/specs/2026-06-24-stage5_1-structural-fractal-field-ablation-design.md](../docs/superpowers/specs/2026-06-24-stage5_1-structural-fractal-field-ablation-design.md) |  | 2026-12-16 | 18KB | `7c2d03a8` |
| [docs/superpowers/specs/2026-06-24-stage5_1b-updn-fields-and-shift-baseline-design.md](../docs/superpowers/specs/2026-06-24-stage5_1b-updn-fields-and-shift-baseline-design.md) |  | 2026-12-16 | 32KB | `942aba53` |
| [docs/superpowers/specs/2026-06-25-stage5_2-time-to-breach-regression-design.md](../docs/superpowers/specs/2026-06-25-stage5_2-time-to-breach-regression-design.md) |  | 2026-12-16 | 23KB | `8c41f47b` |
| [docs/superpowers/specs/2026-06-29-stage6_1-baseline-plus-geometry-delta-design.md](../docs/superpowers/specs/2026-06-29-stage6_1-baseline-plus-geometry-delta-design.md) |  | 2026-12-16 | 3KB | `ad0ca2f6` |
| [docs/superpowers/specs/2026-07-08-direction-inside-frozen-mask-rich-features-design.md](../docs/superpowers/specs/2026-07-08-direction-inside-frozen-mask-rich-features-design.md) |  | 2026-12-16 | 11KB | `5731ade6` |
| [docs/superpowers/specs/2026-07-10-research-first-methodology-redesign.md](../docs/superpowers/specs/2026-07-10-research-first-methodology-redesign.md) |  | 2026-12-16 | 16KB | `8fa556cd` |
| [docs/superpowers/specs/2026-07-20-fractal0-entry-exit-grid-design.md](../docs/superpowers/specs/2026-07-20-fractal0-entry-exit-grid-design.md) |  | 2026-12-16 | 31KB | `b684a5b7` |
| [docs/superpowers/specs/2026-07-21-fractal0-rich-entry-quality-design.md](../docs/superpowers/specs/2026-07-21-fractal0-rich-entry-quality-design.md) |  | 2026-12-16 | 26KB | `f4a00cfe` |
| [docs/superpowers/specs/2026-08-01-mt5-diagnostic-timing-contract-design.md](../docs/superpowers/specs/2026-08-01-mt5-diagnostic-timing-contract-design.md) |  | 2026-12-16 | 17KB | `b8e2e0f6` |
| [docs/superpowers/specs/2026-08-11-mi-upper-bound-design.md](../docs/superpowers/specs/2026-08-11-mi-upper-bound-design.md) |  | 2026-12-16 | 21KB | `3c878129` |
| [docs/tests/tests.md](../docs/tests/tests.md) |  | 2026-12-16 | 15KB | `f69190cc` |

## Reports

| Path | Description | Modified | Size | Hash |
|------|-------------|----------|------|------|
| [docs/reports/2026-04-01-signal-research-variant-2.md](../docs/reports/2026-04-01-signal-research-variant-2.md) |  | 2026-12-16 | 5KB | `37b9ec88` |
| [docs/reports/2026-04-02-signal-research-variant-3-prep.md](../docs/reports/2026-04-02-signal-research-variant-3-prep.md) |  | 2026-12-16 | 12KB | `d26a9270` |
| [docs/reports/2026-04-02-signal-research-variant-3.md](../docs/reports/2026-04-02-signal-research-variant-3.md) |  | 2026-12-16 | 15KB | `98244916` |
| [docs/reports/2026-04-03-signal-path-atlas.md](../docs/reports/2026-04-03-signal-path-atlas.md) |  | 2026-12-16 | 8KB | `c68aa3b8` |
| [docs/reports/2026-04-04-archetype-filter-bridge.md](../docs/reports/2026-04-04-archetype-filter-bridge.md) |  | 2026-12-16 | 14KB | `28e2bd45` |
| [docs/reports/2026-04-04-signal-path-atlas-readout.md](../docs/reports/2026-04-04-signal-path-atlas-readout.md) |  | 2026-12-16 | 25KB | `fbfedb40` |
| [docs/reports/2026-04-04-signal-quality-filter.md](../docs/reports/2026-04-04-signal-quality-filter.md) |  | 2026-12-16 | 12KB | `e2e74751` |
| [docs/reports/2026-04-08-entry-path-v1-baseline.md](../docs/reports/2026-04-08-entry-path-v1-baseline.md) |  | 2026-12-16 | 10KB | `ff56ac36` |
| [docs/reports/2026-04-08-ml-exit-validation-first.md](../docs/reports/2026-04-08-ml-exit-validation-first.md) |  | 2026-12-16 | 8KB | `f61986e3` |
| [docs/reports/2026-04-08-outcome-aligned-retraining.md](../docs/reports/2026-04-08-outcome-aligned-retraining.md) |  | 2026-12-16 | 8KB | `1783da26` |
| [docs/reports/2026-04-08-triple-barrier-hardening.md](../docs/reports/2026-04-08-triple-barrier-hardening.md) |  | 2026-12-16 | 8KB | `ec8f88b7` |
| [docs/reports/2026-04-08-triple-barrier-runtime-verdict.md](../docs/reports/2026-04-08-triple-barrier-runtime-verdict.md) |  | 2026-12-16 | 9KB | `33e1602a` |
| [docs/reports/2026-04-09-entry-path-trade-filter.md](../docs/reports/2026-04-09-entry-path-trade-filter.md) |  | 2026-12-16 | 10KB | `bee47557` |
| [docs/reports/2026-04-09-entry-path-v1-loss-weighting.md](../docs/reports/2026-04-09-entry-path-v1-loss-weighting.md) |  | 2026-12-16 | 7KB | `79f4b733` |
| [docs/reports/2026-04-09-mt4-parity-check-winner.md](../docs/reports/2026-04-09-mt4-parity-check-winner.md) |  | 2026-12-16 | 8KB | `3c173936` |
| [docs/reports/2026-04-10-entry-path-v1-quantile.md](../docs/reports/2026-04-10-entry-path-v1-quantile.md) |  | 2026-12-16 | 6KB | `d4fef0e4` |
| [docs/reports/2026-04-12-quantile-status-decision.md](../docs/reports/2026-04-12-quantile-status-decision.md) |  | 2026-12-16 | 10KB | `5375913e` |
| [docs/reports/2026-04-12-tb-verdict.md](../docs/reports/2026-04-12-tb-verdict.md) |  | 2026-12-16 | 7KB | `089642df` |
| [docs/reports/2026-04-13-fav-3-vs-12-standalone.md](../docs/reports/2026-04-13-fav-3-vs-12-standalone.md) |  | 2026-12-16 | 5KB | `8a929a77` |
| [docs/reports/2026-04-13-label-convention-audit.md](../docs/reports/2026-04-13-label-convention-audit.md) |  | 2026-12-16 | 5KB | `6d82f58c` |
| [docs/reports/2026-04-13-pf-uplift-discovery.md](../docs/reports/2026-04-13-pf-uplift-discovery.md) |  | 2026-12-16 | 14KB | `f93b85c0` |
| [docs/reports/2026-04-13-quantile-fav-composition.md](../docs/reports/2026-04-13-quantile-fav-composition.md) |  | 2026-12-16 | 8KB | `0451bd45` |
| [docs/reports/2026-04-13-quantile-forward-validation.md](../docs/reports/2026-04-13-quantile-forward-validation.md) |  | 2026-12-16 | 4KB | `ed4b40fb` |
| [docs/reports/2026-04-15-entry-path-v1-frequency.md](../docs/reports/2026-04-15-entry-path-v1-frequency.md) |  | 2026-12-16 | 6KB | `9f5043d0` |
| [docs/reports/2026-04-15-track-a-max-out.md](../docs/reports/2026-04-15-track-a-max-out.md) |  | 2026-12-16 | 9KB | `6aeba618` |
| [docs/reports/2026-04-16-trailing-stop-target-first-wave.md](../docs/reports/2026-04-16-trailing-stop-target-first-wave.md) |  | 2026-12-16 | 6KB | `d4bbdcda` |
| [docs/reports/2026-04-16-trailing-stop-target-quantile-first-wave.md](../docs/reports/2026-04-16-trailing-stop-target-quantile-first-wave.md) |  | 2026-12-16 | 6KB | `bb856360` |
| [docs/reports/2026-04-17-multi-horizon-take-skip-feature-track-handoff.md](../docs/reports/2026-04-17-multi-horizon-take-skip-feature-track-handoff.md) |  | 2026-12-16 | 7KB | `767ba8a8` |
| [docs/reports/2026-04-17-take-skip-trailing-stop-matrix.md](../docs/reports/2026-04-17-take-skip-trailing-stop-matrix.md) |  | 2026-12-16 | 8KB | `917a3136` |
| [docs/reports/2026-04-18-mt4-trailing-stop-execution.md](../docs/reports/2026-04-18-mt4-trailing-stop-execution.md) |  | 2026-12-16 | 5KB | `db5e5c66` |
| [docs/reports/2026-04-18-take-skip-frequency-followup.md](../docs/reports/2026-04-18-take-skip-frequency-followup.md) |  | 2026-12-16 | 9KB | `3cb454e8` |
| [docs/reports/2026-04-18-take-skip-rule-consumer.md](../docs/reports/2026-04-18-take-skip-rule-consumer.md) |  | 2026-12-16 | 5KB | `bf29f837` |
| [docs/reports/2026-04-19-current-feature-importance-diagnostics.md](../docs/reports/2026-04-19-current-feature-importance-diagnostics.md) |  | 2026-12-16 | 4KB | `e9beb824` |
| [docs/reports/2026-04-19-execution-policy-v2.md](../docs/reports/2026-04-19-execution-policy-v2.md) |  | 2026-12-16 | 8KB | `f124b341` |
| [docs/reports/2026-04-19-feature-bank-clean-comparison.md](../docs/reports/2026-04-19-feature-bank-clean-comparison.md) |  | 2026-12-16 | 3KB | `6c105216` |
| [docs/reports/2026-04-19-feature-bank-comparison-diagnostics.md](../docs/reports/2026-04-19-feature-bank-comparison-diagnostics.md) |  | 2026-12-16 | 3KB | `8505936d` |
| [docs/reports/2026-04-19-lib-pic-feature-source-audit.md](../docs/reports/2026-04-19-lib-pic-feature-source-audit.md) |  | 2026-12-16 | 8KB | `0b903977` |
| [docs/reports/2026-04-19-lib-pic-geometry-feature-bank.md](../docs/reports/2026-04-19-lib-pic-geometry-feature-bank.md) |  | 2026-12-16 | 4KB | `c80ac4eb` |
| [docs/reports/2026-04-19-lib-pic-path-reaction-feature-bank.md](../docs/reports/2026-04-19-lib-pic-path-reaction-feature-bank.md) |  | 2026-12-16 | 2KB | `64b8dea4` |
| [docs/reports/2026-04-20-take-skip-lib-pic-feature-training.md](../docs/reports/2026-04-20-take-skip-lib-pic-feature-training.md) |  | 2026-12-16 | 9KB | `ac47d800` |
| [docs/reports/2026-04-20-take-skip-lib-pic-selection.md](../docs/reports/2026-04-20-take-skip-lib-pic-selection.md) |  | 2026-12-16 | 4KB | `3081e94d` |
| [docs/reports/2026-04-20-take-skip-original-contour-feature-ablation.md](../docs/reports/2026-04-20-take-skip-original-contour-feature-ablation.md) |  | 2026-12-16 | 13KB | `2263803c` |
| [docs/reports/2026-04-22-signal-export-parity.md](../docs/reports/2026-04-22-signal-export-parity.md) |  | 2026-12-16 | 5KB | `57acfb0d` |
| [docs/reports/2026-04-24-cross-instrument-robustness-check.md](../docs/reports/2026-04-24-cross-instrument-robustness-check.md) |  | 2026-12-16 | 8KB | `374bd822` |
| [docs/reports/2026-04-24-entry-path-cross-instrument-robustness.md](../docs/reports/2026-04-24-entry-path-cross-instrument-robustness.md) |  | 2026-12-16 | 10KB | `29106e47` |
| [docs/reports/2026-04-24-system-correlation-and-portfolio-check.md](../docs/reports/2026-04-24-system-correlation-and-portfolio-check.md) |  | 2026-12-16 | 10KB | `77d28ff4` |
| [docs/reports/2026-04-27-telemetry-frequency-demo-launch.md](../docs/reports/2026-04-27-telemetry-frequency-demo-launch.md) |  | 2026-12-16 | 10KB | `7c587ed0` |
| [docs/reports/2026-04-28-mql-runtime-architecture-snapshot.md](../docs/reports/2026-04-28-mql-runtime-architecture-snapshot.md) |  | 2026-12-16 | 11KB | `e1210726` |
| [docs/reports/2026-04-29-online-inference-contract-hardening.md](../docs/reports/2026-04-29-online-inference-contract-hardening.md) |  | 2026-12-16 | 6KB | `26968f89` |
| [docs/reports/2026-05-05-live-safe-ml-audit.md](../docs/reports/2026-05-05-live-safe-ml-audit.md) |  | 2026-12-16 | 23KB | `91e0e4f8` |
| [docs/reports/2026-05-07-cpu-gpu-reproducibility.md](../docs/reports/2026-05-07-cpu-gpu-reproducibility.md) |  | 2026-12-16 | 8KB | `589d954f` |
| [docs/reports/2026-05-07-entry-path-live-safe-reproducibility.md](../docs/reports/2026-05-07-entry-path-live-safe-reproducibility.md) |  | 2026-12-16 | 6KB | `07ff396c` |
| [docs/reports/2026-05-07-entry-path-mt4-parity.md](../docs/reports/2026-05-07-entry-path-mt4-parity.md) |  | 2026-12-16 | 4KB | `b8c63e3c` |
| [docs/reports/2026-05-07-entry-path-quantile-cpu-baseline.md](../docs/reports/2026-05-07-entry-path-quantile-cpu-baseline.md) |  | 2026-12-16 | 3KB | `10ba83c4` |
| [docs/reports/2026-05-12-online-tester-execution-reconciliation.md](../docs/reports/2026-05-12-online-tester-execution-reconciliation.md) |  | 2026-12-16 | 21KB | `cca94a62` |
| [docs/reports/2026-05-14-entry-path-all-rows-ranking.md](../docs/reports/2026-05-14-entry-path-all-rows-ranking.md) |  | 2026-12-16 | 5KB | `3501a0c7` |
| [docs/reports/2026-05-14-entry-path-causal-surrogate.md](../docs/reports/2026-05-14-entry-path-causal-surrogate.md) |  | 2026-12-16 | 3KB | `13aef3da` |
| [docs/reports/2026-05-14-entry-path-direct-bar-model.md](../docs/reports/2026-05-14-entry-path-direct-bar-model.md) |  | 2026-12-16 | 4KB | `2038211f` |
| [docs/reports/2026-05-15-direct-direction-improvement.md](../docs/reports/2026-05-15-direct-direction-improvement.md) |  | 2026-12-16 | 12KB | `edc04acb` |
| [docs/reports/2026-05-18-direct-direction-rebuild.md](../docs/reports/2026-05-18-direct-direction-rebuild.md) |  | 2026-12-16 | 14KB | `c12d5722` |
| [docs/reports/2026-05-21-transformer-direction.md](../docs/reports/2026-05-21-transformer-direction.md) |  | 2026-12-16 | 6KB | `510eda23` |
| [docs/reports/2026-05-25-methodology-cycle-stages-00-04.md](../docs/reports/2026-05-25-methodology-cycle-stages-00-04.md) |  | 2026-12-16 | 19KB | `1c004781` |
| [docs/reports/2026-05-29-limit-order-entry.md](../docs/reports/2026-05-29-limit-order-entry.md) |  | 2026-12-16 | 6KB | `1ce2dda6` |
| [docs/reports/2026-06-01-feature-ablation.md](../docs/reports/2026-06-01-feature-ablation.md) |  | 2026-12-16 | 7KB | `8c0b1bd9` |
| [docs/reports/2026-06-03-direction-only-signal.md](../docs/reports/2026-06-03-direction-only-signal.md) |  | 2026-12-16 | 10KB | `b8c975d2` |
| [docs/reports/2026-06-04-fractal-ablation.md](../docs/reports/2026-06-04-fractal-ablation.md) |  | 2026-12-16 | 10KB | `f3481558` |
| [docs/reports/2026-06-05-rf-gridsearch.md](../docs/reports/2026-06-05-rf-gridsearch.md) |  | 2026-12-16 | 5KB | `46b326bb` |
| [docs/reports/2026-06-10-feature-profiles-stage3.md](../docs/reports/2026-06-10-feature-profiles-stage3.md) |  | 2026-12-16 | 19KB | `2ea9e68c` |
| [docs/reports/2026-06-10-fractal-stop-breach-stage1.md](../docs/reports/2026-06-10-fractal-stop-breach-stage1.md) | Итоговый отчёт Stage 1: breach-разметка, baseline, frozen test и переход к Stage 2 | 2026-12-16 | 8KB | `253de991` |
| [docs/reports/2026-06-10-fractal-stop-fav-stage2.md](../docs/reports/2026-06-10-fractal-stop-fav-stage2.md) | Итоговый отчёт Stage 2: fav-разметка, торговый слой, RF FAIL и oracle-диагностика | 2026-12-16 | 19KB | `59f83b51` |
| [docs/reports/2026-06-11-stage4-trade-xgboost.md](../docs/reports/2026-06-11-stage4-trade-xgboost.md) |  | 2026-12-16 | 33KB | `349720ce` |
| [docs/reports/2026-06-14-stage4-deep-diagnostics.md](../docs/reports/2026-06-14-stage4-deep-diagnostics.md) |  | 2026-12-16 | 6KB | `990ef37a` |
| [docs/reports/2026-06-15-stage4_3-diagnostics.md](../docs/reports/2026-06-15-stage4_3-diagnostics.md) |  | 2026-12-16 | 18KB | `53b87377` |
| [docs/reports/2026-06-15-stage4_4-micro-check.md](../docs/reports/2026-06-15-stage4_4-micro-check.md) |  | 2026-12-16 | 9KB | `da25f30e` |
| [docs/reports/2026-06-15-stage4_5-exit-mechanics.md](../docs/reports/2026-06-15-stage4_5-exit-mechanics.md) |  | 2026-12-16 | 4KB | `c9e1b2f7` |
| [docs/reports/2026-06-15-stage4_6-clean-candidate-cycle.md](../docs/reports/2026-06-15-stage4_6-clean-candidate-cycle.md) |  | 2026-12-16 | 4KB | `1c332d7c` |
| [docs/reports/2026-06-15-stage5-prep-diagnostics.md](../docs/reports/2026-06-15-stage5-prep-diagnostics.md) |  | 2026-12-16 | 7KB | `352a8984` |
| [docs/reports/2026-06-15-walk-forward-diagnostics.md](../docs/reports/2026-06-15-walk-forward-diagnostics.md) |  | 2026-12-16 | 8KB | `e7b8a674` |
| [docs/reports/2026-06-17-stage5-transformer-breach.md](../docs/reports/2026-06-17-stage5-transformer-breach.md) |  | 2026-12-16 | 11KB | `4b270c27` |
| [docs/reports/2026-06-18-stage5_0a-feature-preflight.md](../docs/reports/2026-06-18-stage5_0a-feature-preflight.md) |  | 2026-12-16 | 11KB | `1a72413d` |
| [docs/reports/2026-06-20-stage5_0a-feature-distribution-audit.md](../docs/reports/2026-06-20-stage5_0a-feature-distribution-audit.md) |  | 2026-12-16 | 21KB | `af77a753` |
| [docs/reports/2026-06-21-stage5_0b-asinh-rerun.md](../docs/reports/2026-06-21-stage5_0b-asinh-rerun.md) |  | 2026-12-16 | 16KB | `c443edc0` |
| [docs/reports/2026-06-22-stage5_0c-cross-target-rerun.md](../docs/reports/2026-06-22-stage5_0c-cross-target-rerun.md) |  | 2026-12-16 | 11KB | `0f9bb444` |
| [docs/reports/2026-06-23-stage5_0d-diagnostic-screening.md](../docs/reports/2026-06-23-stage5_0d-diagnostic-screening.md) |  | 2026-12-16 | 14KB | `7290f925` |
| [docs/reports/2026-06-23-stage5_0e-small-transformer-check.md](../docs/reports/2026-06-23-stage5_0e-small-transformer-check.md) |  | 2026-12-16 | 9KB | `e11ffaa6` |
| [docs/reports/2026-06-24-stage5_0f-signal-stationarity.md](../docs/reports/2026-06-24-stage5_0f-signal-stationarity.md) |  | 2026-12-16 | 29KB | `9b99d5bd` |
| [docs/reports/2026-06-24-stage5_1-structural-field-ablation.md](../docs/reports/2026-06-24-stage5_1-structural-field-ablation.md) |  | 2026-12-16 | 23KB | `3b85f473` |
| [docs/reports/2026-06-25-stage5_1b-updn-field-ablation.md](../docs/reports/2026-06-25-stage5_1b-updn-field-ablation.md) |  | 2026-12-16 | 22KB | `e47d9458` |
| [docs/reports/2026-06-25-stage5_2-time-to-breach-regression.md](../docs/reports/2026-06-25-stage5_2-time-to-breach-regression.md) |  | 2026-12-16 | 17KB | `c99aba27` |
| [docs/reports/2026-06-26-stage5_3-time-to-breach-target-reformulation.md](../docs/reports/2026-06-26-stage5_3-time-to-breach-target-reformulation.md) |  | 2026-12-16 | 17KB | `99983a37` |
| [docs/reports/2026-06-29-stage5_4-fast-price-atr-ablation.md](../docs/reports/2026-06-29-stage5_4-fast-price-atr-ablation.md) |  | 2026-12-16 | 8KB | `c11ad432` |
| [docs/reports/2026-06-29-stage6_0-outcome-based-triple-barrier-foundation.md](../docs/reports/2026-06-29-stage6_0-outcome-based-triple-barrier-foundation.md) |  | 2026-12-16 | 9KB | `3f1cff23` |
| [docs/reports/2026-06-29-stage6_1-h12-relative-fractal-geometry.md](../docs/reports/2026-06-29-stage6_1-h12-relative-fractal-geometry.md) |  | 2026-12-16 | 18KB | `80774af5` |
| [docs/reports/2026-06-30-regression-updn-target-foundation.md](../docs/reports/2026-06-30-regression-updn-target-foundation.md) |  | 2026-12-16 | 15KB | `2e629297` |
| [docs/reports/2026-06-30-stage6_2-h12-price-action-feature-family.md](../docs/reports/2026-06-30-stage6_2-h12-price-action-feature-family.md) |  | 2026-12-16 | 13KB | `a7a26748` |
| [docs/reports/2026-06-30-stage6_2-range-w1-postmortem.md](../docs/reports/2026-06-30-stage6_2-range-w1-postmortem.md) |  | 2026-12-16 | 7KB | `674ecf07` |
| [docs/reports/2026-06-30-stage6_3-h6-feature-parity-check.md](../docs/reports/2026-06-30-stage6_3-h6-feature-parity-check.md) |  | 2026-12-16 | 13KB | `04a16eec` |
| [docs/reports/2026-07-01-regression-updn-ratio-audit.md](../docs/reports/2026-07-01-regression-updn-ratio-audit.md) |  | 2026-12-16 | 13KB | `8991f98e` |
| [docs/reports/2026-07-02-entry-based-updn-price-feature-matrix.md](../docs/reports/2026-07-02-entry-based-updn-price-feature-matrix.md) |  | 2026-12-16 | 17KB | `05a83fbe` |
| [docs/reports/2026-07-02-next-open-entry-updn-foundation.md](../docs/reports/2026-07-02-next-open-entry-updn-foundation.md) |  | 2026-12-16 | 14KB | `65b6e21b` |
| [docs/reports/2026-07-02-regression-updn-already-moved-audit.md](../docs/reports/2026-07-02-regression-updn-already-moved-audit.md) |  | 2026-12-16 | 11KB | `204ff3fc` |
| [docs/reports/2026-07-03-fractal-selection-ablation-entry-based-target.md](../docs/reports/2026-07-03-fractal-selection-ablation-entry-based-target.md) |  | 2026-12-16 | 17KB | `7ec6722b` |
| [docs/reports/2026-07-04-entry-based-next-open-closeout.md](../docs/reports/2026-07-04-entry-based-next-open-closeout.md) |  | 2026-12-16 | 14KB | `4550f805` |
| [docs/reports/2026-07-06-entry-based-powerful-tabular-models.md](../docs/reports/2026-07-06-entry-based-powerful-tabular-models.md) |  | 2026-12-16 | 16KB | `77a6feb1` |
| [docs/reports/2026-07-07-entry-based-amplitude-movement-regime.md](../docs/reports/2026-07-07-entry-based-amplitude-movement-regime.md) |  | 2026-12-16 | 12KB | `fa358840` |
| [docs/reports/2026-07-07-entry-based-fractal-sequence-transformer.md](../docs/reports/2026-07-07-entry-based-fractal-sequence-transformer.md) |  | 2026-12-16 | 24KB | `9e5be1ad` |
| [docs/reports/2026-07-07-entry-based-movement-filter-design.md](../docs/reports/2026-07-07-entry-based-movement-filter-design.md) |  | 2026-12-16 | 10KB | `2522ea1a` |
| [docs/reports/2026-07-08-direction-inside-frozen-movement-regime.md](../docs/reports/2026-07-08-direction-inside-frozen-movement-regime.md) |  | 2026-12-16 | 8KB | `6c380c1b` |
| [docs/reports/2026-07-08-entry-based-movement-filter-replication-freeze.md](../docs/reports/2026-07-08-entry-based-movement-filter-replication-freeze.md) | Итоговый отчёт freeze-репликации одного entry-based movement-filter без direction/PnL/PF и без открытия `locked_test` | 2026-12-16 | 13KB | `bf821cdf` |
| [docs/reports/2026-07-09-direction-inside-frozen-movement-regime-rich-features.md](../docs/reports/2026-07-09-direction-inside-frozen-movement-regime-rich-features.md) |  | 2026-12-16 | 9KB | `28c0eb53` |
| [docs/reports/2026-07-10-direction-inside-frozen-mask-narrow-replication.md](../docs/reports/2026-07-10-direction-inside-frozen-mask-narrow-replication.md) |  | 2026-12-16 | 8KB | `85885de8` |
| [docs/reports/2026-07-10-fractal0-price-entry-mechanics.md](../docs/reports/2026-07-10-fractal0-price-entry-mechanics.md) |  | 2026-12-16 | 6KB | `4858a407` |
| [docs/reports/2026-07-21-fractal0-entry-exit-grid.md](../docs/reports/2026-07-21-fractal0-entry-exit-grid.md) |  | 2026-12-16 | 13KB | `63625f45` |
| [docs/reports/2026-07-21-fractal0-entry-quality-filter.md](../docs/reports/2026-07-21-fractal0-entry-quality-filter.md) |  | 2026-12-16 | 11KB | `bca56abf` |
| [docs/reports/2026-07-21-fractal0-rich-entry-quality.md](../docs/reports/2026-07-21-fractal0-rich-entry-quality.md) |  | 2026-12-16 | 18KB | `7994be66` |
| [docs/reports/2026-07-21-fractal0-stop-grid-m5.md](../docs/reports/2026-07-21-fractal0-stop-grid-m5.md) |  | 2026-12-16 | 16KB | `8d4cc249` |
| [docs/reports/2026-07-22-fractal0-rich-entry-quality-normalized-rerun.md](../docs/reports/2026-07-22-fractal0-rich-entry-quality-normalized-rerun.md) |  | 2026-12-16 | 27KB | `3f5a0204` |
| [docs/reports/2026-07-23-fractal0-fixed11-internal-closure-rerun.md](../docs/reports/2026-07-23-fractal0-fixed11-internal-closure-rerun.md) |  | 2026-12-16 | 12KB | `d422b89f` |
| [docs/reports/2026-07-23-fractal0-leaderboard-cost-calendar-sequential-multiseed-closure.md](../docs/reports/2026-07-23-fractal0-leaderboard-cost-calendar-sequential-multiseed-closure.md) |  | 2026-12-16 | 10KB | `bccc7161` |
| [docs/reports/2026-07-23-fractal0-rich-entry-leaderboard-robustness-audit.md](../docs/reports/2026-07-23-fractal0-rich-entry-leaderboard-robustness-audit.md) |  | 2026-12-16 | 10KB | `23ed169c` |
| [docs/reports/2026-07-23-time-only-robustness-audit.md](../docs/reports/2026-07-23-time-only-robustness-audit.md) |  | 2026-12-16 | 9KB | `b90f6a05` |
| [docs/reports/2026-07-24-fractal0-fixed11-locked-test.md](../docs/reports/2026-07-24-fractal0-fixed11-locked-test.md) |  | 2026-12-16 | 17KB | `5eac9b41` |
| [docs/reports/2026-07-25-fractal0-fixed11-candidate-audit.md](../docs/reports/2026-07-25-fractal0-fixed11-candidate-audit.md) |  | 2026-12-16 | 8KB | `88a957c4` |
| [docs/reports/2026-07-27-fractal0-fixed11-mutual-correlation-pruning.md](../docs/reports/2026-07-27-fractal0-fixed11-mutual-correlation-pruning.md) |  | 2026-12-16 | 10KB | `fe9774d5` |
| [docs/reports/2026-07-27-fractal0-fixed11-retained-subset-mt4-parity.md](../docs/reports/2026-07-27-fractal0-fixed11-retained-subset-mt4-parity.md) |  | 2026-12-16 | 12KB | `5aa0c736` |
| [docs/reports/2026-07-29-fixed11-current-history-rerun.md](../docs/reports/2026-07-29-fixed11-current-history-rerun.md) |  | 2026-12-16 | 23KB | `e0a084a7` |
| [docs/reports/2026-07-29-fixed11-python-h1-chronology-fix.md](../docs/reports/2026-07-29-fixed11-python-h1-chronology-fix.md) |  | 2026-12-16 | 12KB | `536d886f` |
| [docs/reports/2026-07-29-fixed11-python-mt4-fill-chronology.md](../docs/reports/2026-07-29-fixed11-python-mt4-fill-chronology.md) |  | 2026-12-16 | 18KB | `6e60c337` |
| [docs/reports/2026-07-29-mt5-batch-selection-design.md](../docs/reports/2026-07-29-mt5-batch-selection-design.md) |  | 2026-12-16 | 2KB | `c19dfd31` |
| [docs/reports/2026-07-29-mt5-execution-loop-migration.md](../docs/reports/2026-07-29-mt5-execution-loop-migration.md) |  | 2026-12-16 | 8KB | `d9439d8a` |
| [docs/reports/2026-07-29-mt5-feasibility.md](../docs/reports/2026-07-29-mt5-feasibility.md) |  | 2026-12-16 | 2KB | `1ad4bc50` |
| [docs/reports/2026-07-29-mt5-manual-tester-runbook.md](../docs/reports/2026-07-29-mt5-manual-tester-runbook.md) |  | 2026-12-16 | 1KB | `0d991232` |
| [docs/reports/2026-07-30-mt5-single-rule-diagnostic-run.md](../docs/reports/2026-07-30-mt5-single-rule-diagnostic-run.md) |  | 2026-12-16 | 12KB | `3d58f7bc` |
| [docs/reports/2026-07-31-mt5-batch-selection.md](../docs/reports/2026-07-31-mt5-batch-selection.md) |  | 2026-12-16 | 14KB | `084ca3c5` |
| [docs/reports/2026-07-31-mt5-nero-parity.md](../docs/reports/2026-07-31-mt5-nero-parity.md) |  | 2026-12-16 | 5KB | `4d409cce` |
| [docs/reports/2026-07-31-mt5-ontradetransaction-lifecycle.md](../docs/reports/2026-07-31-mt5-ontradetransaction-lifecycle.md) |  | 2026-12-16 | 11KB | `f0dd3b78` |
| [docs/reports/2026-08-01-mt5-diagnostic-timing-contract.md](../docs/reports/2026-08-01-mt5-diagnostic-timing-contract.md) |  | 2026-12-16 | 16KB | `d691c90c` |
| [docs/reports/2026-08-01-mt5-execution-hygiene-postbatch.md](../docs/reports/2026-08-01-mt5-execution-hygiene-postbatch.md) |  | 2026-12-16 | 14KB | `56e19db9` |
| [docs/reports/2026-08-01-mt5-saved-batch-fill-rate-probe.md](../docs/reports/2026-08-01-mt5-saved-batch-fill-rate-probe.md) |  | 2026-12-16 | 16KB | `0fd61b17` |
| [docs/reports/2026-08-02-mt5-multi-position-probe.md](../docs/reports/2026-08-02-mt5-multi-position-probe.md) |  | 2026-12-16 | 17KB | `8e4198f6` |
| [docs/reports/2026-08-03-mt5-multi-position-closeout.md](../docs/reports/2026-08-03-mt5-multi-position-closeout.md) |  | 2026-12-16 | 29KB | `05c76abd` |
| [docs/reports/2026-08-10-position-ordinal-pnl-diagnostic.md](../docs/reports/2026-08-10-position-ordinal-pnl-diagnostic.md) |  | 2026-12-16 | 16KB | `d6bdc8eb` |
| [docs/reports/2026-08-11-mi-upper-bound.md](../docs/reports/2026-08-11-mi-upper-bound.md) |  | 2026-12-16 | 23KB | `47869b7d` |
| [docs/reports/README.md](../docs/reports/README.md) |  | 2026-12-16 | 2KB | `9a64f8af` |

## ML

| Path | Description | Status | Modified | Size | Hash |
|------|-------------|--------|----------|------|------|
| [ML/README.md](../ML/README.md) |  |  | 2026-12-16 | 17KB | `8e6c2c98` |
| [ML/ablation_study.py](../ML/ablation_study.py) | Ablation Study (ME-2): влияние длины истории на качество | 🏁 | 2026-12-16 | 4KB | `dd55ee84` |
| [ML/baseline/analyze_regression_updn_already_moved_audit.py](../ML/baseline/analyze_regression_updn_already_moved_audit.py) | Audit: движение до next-open entry | ✅ | 2026-12-16 | 28KB | `04568800` |
| [ML/baseline/analyze_stage6_2_range_w1_postmortem.py](../ML/baseline/analyze_stage6_2_range_w1_postmortem.py) | Stage 6.2 post-mortem | ✅ | 2026-12-16 | 28KB | `6450da16` |
| [ML/baseline/audit_fractal0_fixed11_candidate.py](../ML/baseline/audit_fractal0_fixed11_candidate.py) | Read-only candidate audit для `fractal0_fixed11_rich_entry_locked_test*` без нового выбора по `locked_test` | ✅ | 2026-12-16 | 24KB | `49c3009b` |
| [ML/baseline/audit_leaderboard_closure.py](../ML/baseline/audit_leaderboard_closure.py) | Closure/disclosure audit для 11 fixed leaderboard rows: cost, calendar, timezone, sequential positions и multi-seed без нового поиска | ✅ | 2026-12-16 | 26KB | `0b231fc1` |
| [ML/baseline/audit_leaderboard_robustness.py](../ML/baseline/audit_leaderboard_robustness.py) | Validation-slice audit 11 fixed normalized rich-entry leaderboard input rows без нового поиска и без `locked_test` | ✅ | 2026-12-16 | 30KB | `88ed537e` |
| [ML/baseline/audit_time_only_robustness.py](../ML/baseline/audit_time_only_robustness.py) | Validation-slice audit fixed normalized `time_only` winner без нового поиска и без `locked_test` | ✅ | 2026-12-16 | 28KB | `943d65a5` |
| [ML/baseline/baseline_experiments.py](../ML/baseline/baseline_experiments.py) | Baseline-модели (XGBoost, LightGBM, RF, SVM, LogReg) | 🏁 | 2026-12-16 | 40KB | `e1216862` |
| [ML/baseline/benchmark_direction_inside_frozen_movement_regime.py](../ML/baseline/benchmark_direction_inside_frozen_movement_regime.py) | Direction check inside frozen movement mask | ✅ | 2026-12-16 | 30KB | `691d70bc` |
| [ML/baseline/benchmark_direction_inside_frozen_movement_regime_rich_features.py](../ML/baseline/benchmark_direction_inside_frozen_movement_regime_rich_features.py) | Rich feature direction check and narrow seed replication inside frozen movement mask with resume/progress | ✅ | 2026-12-16 | 74KB | `b2680e6e` |
| [ML/baseline/benchmark_entry_based_amplitude_movement.py](../ML/baseline/benchmark_entry_based_amplitude_movement.py) | Entry-based amplitude movement-regime audit | ✅ | 2026-12-16 | 59KB | `f107dda3` |
| [ML/baseline/benchmark_entry_based_movement_filter.py](../ML/baseline/benchmark_entry_based_movement_filter.py) | Entry-based simple movement filter | ⚠️ | 2026-12-16 | 27KB | `099f88d6` |
| [ML/baseline/benchmark_entry_based_movement_filter_freeze.py](../ML/baseline/benchmark_entry_based_movement_filter_freeze.py) | Entry-based movement filter freeze runner | ✅ | 2026-12-16 | 33KB | `0e12e5a3` |
| [ML/baseline/benchmark_entry_based_next_open_closeout.py](../ML/baseline/benchmark_entry_based_next_open_closeout.py) | Entry-based closeout runner | ✅ | 2026-12-16 | 32KB | `e118810a` |
| [ML/baseline/benchmark_entry_based_powerful_tabular.py](../ML/baseline/benchmark_entry_based_powerful_tabular.py) | Entry-based tabular runner | ✅ | 2026-12-16 | 45KB | `09236427` |
| [ML/baseline/benchmark_entry_based_sequence_transformer.py](../ML/baseline/benchmark_entry_based_sequence_transformer.py) | Entry-based sequence Transformer runner | ✅ | 2026-12-16 | 46KB | `f8d73f1a` |
| [ML/baseline/benchmark_entry_based_updn_fractal_selection_ablation.py](../ML/baseline/benchmark_entry_based_updn_fractal_selection_ablation.py) | Entry-based fractal ablation | ✅ | 2026-12-16 | 51KB | `cbbee1d3` |
| [ML/baseline/benchmark_entry_based_updn_price_feature_matrix.py](../ML/baseline/benchmark_entry_based_updn_price_feature_matrix.py) | Entry-based Up/Dn price-feature matrix | ✅ | 2026-12-16 | 30KB | `1dd98792` |
| [ML/baseline/benchmark_fractal0_entry_exit_grid.py](../ML/baseline/benchmark_fractal0_entry_exit_grid.py) | Fractal0 entry/exit grid со stop-policy grid, M5 fill timestamp / same-H1 ordering, ML-exit и permutation correction | ✅ | 2026-12-16 | 83KB | `8c22e81f` |
| [ML/baseline/benchmark_fractal0_entry_quality_filter.py](../ML/baseline/benchmark_fractal0_entry_quality_filter.py) | ML-entry, rich-entry и normalized rich-entry quality фильтр для Fractal0 E3 поверх stop-grid winner без нового симулятора | ✅ | 2026-12-16 | 130KB | `1be7905b` |
| [ML/baseline/benchmark_fractal0_price_entry_mechanics.py](../ML/baseline/benchmark_fractal0_price_entry_mechanics.py) | Oracle-preflight входа через возврат цены к зоне `fractal0_price` | ✅ | 2026-12-16 | 30KB | `9be21f55` |
| [ML/baseline/benchmark_fractal_stop_breach.py](../ML/baseline/benchmark_fractal_stop_breach.py) | Stage 1 Fractal Stop Breach | ✅ | 2026-12-16 | 13KB | `186f1abf` |
| [ML/baseline/benchmark_fractal_stop_fav.py](../ML/baseline/benchmark_fractal_stop_fav.py) | Stage 2 Fractal Stop Fav | ✅ | 2026-12-16 | 26KB | `5b982cce` |
| [ML/baseline/benchmark_fractal_stop_stage3.py](../ML/baseline/benchmark_fractal_stop_stage3.py) |  |  | 2026-12-16 | 14KB | `83382da4` |
| [ML/baseline/benchmark_fractal_stop_stage3_1.py](../ML/baseline/benchmark_fractal_stop_stage3_1.py) |  |  | 2026-12-16 | 16KB | `7d967447` |
| [ML/baseline/benchmark_fractal_stop_stage3_2.py](../ML/baseline/benchmark_fractal_stop_stage3_2.py) |  |  | 2026-12-16 | 24KB | `6548f9c3` |
| [ML/baseline/benchmark_fractal_stop_stage4.py](../ML/baseline/benchmark_fractal_stop_stage4.py) | Stage 4 Fractal Stop benchmark | ✅ | 2026-12-16 | 27KB | `cbb0c1a2` |
| [ML/baseline/benchmark_fractal_stop_stage4_1.py](../ML/baseline/benchmark_fractal_stop_stage4_1.py) | Stage 4.1 controls | ✅ | 2026-12-16 | 34KB | `455369c6` |
| [ML/baseline/benchmark_fractal_stop_stage4_2.py](../ML/baseline/benchmark_fractal_stop_stage4_2.py) | Stage 4.2 corrected diagnostic | ✅ | 2026-12-16 | 27KB | `1151a158` |
| [ML/baseline/benchmark_limit_order_entry.py](../ML/baseline/benchmark_limit_order_entry.py) |  |  | 2026-12-16 | 9KB | `32700fef` |
| [ML/baseline/benchmark_next_open_entry_updn_foundation.py](../ML/baseline/benchmark_next_open_entry_updn_foundation.py) | Next-open entry Up/Dn foundation | ✅ | 2026-12-16 | 19KB | `1463ca6c` |
| [ML/baseline/benchmark_regression_updn_target_foundation.py](../ML/baseline/benchmark_regression_updn_target_foundation.py) | Regression Up/Dn target foundation | ✅ | 2026-12-16 | 34KB | `742e5523` |
| [ML/baseline/benchmark_stage4_6_clean_cycle.py](../ML/baseline/benchmark_stage4_6_clean_cycle.py) | Stage 4.6 clean cycle | ✅ | 2026-12-16 | 17KB | `d9822538` |
| [ML/baseline/benchmark_stage5_transformer_breach.py](../ML/baseline/benchmark_stage5_transformer_breach.py) | Stage 5 Transformer Breach | 🏁 | 2026-12-16 | 363KB | `ae8b81ac` |
| [ML/baseline/benchmark_stage6_1_relative_geometry.py](../ML/baseline/benchmark_stage6_1_relative_geometry.py) | Stage 6.1 relative fractal geometry profiles | ✅ | 2026-12-16 | 32KB | `6cde1ca0` |
| [ML/baseline/benchmark_stage6_2_price_action.py](../ML/baseline/benchmark_stage6_2_price_action.py) | Stage 6.2 price-action family | ✅ | 2026-12-16 | 35KB | `d45863fb` |
| [ML/baseline/benchmark_stage6_3_h6_feature_parity.py](../ML/baseline/benchmark_stage6_3_h6_feature_parity.py) | Stage 6.3 H6/H12 feature parity audit | ✅ | 2026-12-16 | 28KB | `d3c357c7` |
| [ML/baseline/benchmark_stage6_outcome_based.py](../ML/baseline/benchmark_stage6_outcome_based.py) | Stage 6.0 outcome-based triple-barrier baseline | ✅ | 2026-12-16 | 40KB | `02e85144` |
| [ML/baseline/compare_nero_by_time.py](../ML/baseline/compare_nero_by_time.py) |  |  | 2026-12-16 | 8KB | `38a1a0ab` |
| [ML/baseline/compare_nero_parity.py](../ML/baseline/compare_nero_parity.py) |  |  | 2026-12-16 | 9KB | `c1d663ca` |
| [ML/baseline/diagnose_stage4_3.py](../ML/baseline/diagnose_stage4_3.py) | Stage 4.3 loss decomposition | ✅ | 2026-12-16 | 64KB | `84f7957b` |
| [ML/baseline/diagnose_stage4_4.py](../ML/baseline/diagnose_stage4_4.py) | Stage 4.4 micro-check | ✅ | 2026-12-16 | 29KB | `c1595a48` |
| [ML/baseline/diagnose_stage4_5_exit_mechanics.py](../ML/baseline/diagnose_stage4_5_exit_mechanics.py) | Stage 4.5 exit mechanics | ✅ | 2026-12-16 | 22KB | `2d551922` |
| [ML/baseline/diagnose_stage4_gap.py](../ML/baseline/diagnose_stage4_gap.py) |  |  | 2026-12-16 | 27KB | `ed1a52e9` |
| [ML/baseline/diagnose_stage5_prep.py](../ML/baseline/diagnose_stage5_prep.py) | Stage 5 prep diagnostic | ✅ | 2026-12-16 | 17KB | `d1c5792c` |
| [ML/baseline/diagnose_walk_forward.py](../ML/baseline/diagnose_walk_forward.py) |  |  | 2026-12-16 | 24KB | `749b0549` |
| [ML/baseline/direction_only_signal.py](../ML/baseline/direction_only_signal.py) |  |  | 2026-12-16 | 6KB | `8d683a5b` |
| [ML/baseline/direction_updn_signal.py](../ML/baseline/direction_updn_signal.py) |  |  | 2026-12-16 | 3KB | `70523b5b` |
| [ML/baseline/export_mt5_entry_signals.py](../ML/baseline/export_mt5_entry_signals.py) | Экспорт MT5 entry signals с timing metadata и run_config hash | ✅ | 2026-12-16 | 10KB | `7587d3d9` |
| [ML/baseline/feature_ablation.py](../ML/baseline/feature_ablation.py) |  |  | 2026-12-16 | 16KB | `704db67c` |
| [ML/baseline/fractal0_fixed11_internal_closure_rerun.py](../ML/baseline/fractal0_fixed11_internal_closure_rerun.py) | Producer-level fixed11 internal closure rerun: stress-cost, timezone/calendar и multi-seed без `locked_test` | ✅ | 2026-12-16 | 69KB | `694fec17` |
| [ML/baseline/fractal_ablation.py](../ML/baseline/fractal_ablation.py) |  |  | 2026-12-16 | 9KB | `1e6b236f` |
| [ML/baseline/improve_stage4.py](../ML/baseline/improve_stage4.py) |  |  | 2026-12-16 | 33KB | `e5c6ddc8` |
| [ML/baseline/mt5_execution_diagnostics.py](../ML/baseline/mt5_execution_diagnostics.py) | Read-only diagnostics для MT5 event logs, errors и timing contract | ✅ | 2026-12-16 | 40KB | `816849b9` |
| [ML/baseline/mt5_signal_schema.py](../ML/baseline/mt5_signal_schema.py) | Executable schema source для MT5 signal/event CSV и timing validators | ✅ | 2026-12-16 | 6KB | `e16f806a` |
| [ML/baseline/oracle_fractal_stop_fav.py](../ML/baseline/oracle_fractal_stop_fav.py) | Oracle Fractal Stop Fav | ✅ | 2026-12-16 | 8KB | `02e614cf` |
| [ML/baseline/parse_mt5_execution_report.py](../ML/baseline/parse_mt5_execution_report.py) |  |  | 2026-12-16 | 5KB | `cc794eae` |
| [ML/baseline/position_ordinal_analysis.py](../ML/baseline/position_ordinal_analysis.py) |  |  | 2026-12-16 | 5KB | `8875e508` |
| [ML/baseline/prepare_mt5_entry_source.py](../ML/baseline/prepare_mt5_entry_source.py) | H1 bridge из entry-quality rows в MT5 diagnostic timing contract | ✅ | 2026-12-16 | 5KB | `dba32cbf` |
| [ML/baseline/prune_fractal0_fixed11_mutual_correlation.py](../ML/baseline/prune_fractal0_fixed11_mutual_correlation.py) | Read-only pruning 11 fixed Fractal0 rules by mutual overlap без нового winner по `locked_test` | ✅ | 2026-12-16 | 31KB | `7bed97a1` |
| [ML/baseline/reports/baseline_report.md](../ML/baseline/reports/baseline_report.md) |  |  | 2026-12-16 | 4KB | `66cbf52f` |
| [ML/baseline/reports/limit_order_spread_grid.md](../ML/baseline/reports/limit_order_spread_grid.md) |  |  | 2026-12-16 | 3KB | `f8f3c27b` |
| [ML/baseline/rf_gridsearch.py](../ML/baseline/rf_gridsearch.py) |  |  | 2026-12-16 | 6KB | `31bd8826` |
| [ML/baseline/run_fractal0_fixed11_rich_entry_locked_test.py](../ML/baseline/run_fractal0_fixed11_rich_entry_locked_test.py) | Wrapper 11 fixed normalized rich-entry rules для locked-test/rerun с M5 fill timestamp и diagnostic contract fields | ✅ | 2026-12-16 | 20KB | `956b1768` |
| [ML/baseline/run_mt5_batch.py](../ML/baseline/run_mt5_batch.py) | Batch-runner для 32 MT5 diagnostic candidates | ✅ | 2026-12-16 | 31KB | `c2b13b8e` |
| [ML/baseline/tb_direction_signal.py](../ML/baseline/tb_direction_signal.py) |  |  | 2026-12-16 | 8KB | `d211235a` |
| [ML/baseline/trail_stop_stage4.py](../ML/baseline/trail_stop_stage4.py) |  |  | 2026-12-16 | 21KB | `684b667a` |
| [ML/baseline_candidate_source.py](../ML/baseline_candidate_source.py) | Stage 07 baseline-first runner для candidate-source v2 | ✅ | 2026-12-16 | 10KB | `d2608702` |
| [ML/benchmark_buy_only_direction.py](../ML/benchmark_buy_only_direction.py) | BUY-only RF с исправленными признаками (Phase A/B/D rebuild) | ✅ | 2026-12-16 | 37KB | `59b3a74c` |
| [ML/benchmark_cross_instrument_robustness.py](../ML/benchmark_cross_instrument_robustness.py) | Cross-instrument robustness | ✅ | 2026-12-16 | 13KB | `d59921e5` |
| [ML/benchmark_entry_path_all_rows_ranking.py](../ML/benchmark_entry_path_all_rows_ranking.py) | All-rows ranking benchmark | ✅ | 2026-12-16 | 16KB | `56cff1e7` |
| [ML/benchmark_entry_path_binary_direction.py](../ML/benchmark_entry_path_binary_direction.py) | Binary-direction benchmark для entry_path | ✅ | 2026-12-16 | 26KB | `03739d36` |
| [ML/benchmark_entry_path_causal_surrogate.py](../ML/benchmark_entry_path_causal_surrogate.py) | Causal surrogate benchmark | ✅ | 2026-12-16 | 19KB | `304f831a` |
| [ML/benchmark_entry_path_direct_bar_model.py](../ML/benchmark_entry_path_direct_bar_model.py) | Direct bar model benchmark | ✅ | 2026-12-16 | 18KB | `ab227ac4` |
| [ML/benchmark_entry_path_fractal_level_direct_direction.py](../ML/benchmark_entry_path_fractal_level_direct_direction.py) | Fractal-level direct-direction benchmark | ✅ | 2026-12-16 | 29KB | `2194abb9` |
| [ML/benchmark_entry_path_fractal_level_signal.py](../ML/benchmark_entry_path_fractal_level_signal.py) | Fractal-level signal benchmark для entry_path | ✅ | 2026-12-16 | 7KB | `d2b2f04b` |
| [ML/benchmark_entry_path_score_direction.py](../ML/benchmark_entry_path_score_direction.py) | Score-direction benchmark для entry_path | ✅ | 2026-12-16 | 14KB | `8abb3d20` |
| [ML/benchmark_entry_path_signal_only_ablation.py](../ML/benchmark_entry_path_signal_only_ablation.py) | Signal-only ablation | ✅ | 2026-12-16 | 11KB | `52aa4508` |
| [ML/benchmark_entry_path_trade_filter.py](../ML/benchmark_entry_path_trade_filter.py) | Бенчмарк entry_path_v1 trade filter | 🏁 | 2026-12-16 | 6KB | `1bc86818` |
| [ML/benchmark_entry_path_v1_frequency.py](../ML/benchmark_entry_path_v1_frequency.py) | Frequency benchmark для базового entry_path_v1 selection layer | 🏁 | 2026-12-16 | 7KB | `e469b58a` |
| [ML/benchmark_entry_path_v1_quantile_filter.py](../ML/benchmark_entry_path_v1_quantile_filter.py) | Quantile filter benchmark on frozen A @ 7.5% baseline | ✅ | 2026-12-16 | 13KB | `40bbefc1` |
| [ML/benchmark_entry_path_v1_quantile_n_boost.py](../ML/benchmark_entry_path_v1_quantile_n_boost.py) |  |  | 2026-12-16 | 13KB | `6538fa97` |
| [ML/benchmark_entry_path_v2.py](../ML/benchmark_entry_path_v2.py) | Расширенный selection benchmark с bounded candidate families и risk diagnostics | ✅ | 2026-12-16 | 12KB | `34916e02` |
| [ML/benchmark_execution_policy_v2.py](../ML/benchmark_execution_policy_v2.py) | Execution policy benchmark | ✅ | 2026-12-16 | 16KB | `514040ec` |
| [ML/benchmark_fav_3_vs_12_standalone.py](../ML/benchmark_fav_3_vs_12_standalone.py) |  |  | 2026-12-16 | 16KB | `8e4214fd` |
| [ML/benchmark_outcome_targets.py](../ML/benchmark_outcome_targets.py) | Бенчмарк outcome targets: сравнение качества разных таргетов | 🏁 | 2026-12-16 | 14KB | `b821a51b` |
| [ML/benchmark_quantile_early_timeout.py](../ML/benchmark_quantile_early_timeout.py) |  |  | 2026-12-16 | 5KB | `dca2ba4f` |
| [ML/benchmark_quantile_fav_composition.py](../ML/benchmark_quantile_fav_composition.py) |  |  | 2026-12-16 | 15KB | `97a02b70` |
| [ML/benchmark_quantile_forward_validation.py](../ML/benchmark_quantile_forward_validation.py) |  |  | 2026-12-16 | 5KB | `a3386bcc` |
| [ML/benchmark_quantile_relaxed_composition.py](../ML/benchmark_quantile_relaxed_composition.py) |  |  | 2026-12-16 | 8KB | `67b8d711` |
| [ML/benchmark_signal_export_parity.py](../ML/benchmark_signal_export_parity.py) | Signal export parity audit | ✅ | 2026-12-16 | 10KB | `a5ab05fc` |
| [ML/benchmark_system_correlation.py](../ML/benchmark_system_correlation.py) | System correlation benchmark | ✅ | 2026-12-16 | 24KB | `c2a02130` |
| [ML/benchmark_take_skip_lib_pic_selection.py](../ML/benchmark_take_skip_lib_pic_selection.py) | Take/skip selection by `lib_PIC` | ✅ | 2026-12-16 | 18KB | `103dc4a1` |
| [ML/benchmark_take_skip_mt4_trailing_sequential.py](../ML/benchmark_take_skip_mt4_trailing_sequential.py) | Take/skip MT4 trailing comparison | ✅ | 2026-12-16 | 7KB | `1debf0f4` |
| [ML/benchmark_take_skip_trailing_stop.py](../ML/benchmark_take_skip_trailing_stop.py) |  |  | 2026-12-16 | 8KB | `b1f8f35d` |
| [ML/benchmark_take_skip_trailing_stop_v2.py](../ML/benchmark_take_skip_trailing_stop_v2.py) |  |  | 2026-12-16 | 5KB | `f1ef638b` |
| [ML/benchmark_take_skip_trailing_stop_v2_followup.py](../ML/benchmark_take_skip_trailing_stop_v2_followup.py) |  |  | 2026-12-16 | 10KB | `106613ee` |
| [ML/benchmark_telemetry_frequency_calibration.py](../ML/benchmark_telemetry_frequency_calibration.py) | Telemetry frequency calibration | ✅ | 2026-12-16 | 11KB | `51c02ce4` |
| [ML/benchmark_trailing_stop_target.py](../ML/benchmark_trailing_stop_target.py) | Validation-first benchmark для trailing-stop target exports | ✅ | 2026-12-16 | 1KB | `7c96419a` |
| [ML/benchmark_trailing_stop_target_quantile.py](../ML/benchmark_trailing_stop_target_quantile.py) | Validation-first benchmark для trailing-stop quantile exports | ✅ | 2026-12-16 | 8KB | `d8cf04ba` |
| [ML/benchmark_triple_barrier_mt4_execution.py](../ML/benchmark_triple_barrier_mt4_execution.py) |  |  | 2026-12-16 | 4KB | `3ef3e057` |
| [ML/compare_architectures.py](../ML/compare_architectures.py) | Сравнение 4 архитектур | 🏁 | 2026-12-16 | 13KB | `adc3937c` |
| [ML/conformal/calibrate.py](../ML/conformal/calibrate.py) | Split Conformal Prediction калибровка | 🏁 | 2026-12-16 | 14KB | `d316ff0e` |
| [ML/conformal/conformal_quantiles.json](../ML/conformal/conformal_quantiles.json) |  |  | 2026-12-16 | 399B | `6d9e2e03` |
| [ML/data_loader.py](../ML/data_loader.py) | Dataset/DataLoader: CSV → 3D тензор (N, 100, 20) | ✅ | 2026-12-16 | 73KB | `99819f65` |
| [ML/entry_path_direct_direction_targets.py](../ML/entry_path_direct_direction_targets.py) | Target helpers для direct direction | ✅ | 2026-12-16 | 11KB | `4d77c81d` |
| [ML/entry_path_feature_bank.py](../ML/entry_path_feature_bank.py) | Entry path feature bank: оконные сводки строки и row-wise context features | ✅ | 2026-12-16 | 3KB | `1445c400` |
| [ML/entry_path_level_targets.py](../ML/entry_path_level_targets.py) | Target helpers для fractal-level entry path | ✅ | 2026-12-16 | 7KB | `0e33bad7` |
| [ML/entry_path_task.py](../ML/entry_path_task.py) | Entry path task: определения targets, метрики, export helpers | ✅ | 2026-12-16 | 17KB | `f60dbc66` |
| [ML/entry_path_trade_filter.py](../ML/entry_path_trade_filter.py) | Entry path trade filter: candidate B score, weighted loss baseline | ✅ | 2026-12-16 | 14KB | `54d61050` |
| [ML/entry_path_v1_quantile_ensemble.py](../ML/entry_path_v1_quantile_ensemble.py) | Агрегация quantile-прогнозов по нескольким seed для n-boost проверки | ✅ | 2026-12-16 | 965B | `1f32dd16` |
| [ML/entry_path_v1_quantile_task.py](../ML/entry_path_v1_quantile_task.py) | Entry path v1 quantile task: export/report helpers и metrics | ✅ | 2026-12-16 | 8KB | `6e03b05a` |
| [ML/evaluate_test.py](../ML/evaluate_test.py) | OOS оценка (profit factor, precision) на тестовой выборке | ✅ | 2026-12-16 | 40KB | `b22a681f` |
| [ML/experiment_logger.py](../ML/experiment_logger.py) | CSV-логгер экспериментов | 🏁 | 2026-12-16 | 20KB | `ac98edd8` |
| [ML/export_entry_path_predictions.py](../ML/export_entry_path_predictions.py) | Entry-path inference export | ✅ | 2026-12-16 | 8KB | `367f4065` |
| [ML/export_entry_path_v1_quantile_predictions.py](../ML/export_entry_path_v1_quantile_predictions.py) | Export quantile predictions | ✅ | 2026-12-16 | 6KB | `38bc75e8` |
| [ML/export_entry_path_v1_quantile_rule.py](../ML/export_entry_path_v1_quantile_rule.py) |  |  | 2026-12-16 | 7KB | `aa96afd9` |
| [ML/export_take_skip_v2_predictions.py](../ML/export_take_skip_v2_predictions.py) | Экспорт take/skip v2 predictions | ✅ | 2026-12-16 | 10KB | `a904d007` |
| [ML/export_updn_active_predictions.py](../ML/export_updn_active_predictions.py) |  |  | 2026-12-16 | 4KB | `515bde2e` |
| [ML/feature_bank_comparison_diagnostics.py](../ML/feature_bank_comparison_diagnostics.py) | Сравнение feature-bank вариантов | ✅ | 2026-12-16 | 9KB | `3599f7fa` |
| [ML/feature_importance_diagnostics.py](../ML/feature_importance_diagnostics.py) | Диагностика важности feature groups | ✅ | 2026-12-16 | 16KB | `82e28b86` |
| [ML/feature_screen_entry_path.py](../ML/feature_screen_entry_path.py) | Диагностический feature screening для entry_path_v1 | ✅ | 2026-12-16 | 782B | `473127c5` |
| [ML/fractal_level_feature_builder.py](../ML/fractal_level_feature_builder.py) | Feature builder для fractal-level задач | ✅ | 2026-12-16 | 22KB | `0e9565c0` |
| [ML/lib_pic_feature_profiles.py](../ML/lib_pic_feature_profiles.py) | Профили признаков `lib_PIC` | ✅ | 2026-12-16 | 4KB | `6da69e68` |
| [ML/lib_pic_geometry_feature_bank.py](../ML/lib_pic_geometry_feature_bank.py) | Производные признаки геометрии уровней `lib_PIC` | ✅ | 2026-12-16 | 7KB | `24dd7aaa` |
| [ML/lib_pic_path_reaction_feature_bank.py](../ML/lib_pic_path_reaction_feature_bank.py) | Path-reaction признаки `lib_PIC` | ✅ | 2026-12-16 | 8KB | `a47b0ff1` |
| [ML/limit_order_train.py](../ML/limit_order_train.py) |  |  | 2026-12-16 | 11KB | `5f2829eb` |
| [ML/live_safe_audit.py](../ML/live_safe_audit.py) | Core-типы live-safe audit и свод feature verdict → system verdict | ✅ | 2026-12-16 | 5KB | `8aeb6ecd` |
| [ML/live_safe_audit_registry.py](../ML/live_safe_audit_registry.py) | Реестр прибыльных ML-систем для повторного live-safe audit | ✅ | 2026-12-16 | 3KB | `20c94868` |
| [ML/losses.py](../ML/losses.py) | FocalLoss, HuberLoss, AsymmetricLoss | ✅ | 2026-12-16 | 9KB | `b66ced3d` |
| [ML/model_sweep_candidate_source.py](../ML/model_sweep_candidate_source.py) | Stage 08 model sweep | ✅ | 2026-12-16 | 19KB | `aa317cfd` |
| [ML/models/__init__.py](../ML/models/__init__.py) |  |  | 2026-12-16 | 1KB | `15669a9b` |
| [ML/models/bilstm.py](../ML/models/bilstm.py) | Bi-LSTM | 🏁 | 2026-12-16 | 4KB | `4aa2023e` |
| [ML/models/cnn1d.py](../ML/models/cnn1d.py) | 1D-CNN | 🏁 | 2026-12-16 | 4KB | `bd1fab57` |
| [ML/models/entry_path_dual_stream_transformer.py](../ML/models/entry_path_dual_stream_transformer.py) | Dual-stream entry_path модель: sequence branch + engineered branch | ✅ | 2026-12-16 | 4KB | `597779ed` |
| [ML/models/entry_path_transformer.py](../ML/models/entry_path_transformer.py) | EntryPathTransformer — специализированный Transformer для entry_path_v1 | ✅ | 2026-12-16 | 4KB | `41ffb003` |
| [ML/models/entry_path_v1_quantile_transformer.py](../ML/models/entry_path_v1_quantile_transformer.py) | EntryPathV1QuantileTransformer — entry_path_v1 + q10/q90 heads | ✅ | 2026-12-16 | 4KB | `68bafa95` |
| [ML/models/fractal_breach_transformer.py](../ML/models/fractal_breach_transformer.py) | Stage 5 breach Transformer | 🏁 | 2026-12-16 | 6KB | `090fddf9` |
| [ML/models/hybrid_cnn_lstm.py](../ML/models/hybrid_cnn_lstm.py) | Hybrid CNN+LSTM | 🏁 | 2026-12-16 | 5KB | `06ff47b8` |
| [ML/models/take_skip_dual_stream_transformer.py](../ML/models/take_skip_dual_stream_transformer.py) | Dual-stream Transformer для `take_skip_v2`: sequence branch + `lib_PIC` feature branch | ✅ | 2026-12-16 | 3KB | `d645930f` |
| [ML/models/trailing_stop_target_quantile_transformer.py](../ML/models/trailing_stop_target_quantile_transformer.py) | Trailing-stop quantile Transformer | ✅ | 2026-12-16 | 2KB | `61f57808` |
| [ML/models/transformer.py](../ML/models/transformer.py) | Transformer Encoder (лучшая архитектура) | ✅ | 2026-12-16 | 7KB | `e1b62b6e` |
| [ML/multi_scale_fractal_features.py](../ML/multi_scale_fractal_features.py) | Multi-scale fractal feature bank | ✅ | 2026-12-16 | 1KB | `c73c28c3` |
| [ML/online_tester_reconciliation.py](../ML/online_tester_reconciliation.py) | Online/tester reconciliation | ✅ | 2026-12-16 | 21KB | `24040876` |
| [ML/optimize.py](../ML/optimize.py) | Optuna оптимизация гиперпараметров | 🏁 | 2026-12-16 | 19KB | `80f179e6` |
| [ML/pll_normalizer.py](../ML/pll_normalizer.py) |  |  | 2026-12-16 | 8KB | `3ac39fd4` |
| [ML/prepare_entry_path_mt4_parity.py](../ML/prepare_entry_path_mt4_parity.py) | Entry-path MT4 parity export | ✅ | 2026-12-16 | 7KB | `0227d595` |
| [ML/prepare_raw_features.py](../ML/prepare_raw_features.py) | Извлечение сырых признаков из OHLC для direct-direction (Phase 0) | ✅ | 2026-12-16 | 19KB | `e2098ef4` |
| [ML/reports/architecture_comparison_classification.md](../ML/reports/architecture_comparison_classification.md) |  |  | 2026-12-16 | 3KB | `c0fe9f2d` |
| [ML/reports/architecture_comparison_regression.md](../ML/reports/architecture_comparison_regression.md) |  |  | 2026-12-16 | 1KB | `3fe65254` |
| [ML/reports/architecture_comparison_regression_updn.md](../ML/reports/architecture_comparison_regression_updn.md) |  |  | 2026-12-16 | 1KB | `bc5e1dc4` |
| [ML/reports/buy_only_direction_rebuild/frozen_test.json](../ML/reports/buy_only_direction_rebuild/frozen_test.json) |  |  | 2026-12-16 | 1KB | `a326384f` |
| [ML/reports/buy_only_direction_rebuild/phase_a_summary.json](../ML/reports/buy_only_direction_rebuild/phase_a_summary.json) |  |  | 2026-12-16 | 21KB | `fe504c56` |
| [ML/reports/buy_only_direction_rebuild/phase_b_summary.json](../ML/reports/buy_only_direction_rebuild/phase_b_summary.json) |  |  | 2026-12-16 | 2KB | `7f10fe5d` |
| [ML/reports/buy_only_direction_rebuild/summary.json](../ML/reports/buy_only_direction_rebuild/summary.json) |  |  | 2026-12-16 | 21KB | `fe504c56` |
| [ML/reports/cross_instrument_robustness/eurusd_transfer_test_labeled/run_metadata.json](../ML/reports/cross_instrument_robustness/eurusd_transfer_test_labeled/run_metadata.json) |  |  | 2026-12-16 | 95B | `b8c4d5ef` |
| [ML/reports/cross_instrument_robustness/eurusd_transfer_test_labeled/summary.json](../ML/reports/cross_instrument_robustness/eurusd_transfer_test_labeled/summary.json) |  |  | 2026-12-16 | 15KB | `8d954e85` |
| [ML/reports/cross_instrument_robustness/finalize_labeled_temp.py](../ML/reports/cross_instrument_robustness/finalize_labeled_temp.py) |  |  | 2026-12-16 | 2KB | `e8aae810` |
| [ML/reports/cross_instrument_robustness/gbpusd_transfer_test_labeled/run_metadata.json](../ML/reports/cross_instrument_robustness/gbpusd_transfer_test_labeled/run_metadata.json) |  |  | 2026-12-16 | 95B | `b8c4d5ef` |
| [ML/reports/cross_instrument_robustness/gbpusd_transfer_test_labeled/summary.json](../ML/reports/cross_instrument_robustness/gbpusd_transfer_test_labeled/summary.json) |  |  | 2026-12-16 | 15KB | `4b3e2ef4` |
| [ML/reports/cross_instrument_robustness/generated/EURUSD/eurusd_transfer_manifest.json](../ML/reports/cross_instrument_robustness/generated/EURUSD/eurusd_transfer_manifest.json) |  |  | 2026-12-16 | 912B | `32e2b8eb` |
| [ML/reports/cross_instrument_robustness/generated/GBPUSD/gbpusd_transfer_manifest.json](../ML/reports/cross_instrument_robustness/generated/GBPUSD/gbpusd_transfer_manifest.json) |  |  | 2026-12-16 | 912B | `e1ab0e18` |
| [ML/reports/cross_instrument_robustness/generated/USDCHF/usdchf_transfer_manifest.json](../ML/reports/cross_instrument_robustness/generated/USDCHF/usdchf_transfer_manifest.json) |  |  | 2026-12-16 | 912B | `b7cef6eb` |
| [ML/reports/cross_instrument_robustness/manifest_cross_instrument_transfer.json](../ML/reports/cross_instrument_robustness/manifest_cross_instrument_transfer.json) |  |  | 2026-12-16 | 3KB | `1e7814b0` |
| [ML/reports/cross_instrument_robustness/manifest_metaquotes_baseline.json](../ML/reports/cross_instrument_robustness/manifest_metaquotes_baseline.json) |  |  | 2026-12-16 | 824B | `61aa0027` |
| [ML/reports/cross_instrument_robustness/manifest_xagusd_transfer.json](../ML/reports/cross_instrument_robustness/manifest_xagusd_transfer.json) |  |  | 2026-12-16 | 885B | `6f8aaed0` |
| [ML/reports/cross_instrument_robustness/manifest_xagusd_transfer_qf.json](../ML/reports/cross_instrument_robustness/manifest_xagusd_transfer_qf.json) |  |  | 2026-12-16 | 667B | `236d2bff` |
| [ML/reports/cross_instrument_robustness/manifest_xagusd_transfer_test_labeled.json](../ML/reports/cross_instrument_robustness/manifest_xagusd_transfer_test_labeled.json) |  |  | 2026-12-16 | 913B | `974ca96f` |
| [ML/reports/cross_instrument_robustness/manifest_xauusd_provider_drift.json](../ML/reports/cross_instrument_robustness/manifest_xauusd_provider_drift.json) |  |  | 2026-12-16 | 825B | `3d686bf2` |
| [ML/reports/cross_instrument_robustness/metaquotes_baseline/run_metadata.json](../ML/reports/cross_instrument_robustness/metaquotes_baseline/run_metadata.json) |  |  | 2026-12-16 | 95B | `543171a5` |
| [ML/reports/cross_instrument_robustness/metaquotes_baseline/summary.json](../ML/reports/cross_instrument_robustness/metaquotes_baseline/summary.json) |  |  | 2026-12-16 | 30KB | `a8a1e20d` |
| [ML/reports/cross_instrument_robustness/metaquotes_baseline_reference.json](../ML/reports/cross_instrument_robustness/metaquotes_baseline_reference.json) |  |  | 2026-12-16 | 512B | `033d5470` |
| [ML/reports/cross_instrument_robustness/run_single_instrument_transfer.py](../ML/reports/cross_instrument_robustness/run_single_instrument_transfer.py) |  |  | 2026-12-16 | 5KB | `7d257dff` |
| [ML/reports/cross_instrument_robustness/usdchf_transfer_test_labeled/run_metadata.json](../ML/reports/cross_instrument_robustness/usdchf_transfer_test_labeled/run_metadata.json) |  |  | 2026-12-16 | 95B | `b8c4d5ef` |
| [ML/reports/cross_instrument_robustness/usdchf_transfer_test_labeled/summary.json](../ML/reports/cross_instrument_robustness/usdchf_transfer_test_labeled/summary.json) |  |  | 2026-12-16 | 14KB | `233fd4ed` |
| [ML/reports/cross_instrument_robustness/xagusd_transfer_qf/run_metadata.json](../ML/reports/cross_instrument_robustness/xagusd_transfer_qf/run_metadata.json) |  |  | 2026-12-16 | 95B | `5cc06b98` |
| [ML/reports/cross_instrument_robustness/xagusd_transfer_qf/summary.json](../ML/reports/cross_instrument_robustness/xagusd_transfer_qf/summary.json) |  |  | 2026-12-16 | 8KB | `9432f622` |
| [ML/reports/cross_instrument_robustness/xagusd_transfer_test_labeled/run_metadata.json](../ML/reports/cross_instrument_robustness/xagusd_transfer_test_labeled/run_metadata.json) |  |  | 2026-12-16 | 95B | `b8c4d5ef` |
| [ML/reports/cross_instrument_robustness/xagusd_transfer_test_labeled/summary.json](../ML/reports/cross_instrument_robustness/xagusd_transfer_test_labeled/summary.json) |  |  | 2026-12-16 | 14KB | `e79a0708` |
| [ML/reports/cross_instrument_robustness/xauusd_provider_drift/run_metadata.json](../ML/reports/cross_instrument_robustness/xauusd_provider_drift/run_metadata.json) |  |  | 2026-12-16 | 95B | `543171a5` |
| [ML/reports/cross_instrument_robustness/xauusd_provider_drift/summary.json](../ML/reports/cross_instrument_robustness/xauusd_provider_drift/summary.json) |  |  | 2026-12-16 | 31KB | `6f9ff316` |
| [ML/reports/current_feature_importance/report.md](../ML/reports/current_feature_importance/report.md) |  |  | 2026-12-16 | 2KB | `c58147a6` |
| [ML/reports/current_feature_importance/summary.json](../ML/reports/current_feature_importance/summary.json) |  |  | 2026-12-16 | 448B | `a5f93df1` |
| [ML/reports/direct_direction_chain_audit/minimal_repro_checks.json](../ML/reports/direct_direction_chain_audit/minimal_repro_checks.json) |  |  | 2026-12-16 | 3KB | `221806f9` |
| [ML/reports/direction_inside_frozen_movement_regime.json](../ML/reports/direction_inside_frozen_movement_regime.json) |  |  | 2026-12-16 | 22KB | `f879bd3a` |
| [ML/reports/direction_only_signal.json](../ML/reports/direction_only_signal.json) |  |  | 2026-12-16 | 2KB | `e760a7ba` |
| [ML/reports/entry_based_movement_filter.json](../ML/reports/entry_based_movement_filter.json) |  |  | 2026-12-16 | 5KB | `4df425e2` |
| [ML/reports/entry_based_movement_filter_freeze.json](../ML/reports/entry_based_movement_filter_freeze.json) |  |  | 2026-12-16 | 14KB | `e0dcfc86` |
| [ML/reports/entry_path_cross_instrument_robustness/eurusd_transfer/run_metadata.json](../ML/reports/entry_path_cross_instrument_robustness/eurusd_transfer/run_metadata.json) |  |  | 2026-12-16 | 95B | `5cc06b98` |
| [ML/reports/entry_path_cross_instrument_robustness/eurusd_transfer/summary.json](../ML/reports/entry_path_cross_instrument_robustness/eurusd_transfer/summary.json) |  |  | 2026-12-16 | 9KB | `b779356d` |
| [ML/reports/entry_path_cross_instrument_robustness/gbpusd_transfer/run_metadata.json](../ML/reports/entry_path_cross_instrument_robustness/gbpusd_transfer/run_metadata.json) |  |  | 2026-12-16 | 95B | `5cc06b98` |
| [ML/reports/entry_path_cross_instrument_robustness/gbpusd_transfer/summary.json](../ML/reports/entry_path_cross_instrument_robustness/gbpusd_transfer/summary.json) |  |  | 2026-12-16 | 9KB | `76c393b3` |
| [ML/reports/entry_path_cross_instrument_robustness/generated/EURUSD/eurusd_transfer_manifest.json](../ML/reports/entry_path_cross_instrument_robustness/generated/EURUSD/eurusd_transfer_manifest.json) |  |  | 2026-12-16 | 757B | `6f658484` |
| [ML/reports/entry_path_cross_instrument_robustness/generated/GBPUSD/gbpusd_transfer_manifest.json](../ML/reports/entry_path_cross_instrument_robustness/generated/GBPUSD/gbpusd_transfer_manifest.json) |  |  | 2026-12-16 | 757B | `81bab660` |
| [ML/reports/entry_path_cross_instrument_robustness/generated/USDCHF/usdchf_transfer_manifest.json](../ML/reports/entry_path_cross_instrument_robustness/generated/USDCHF/usdchf_transfer_manifest.json) |  |  | 2026-12-16 | 757B | `85d92a34` |
| [ML/reports/entry_path_cross_instrument_robustness/generated/XAGUSD/xagusd_transfer_manifest.json](../ML/reports/entry_path_cross_instrument_robustness/generated/XAGUSD/xagusd_transfer_manifest.json) |  |  | 2026-12-16 | 757B | `ad35efc7` |
| [ML/reports/entry_path_cross_instrument_robustness/generated/XAUUSD_ALPARI/xauusd_provider_drift_manifest.json](../ML/reports/entry_path_cross_instrument_robustness/generated/XAUUSD_ALPARI/xauusd_provider_drift_manifest.json) |  |  | 2026-12-16 | 767B | `f547abae` |
| [ML/reports/entry_path_cross_instrument_robustness/manifest_metaquotes_baseline.json](../ML/reports/entry_path_cross_instrument_robustness/manifest_metaquotes_baseline.json) |  |  | 2026-12-16 | 775B | `6542c434` |
| [ML/reports/entry_path_cross_instrument_robustness/metaquotes_baseline/run_metadata.json](../ML/reports/entry_path_cross_instrument_robustness/metaquotes_baseline/run_metadata.json) |  |  | 2026-12-16 | 95B | `77c70099` |
| [ML/reports/entry_path_cross_instrument_robustness/metaquotes_baseline/summary.json](../ML/reports/entry_path_cross_instrument_robustness/metaquotes_baseline/summary.json) |  |  | 2026-12-16 | 9KB | `ed311b43` |
| [ML/reports/entry_path_cross_instrument_robustness/metaquotes_baseline_reference.json](../ML/reports/entry_path_cross_instrument_robustness/metaquotes_baseline_reference.json) |  |  | 2026-12-16 | 353B | `388b418f` |
| [ML/reports/entry_path_cross_instrument_robustness/usdchf_transfer/run_metadata.json](../ML/reports/entry_path_cross_instrument_robustness/usdchf_transfer/run_metadata.json) |  |  | 2026-12-16 | 95B | `5cc06b98` |
| [ML/reports/entry_path_cross_instrument_robustness/usdchf_transfer/summary.json](../ML/reports/entry_path_cross_instrument_robustness/usdchf_transfer/summary.json) |  |  | 2026-12-16 | 9KB | `b4553942` |
| [ML/reports/entry_path_cross_instrument_robustness/verdict_overview.json](../ML/reports/entry_path_cross_instrument_robustness/verdict_overview.json) |  |  | 2026-12-16 | 3KB | `eebe1587` |
| [ML/reports/entry_path_cross_instrument_robustness/xagusd_transfer/run_metadata.json](../ML/reports/entry_path_cross_instrument_robustness/xagusd_transfer/run_metadata.json) |  |  | 2026-12-16 | 95B | `5cc06b98` |
| [ML/reports/entry_path_cross_instrument_robustness/xagusd_transfer/summary.json](../ML/reports/entry_path_cross_instrument_robustness/xagusd_transfer/summary.json) |  |  | 2026-12-16 | 9KB | `f3fc4ba2` |
| [ML/reports/entry_path_cross_instrument_robustness/xauusd_provider_drift/run_metadata.json](../ML/reports/entry_path_cross_instrument_robustness/xauusd_provider_drift/run_metadata.json) |  |  | 2026-12-16 | 95B | `77c70099` |
| [ML/reports/entry_path_cross_instrument_robustness/xauusd_provider_drift/summary.json](../ML/reports/entry_path_cross_instrument_robustness/xauusd_provider_drift/summary.json) |  |  | 2026-12-16 | 9KB | `f975fb1a` |
| [ML/reports/entry_path_trade_filter_after_head_split/entry_path_trade_filter_report.md](../ML/reports/entry_path_trade_filter_after_head_split/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 536B | `2dbd3e0a` |
| [ML/reports/entry_path_trade_filter_after_head_split/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_trade_filter_after_head_split/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `2f9e801c` |
| [ML/reports/entry_path_trade_filter_after_pathcls20/entry_path_trade_filter_report.md](../ML/reports/entry_path_trade_filter_after_pathcls20/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 536B | `7b9539cf` |
| [ML/reports/entry_path_trade_filter_after_pathcls20/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_trade_filter_after_pathcls20/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 2KB | `062a50ec` |
| [ML/reports/entry_path_trade_filter_after_pathcls_sequence/entry_path_trade_filter_report.md](../ML/reports/entry_path_trade_filter_after_pathcls_sequence/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 544B | `7d0c8863` |
| [ML/reports/entry_path_trade_filter_after_pathcls_sequence/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_trade_filter_after_pathcls_sequence/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `756079bf` |
| [ML/reports/entry_path_trade_filter_after_selection_guard/entry_path_trade_filter_report.md](../ML/reports/entry_path_trade_filter_after_selection_guard/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 541B | `201a0e3e` |
| [ML/reports/entry_path_trade_filter_after_selection_guard/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_trade_filter_after_selection_guard/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `a077c548` |
| [ML/reports/entry_path_trade_filter_compare_path6/entry_path_trade_filter_report.md](../ML/reports/entry_path_trade_filter_compare_path6/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 528B | `a9a86071` |
| [ML/reports/entry_path_trade_filter_compare_path6/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_trade_filter_compare_path6/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `ece7ee12` |
| [ML/reports/entry_path_trade_filter_narrow/entry_path_trade_filter_report.md](../ML/reports/entry_path_trade_filter_narrow/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 521B | `d4d1887c` |
| [ML/reports/entry_path_trade_filter_narrow/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_trade_filter_narrow/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `e186a9fd` |
| [ML/reports/entry_path_trade_filter_report.md](../ML/reports/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 495B | `e8a9e03d` |
| [ML/reports/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `ead9e11c` |
| [ML/reports/entry_path_v1_all_rows_ranking/summary.json](../ML/reports/entry_path_v1_all_rows_ranking/summary.json) |  |  | 2026-12-16 | 9KB | `c68a7074` |
| [ML/reports/entry_path_v1_all_rows_ranking/summary.md](../ML/reports/entry_path_v1_all_rows_ranking/summary.md) |  |  | 2026-12-16 | 1KB | `975255a2` |
| [ML/reports/entry_path_v1_binary_direction/frozen_test.json](../ML/reports/entry_path_v1_binary_direction/frozen_test.json) |  |  | 2026-12-16 | 1KB | `1dfea12b` |
| [ML/reports/entry_path_v1_binary_direction/summary.json](../ML/reports/entry_path_v1_binary_direction/summary.json) |  |  | 2026-12-16 | 1KB | `8b9fe83c` |
| [ML/reports/entry_path_v1_causal_surrogate/summary.json](../ML/reports/entry_path_v1_causal_surrogate/summary.json) |  |  | 2026-12-16 | 3KB | `30d10ab7` |
| [ML/reports/entry_path_v1_causal_surrogate/summary.md](../ML/reports/entry_path_v1_causal_surrogate/summary.md) |  |  | 2026-12-16 | 542B | `0e0a1c3b` |
| [ML/reports/entry_path_v1_direct_bar_model/summary.json](../ML/reports/entry_path_v1_direct_bar_model/summary.json) |  |  | 2026-12-16 | 6KB | `13bc1992` |
| [ML/reports/entry_path_v1_direct_bar_model/summary.md](../ML/reports/entry_path_v1_direct_bar_model/summary.md) |  |  | 2026-12-16 | 694B | `902cd983` |
| [ML/reports/entry_path_v1_direct_direction_improvement/E0_ablation_results.md](../ML/reports/entry_path_v1_direct_direction_improvement/E0_ablation_results.md) |  |  | 2026-12-16 | 2KB | `18906d28` |
| [ML/reports/entry_path_v1_direct_direction_improvement/E1_binary_direction_results.md](../ML/reports/entry_path_v1_direct_direction_improvement/E1_binary_direction_results.md) |  |  | 2026-12-16 | 2KB | `a4ef3f83` |
| [ML/reports/entry_path_v1_direct_direction_improvement/E2_hgb_lr_results.md](../ML/reports/entry_path_v1_direct_direction_improvement/E2_hgb_lr_results.md) |  |  | 2026-12-16 | 1KB | `96e420c3` |
| [ML/reports/entry_path_v1_direct_direction_improvement/E3_zone_features_results.md](../ML/reports/entry_path_v1_direct_direction_improvement/E3_zone_features_results.md) |  |  | 2026-12-16 | 1KB | `205b1514` |
| [ML/reports/entry_path_v1_direct_direction_improvement/E5_score_direction_results.md](../ML/reports/entry_path_v1_direct_direction_improvement/E5_score_direction_results.md) |  |  | 2026-12-16 | 2KB | `5117d4e1` |
| [ML/reports/entry_path_v1_direct_direction_improvement/aggregate_summary.md](../ML/reports/entry_path_v1_direct_direction_improvement/aggregate_summary.md) |  |  | 2026-12-16 | 5KB | `58faba29` |
| [ML/reports/entry_path_v1_fractal_level_direct_direction/feature_audit.json](../ML/reports/entry_path_v1_fractal_level_direct_direction/feature_audit.json) |  |  | 2026-12-16 | 3KB | `23085403` |
| [ML/reports/entry_path_v1_fractal_level_direct_direction/summary.json](../ML/reports/entry_path_v1_fractal_level_direct_direction/summary.json) |  |  | 2026-12-16 | 10KB | `1c312dd6` |
| [ML/reports/entry_path_v1_fractal_level_signal/direction_baseline.json](../ML/reports/entry_path_v1_fractal_level_signal/direction_baseline.json) |  |  | 2026-12-16 | 2KB | `d5b17f2a` |
| [ML/reports/entry_path_v1_fractal_level_signal/feature_audit.json](../ML/reports/entry_path_v1_fractal_level_signal/feature_audit.json) |  |  | 2026-12-16 | 3KB | `70511070` |
| [ML/reports/entry_path_v1_frequency/final_verdict.json](../ML/reports/entry_path_v1_frequency/final_verdict.json) |  |  | 2026-12-16 | 637B | `c96361ff` |
| [ML/reports/entry_path_v1_frequency/run_metadata.json](../ML/reports/entry_path_v1_frequency/run_metadata.json) |  |  | 2026-12-16 | 218B | `4c8fa299` |
| [ML/reports/entry_path_v1_frequency/selected_candidate.json](../ML/reports/entry_path_v1_frequency/selected_candidate.json) |  |  | 2026-12-16 | 251B | `f2b86a6f` |
| [ML/reports/entry_path_v1_frequency_v2/final_verdict.json](../ML/reports/entry_path_v1_frequency_v2/final_verdict.json) |  |  | 2026-12-16 | 1KB | `3fa39482` |
| [ML/reports/entry_path_v1_frequency_v2/run_metadata.json](../ML/reports/entry_path_v1_frequency_v2/run_metadata.json) |  |  | 2026-12-16 | 243B | `6316d165` |
| [ML/reports/entry_path_v1_frequency_v2/selected_candidate.json](../ML/reports/entry_path_v1_frequency_v2/selected_candidate.json) |  |  | 2026-12-16 | 513B | `b69272ad` |
| [ML/reports/entry_path_v1_live_safe/audit_a/a_family_seed_threshold_audit_summary.json](../ML/reports/entry_path_v1_live_safe/audit_a/a_family_seed_threshold_audit_summary.json) |  |  | 2026-12-16 | 1KB | `d554a410` |
| [ML/reports/entry_path_v1_live_safe/audit_a/frozen_a_audit_summary.json](../ML/reports/entry_path_v1_live_safe/audit_a/frozen_a_audit_summary.json) |  |  | 2026-12-16 | 1KB | `f031ea71` |
| [ML/reports/entry_path_v1_live_safe/entry_path_trade_filter_report.md](../ML/reports/entry_path_v1_live_safe/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 519B | `db1d2a0f` |
| [ML/reports/entry_path_v1_live_safe/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_v1_live_safe/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `29edc3c4` |
| [ML/reports/entry_path_v1_live_safe/multi_seed_summary.json](../ML/reports/entry_path_v1_live_safe/multi_seed_summary.json) |  |  | 2026-12-16 | 2KB | `aa15eb51` |
| [ML/reports/entry_path_v1_live_safe/seed_007/entry_path_trade_filter_report.md](../ML/reports/entry_path_v1_live_safe/seed_007/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 557B | `09c8c388` |
| [ML/reports/entry_path_v1_live_safe/seed_007/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_v1_live_safe/seed_007/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `1b9cf711` |
| [ML/reports/entry_path_v1_live_safe/seed_007/result.json](../ML/reports/entry_path_v1_live_safe/seed_007/result.json) |  |  | 2026-12-16 | 2KB | `21ed6ab7` |
| [ML/reports/entry_path_v1_live_safe/seed_017/entry_path_trade_filter_report.md](../ML/reports/entry_path_v1_live_safe/seed_017/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 528B | `4b967a95` |
| [ML/reports/entry_path_v1_live_safe/seed_017/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_v1_live_safe/seed_017/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `a5bedf83` |
| [ML/reports/entry_path_v1_live_safe/seed_017/result.json](../ML/reports/entry_path_v1_live_safe/seed_017/result.json) |  |  | 2026-12-16 | 2KB | `3729f8b9` |
| [ML/reports/entry_path_v1_live_safe/seed_042/result.json](../ML/reports/entry_path_v1_live_safe/seed_042/result.json) |  |  | 2026-12-16 | 2KB | `f8445a1d` |
| [ML/reports/entry_path_v1_live_safe/seed_042/selected_rule.json](../ML/reports/entry_path_v1_live_safe/seed_042/selected_rule.json) |  |  | 2026-12-16 | 1KB | `29edc3c4` |
| [ML/reports/entry_path_v1_live_safe/seed_042/trade_filter_report.md](../ML/reports/entry_path_v1_live_safe/seed_042/trade_filter_report.md) |  |  | 2026-12-16 | 519B | `db1d2a0f` |
| [ML/reports/entry_path_v1_live_safe/seed_077/entry_path_trade_filter_report.md](../ML/reports/entry_path_v1_live_safe/seed_077/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 529B | `b10386a1` |
| [ML/reports/entry_path_v1_live_safe/seed_077/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_v1_live_safe/seed_077/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `c9132626` |
| [ML/reports/entry_path_v1_live_safe/seed_077/result.json](../ML/reports/entry_path_v1_live_safe/seed_077/result.json) |  |  | 2026-12-16 | 2KB | `9ae2053a` |
| [ML/reports/entry_path_v1_live_safe/seed_123/entry_path_trade_filter_report.md](../ML/reports/entry_path_v1_live_safe/seed_123/entry_path_trade_filter_report.md) |  |  | 2026-12-16 | 530B | `1410cf6d` |
| [ML/reports/entry_path_v1_live_safe/seed_123/entry_path_trade_filter_selected_rule.json](../ML/reports/entry_path_v1_live_safe/seed_123/entry_path_trade_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `b0da3773` |
| [ML/reports/entry_path_v1_live_safe/seed_123/result.json](../ML/reports/entry_path_v1_live_safe/seed_123/result.json) |  |  | 2026-12-16 | 2KB | `1deffb2e` |
| [ML/reports/entry_path_v1_nearest_k16/summary.json](../ML/reports/entry_path_v1_nearest_k16/summary.json) |  |  | 2026-12-16 | 38KB | `c2cd44e4` |
| [ML/reports/entry_path_v1_nearest_k4_geometry_only/summary.json](../ML/reports/entry_path_v1_nearest_k4_geometry_only/summary.json) |  |  | 2026-12-16 | 6KB | `b830fcbe` |
| [ML/reports/entry_path_v1_nearest_k4_hgb/summary.json](../ML/reports/entry_path_v1_nearest_k4_hgb/summary.json) |  |  | 2026-12-16 | 10KB | `4f0ded21` |
| [ML/reports/entry_path_v1_nearest_k4_lr/summary.json](../ML/reports/entry_path_v1_nearest_k4_lr/summary.json) |  |  | 2026-12-16 | 10KB | `c8272495` |
| [ML/reports/entry_path_v1_nearest_k6/summary.json](../ML/reports/entry_path_v1_nearest_k6/summary.json) |  |  | 2026-12-16 | 14KB | `88a47480` |
| [ML/reports/entry_path_v1_nearest_k8/summary.json](../ML/reports/entry_path_v1_nearest_k8/summary.json) |  |  | 2026-12-16 | 19KB | `7c4b08bc` |
| [ML/reports/entry_path_v1_quantile_filter_report.md](../ML/reports/entry_path_v1_quantile_filter_report.md) |  |  | 2026-12-16 | 706B | `0d99ebcd` |
| [ML/reports/entry_path_v1_quantile_filter_selected_rule.json](../ML/reports/entry_path_v1_quantile_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `f665ab0d` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/multi_seed_summary.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/multi_seed_summary.json) |  |  | 2026-12-16 | 2KB | `c04294b8` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/n_boost/n_boost_result.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/n_boost/n_boost_result.json) |  |  | 2026-12-16 | 1KB | `bc8ca1d1` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_007/entry_path_v1_quantile_filter_report.md](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_007/entry_path_v1_quantile_filter_report.md) |  |  | 2026-12-16 | 784B | `e322b4af` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_007/entry_path_v1_quantile_filter_selected_rule.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_007/entry_path_v1_quantile_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `75b5246c` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_007/result.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_007/result.json) |  |  | 2026-12-16 | 2KB | `eae94c0a` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_017/entry_path_v1_quantile_filter_report.md](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_017/entry_path_v1_quantile_filter_report.md) |  |  | 2026-12-16 | 730B | `3c9becc3` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_017/entry_path_v1_quantile_filter_selected_rule.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_017/entry_path_v1_quantile_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `75dc9dfe` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_017/result.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_017/result.json) |  |  | 2026-12-16 | 2KB | `2f581d61` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_042/entry_path_v1_quantile_filter_report.md](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_042/entry_path_v1_quantile_filter_report.md) |  |  | 2026-12-16 | 734B | `93515d31` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_042/entry_path_v1_quantile_filter_selected_rule.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_042/entry_path_v1_quantile_filter_selected_rule.json) |  |  | 2026-12-16 | 2KB | `8f6e7efa` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_042/result.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_042/result.json) |  |  | 2026-12-16 | 2KB | `0754fd54` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_077/entry_path_v1_quantile_filter_report.md](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_077/entry_path_v1_quantile_filter_report.md) |  |  | 2026-12-16 | 741B | `b661b8f9` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_077/entry_path_v1_quantile_filter_selected_rule.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_077/entry_path_v1_quantile_filter_selected_rule.json) |  |  | 2026-12-16 | 2KB | `ef91132b` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_077/result.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_077/result.json) |  |  | 2026-12-16 | 2KB | `18710caf` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_123/entry_path_v1_quantile_filter_report.md](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_123/entry_path_v1_quantile_filter_report.md) |  |  | 2026-12-16 | 729B | `0f00805b` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_123/entry_path_v1_quantile_filter_selected_rule.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_123/entry_path_v1_quantile_filter_selected_rule.json) |  |  | 2026-12-16 | 1KB | `7d0d2ea6` |
| [ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_123/result.json](../ML/reports/entry_path_v1_quantile_live_safe_baseline/seed_123/result.json) |  |  | 2026-12-16 | 2KB | `4485f5d3` |
| [ML/reports/entry_path_v1_quantile_selected_rule.json](../ML/reports/entry_path_v1_quantile_selected_rule.json) |  |  | 2026-12-16 | 2KB | `a2fce0f7` |
| [ML/reports/entry_path_v1_score_direction/summary.json](../ML/reports/entry_path_v1_score_direction/summary.json) |  |  | 2026-12-16 | 269B | `761b2790` |
| [ML/reports/entry_path_v1_signal_only_ablation/summary.json](../ML/reports/entry_path_v1_signal_only_ablation/summary.json) |  |  | 2026-12-16 | 7KB | `6cf21739` |
| [ML/reports/entry_path_v1_signal_only_ablation/summary.md](../ML/reports/entry_path_v1_signal_only_ablation/summary.md) |  |  | 2026-12-16 | 1KB | `ad02cfab` |
| [ML/reports/entry_path_v1_zones/summary.json](../ML/reports/entry_path_v1_zones/summary.json) |  |  | 2026-12-16 | 14KB | `95fdf5ac` |
| [ML/reports/entry_path_v1_zones_plus_nearest_k4/summary.json](../ML/reports/entry_path_v1_zones_plus_nearest_k4/summary.json) |  |  | 2026-12-16 | 24KB | `46eb5bcc` |
| [ML/reports/evaluate_test_H12.md](../ML/reports/evaluate_test_H12.md) |  |  | 2026-12-16 | 513B | `8b8eb347` |
| [ML/reports/evaluate_test_entry_path_v1.md](../ML/reports/evaluate_test_entry_path_v1.md) |  |  | 2026-12-16 | 1KB | `a6f68803` |
| [ML/reports/evaluate_test_entry_path_v1_features_baseline_clean.md](../ML/reports/evaluate_test_entry_path_v1_features_baseline_clean.md) |  |  | 2026-12-16 | 1KB | `46ed4ec9` |
| [ML/reports/evaluate_test_entry_path_v1_quantile.md](../ML/reports/evaluate_test_entry_path_v1_quantile.md) |  |  | 2026-12-16 | 523B | `03c3cfb6` |
| [ML/reports/evaluate_test_take_skip_trailing_stop_v1.md](../ML/reports/evaluate_test_take_skip_trailing_stop_v1.md) |  |  | 2026-12-16 | 274B | `057fadd1` |
| [ML/reports/evaluate_test_take_skip_trailing_stop_v2.md](../ML/reports/evaluate_test_take_skip_trailing_stop_v2.md) |  |  | 2026-12-16 | 277B | `1c95661a` |
| [ML/reports/evaluate_test_tb.md](../ML/reports/evaluate_test_tb.md) |  |  | 2026-12-16 | 1KB | `295448ff` |
| [ML/reports/evaluate_test_trailing_stop_target_quantile_v1.md](../ML/reports/evaluate_test_trailing_stop_target_quantile_v1.md) |  |  | 2026-12-16 | 385B | `e972ae90` |
| [ML/reports/evaluate_test_trailing_stop_target_v1.md](../ML/reports/evaluate_test_trailing_stop_target_v1.md) |  |  | 2026-12-16 | 304B | `087f3217` |
| [ML/reports/evaluate_validation_entry_path_v1.md](../ML/reports/evaluate_validation_entry_path_v1.md) |  |  | 2026-12-16 | 1KB | `6eb89813` |
| [ML/reports/execution_policy_v2/frequency_trail_scan/summary.json](../ML/reports/execution_policy_v2/frequency_trail_scan/summary.json) |  |  | 2026-12-16 | 3KB | `8a130d60` |
| [ML/reports/execution_policy_v2/summary.json](../ML/reports/execution_policy_v2/summary.json) |  |  | 2026-12-16 | 26KB | `63d0a3c5` |
| [ML/reports/fav_3_vs_12_standalone/run_metadata.json](../ML/reports/fav_3_vs_12_standalone/run_metadata.json) |  |  | 2026-12-16 | 1KB | `4a787ee9` |
| [ML/reports/fav_3_vs_12_standalone/selected_threshold.json](../ML/reports/fav_3_vs_12_standalone/selected_threshold.json) |  |  | 2026-12-16 | 532B | `d941fc13` |
| [ML/reports/fav_3_vs_12_standalone/verdict.json](../ML/reports/fav_3_vs_12_standalone/verdict.json) |  |  | 2026-12-16 | 893B | `1fc84a37` |
| [ML/reports/feature_bank_clean_comparison/report.md](../ML/reports/feature_bank_clean_comparison/report.md) |  |  | 2026-12-16 | 1KB | `ea8f6f93` |
| [ML/reports/feature_bank_clean_comparison/summary.json](../ML/reports/feature_bank_clean_comparison/summary.json) |  |  | 2026-12-16 | 1KB | `e60069a0` |
| [ML/reports/feature_bank_comparison/report.md](../ML/reports/feature_bank_comparison/report.md) |  |  | 2026-12-16 | 1KB | `f4f494ed` |
| [ML/reports/feature_bank_comparison/summary.json](../ML/reports/feature_bank_comparison/summary.json) |  |  | 2026-12-16 | 1KB | `bec216b2` |
| [ML/reports/fractal0_entry_exit_grid.json](../ML/reports/fractal0_entry_exit_grid.json) |  |  | 2026-12-16 | 37KB | `31926fc4` |
| [ML/reports/fractal0_entry_exit_grid_m5_full.json](../ML/reports/fractal0_entry_exit_grid_m5_full.json) |  |  | 2026-12-16 | 36KB | `d2c08f7f` |
| [ML/reports/fractal0_entry_exit_grid_m5_winner.json](../ML/reports/fractal0_entry_exit_grid_m5_winner.json) |  |  | 2026-12-16 | 3KB | `832edcae` |
| [ML/reports/fractal0_entry_quality_filter.json](../ML/reports/fractal0_entry_quality_filter.json) |  |  | 2026-12-16 | 29KB | `f94714f7` |
| [ML/reports/fractal0_fixed11_candidate_audit.json](../ML/reports/fractal0_fixed11_candidate_audit.json) |  |  | 2026-12-16 | 6KB | `25e76fe9` |
| [ML/reports/fractal0_fixed11_current_history_comparison.json](../ML/reports/fractal0_fixed11_current_history_comparison.json) |  |  | 2026-12-16 | 16KB | `09ff58f8` |
| [ML/reports/fractal0_fixed11_h1_chronology_fix_comparison.json](../ML/reports/fractal0_fixed11_h1_chronology_fix_comparison.json) |  |  | 2026-12-16 | 1KB | `f9c41c45` |
| [ML/reports/fractal0_fixed11_internal_closure_rerun.json](../ML/reports/fractal0_fixed11_internal_closure_rerun.json) |  |  | 2026-12-16 | 10KB | `8680ed76` |
| [ML/reports/fractal0_fixed11_mutual_correlation_pruning_retained_subset.json](../ML/reports/fractal0_fixed11_mutual_correlation_pruning_retained_subset.json) |  |  | 2026-12-16 | 194KB | `b616f0c9` |
| [ML/reports/fractal0_fixed11_mutual_correlation_pruning_summary.json](../ML/reports/fractal0_fixed11_mutual_correlation_pruning_summary.json) |  |  | 2026-12-16 | 3KB | `4165a1a9` |
| [ML/reports/fractal0_fixed11_retained_mt4_parity/feasibility.json](../ML/reports/fractal0_fixed11_retained_mt4_parity/feasibility.json) |  |  | 2026-12-16 | 2KB | `0d1e0a82` |
| [ML/reports/fractal0_fixed11_retained_mt4_parity/fill_chronology_manifest.json](../ML/reports/fractal0_fixed11_retained_mt4_parity/fill_chronology_manifest.json) |  |  | 2026-12-16 | 13KB | `90fa165e` |
| [ML/reports/fractal0_fixed11_retained_mt4_parity/fixed11_rule_signal_exports.json](../ML/reports/fractal0_fixed11_retained_mt4_parity/fixed11_rule_signal_exports.json) |  |  | 2026-12-16 | 3KB | `4c1d8c05` |
| [ML/reports/fractal0_fixed11_retained_mt4_parity/freeze.json](../ML/reports/fractal0_fixed11_retained_mt4_parity/freeze.json) |  |  | 2026-12-16 | 2KB | `00a86f7d` |
| [ML/reports/fractal0_fixed11_retained_mt4_parity/reconcile_fill_chronology.py](../ML/reports/fractal0_fixed11_retained_mt4_parity/reconcile_fill_chronology.py) |  |  | 2026-12-16 | 14KB | `143e8d39` |
| [ML/reports/fractal0_fixed11_rich_entry_locked_test.json](../ML/reports/fractal0_fixed11_rich_entry_locked_test.json) |  |  | 2026-12-16 | 2KB | `374ed486` |
| [ML/reports/fractal0_fixed11_rich_entry_locked_test_current_history.json](../ML/reports/fractal0_fixed11_rich_entry_locked_test_current_history.json) |  |  | 2026-12-16 | 3KB | `6a8ea239` |
| [ML/reports/fractal0_fixed11_rich_entry_locked_test_h1_chronology_fix.json](../ML/reports/fractal0_fixed11_rich_entry_locked_test_h1_chronology_fix.json) |  |  | 2026-12-16 | 4KB | `5bd02cdf` |
| [ML/reports/fractal0_rich_entry_quality_normalized_artifact_auto_check.json](../ML/reports/fractal0_rich_entry_quality_normalized_artifact_auto_check.json) |  |  | 2026-12-16 | 4KB | `e6ae7b37` |
| [ML/reports/fractal0_stop_grid_m5.json](../ML/reports/fractal0_stop_grid_m5.json) |  |  | 2026-12-16 | 51KB | `e4f749be` |
| [ML/reports/fractal_ablation.json](../ML/reports/fractal_ablation.json) |  |  | 2026-12-16 | 14KB | `087d60c8` |
| [ML/reports/fractal_ablation_test.json](../ML/reports/fractal_ablation_test.json) |  |  | 2026-12-16 | 10KB | `5de28e52` |
| [ML/reports/fractal_stop_breach_baseline.json](../ML/reports/fractal_stop_breach_baseline.json) |  |  | 2026-12-16 | 12KB | `9920d61d` |
| [ML/reports/fractal_stop_breach_frozen_test.json](../ML/reports/fractal_stop_breach_frozen_test.json) |  |  | 2026-12-16 | 7KB | `22b13f6c` |
| [ML/reports/fractal_stop_fav_frozen_rule.json](../ML/reports/fractal_stop_fav_frozen_rule.json) |  |  | 2026-12-16 | 308B | `a5acd8d7` |
| [ML/reports/fractal_stop_fav_frozen_test.json](../ML/reports/fractal_stop_fav_frozen_test.json) |  |  | 2026-12-16 | 4KB | `9a68bebd` |
| [ML/reports/frozen_exit_policy.json](../ML/reports/frozen_exit_policy.json) |  |  | 2026-12-16 | 537B | `4da12318` |
| [ML/reports/label_convention_audit.md](../ML/reports/label_convention_audit.md) |  |  | 2026-12-16 | 3KB | `f1a62a4c` |
| [ML/reports/leaderboard_closure_audit.json](../ML/reports/leaderboard_closure_audit.json) |  |  | 2026-12-16 | 4KB | `b3bde77c` |
| [ML/reports/limit_order_transformer.json](../ML/reports/limit_order_transformer.json) |  |  | 2026-12-16 | 1KB | `e843ef45` |
| [ML/reports/live_safe_ml_audit/entry_path_v1/artifact_inventory.json](../ML/reports/live_safe_ml_audit/entry_path_v1/artifact_inventory.json) |  |  | 2026-12-16 | 997B | `2c0fea7b` |
| [ML/reports/live_safe_ml_audit/entry_path_v1/legacy_export_metadata.json](../ML/reports/live_safe_ml_audit/entry_path_v1/legacy_export_metadata.json) |  |  | 2026-12-16 | 347B | `7e79d1b9` |
| [ML/reports/live_safe_ml_audit/entry_path_v1/legacy_reproduction.json](../ML/reports/live_safe_ml_audit/entry_path_v1/legacy_reproduction.json) |  |  | 2026-12-16 | 2KB | `7cd7e9b2` |
| [ML/reports/live_safe_ml_audit/entry_path_v1/verdict.json](../ML/reports/live_safe_ml_audit/entry_path_v1/verdict.json) |  |  | 2026-12-16 | 513B | `0989534c` |
| [ML/reports/live_safe_ml_audit/entry_path_v1_quantile/artifact_inventory.json](../ML/reports/live_safe_ml_audit/entry_path_v1_quantile/artifact_inventory.json) |  |  | 2026-12-16 | 1KB | `1c5709af` |
| [ML/reports/live_safe_ml_audit/entry_path_v1_quantile/legacy_export_metadata.json](../ML/reports/live_safe_ml_audit/entry_path_v1_quantile/legacy_export_metadata.json) |  |  | 2026-12-16 | 444B | `cba4678a` |
| [ML/reports/live_safe_ml_audit/entry_path_v1_quantile/legacy_reproduction.json](../ML/reports/live_safe_ml_audit/entry_path_v1_quantile/legacy_reproduction.json) |  |  | 2026-12-16 | 1KB | `3a2da5c7` |
| [ML/reports/live_safe_ml_audit/entry_path_v1_quantile/verdict.json](../ML/reports/live_safe_ml_audit/entry_path_v1_quantile/verdict.json) |  |  | 2026-12-16 | 539B | `d610f477` |
| [ML/reports/live_safe_ml_audit/feature_contract_summary.json](../ML/reports/live_safe_ml_audit/feature_contract_summary.json) |  |  | 2026-12-16 | 658B | `edf19ffe` |
| [ML/reports/live_safe_ml_audit/frequency/artifact_inventory.json](../ML/reports/live_safe_ml_audit/frequency/artifact_inventory.json) |  |  | 2026-12-16 | 870B | `309ff4de` |
| [ML/reports/live_safe_ml_audit/frequency/legacy_export_metadata.json](../ML/reports/live_safe_ml_audit/frequency/legacy_export_metadata.json) |  |  | 2026-12-16 | 715B | `efac01ff` |
| [ML/reports/live_safe_ml_audit/frequency/legacy_reproduction.json](../ML/reports/live_safe_ml_audit/frequency/legacy_reproduction.json) |  |  | 2026-12-16 | 1KB | `ef368484` |
| [ML/reports/live_safe_ml_audit/frequency/verdict.json](../ML/reports/live_safe_ml_audit/frequency/verdict.json) |  |  | 2026-12-16 | 729B | `b283e698` |
| [ML/reports/live_safe_ml_audit/legacy_export_summary.json](../ML/reports/live_safe_ml_audit/legacy_export_summary.json) |  |  | 2026-12-16 | 4KB | `1421df0f` |
| [ML/reports/live_safe_ml_audit/legacy_reproduction_summary.json](../ML/reports/live_safe_ml_audit/legacy_reproduction_summary.json) |  |  | 2026-12-16 | 8KB | `479e2c1c` |
| [ML/reports/live_safe_ml_audit/manifest.json](../ML/reports/live_safe_ml_audit/manifest.json) |  |  | 2026-12-16 | 9KB | `48b1dbb4` |
| [ML/reports/live_safe_ml_audit/original_plus_path/artifact_inventory.json](../ML/reports/live_safe_ml_audit/original_plus_path/artifact_inventory.json) |  |  | 2026-12-16 | 1KB | `d7a6d667` |
| [ML/reports/live_safe_ml_audit/original_plus_path/legacy_export_metadata.json](../ML/reports/live_safe_ml_audit/original_plus_path/legacy_export_metadata.json) |  |  | 2026-12-16 | 795B | `b0de7ed0` |
| [ML/reports/live_safe_ml_audit/original_plus_path/legacy_reproduction.json](../ML/reports/live_safe_ml_audit/original_plus_path/legacy_reproduction.json) |  |  | 2026-12-16 | 1KB | `941b3788` |
| [ML/reports/live_safe_ml_audit/original_plus_path/verdict.json](../ML/reports/live_safe_ml_audit/original_plus_path/verdict.json) |  |  | 2026-12-16 | 738B | `5e473c4d` |
| [ML/reports/live_safe_ml_audit/quality/artifact_inventory.json](../ML/reports/live_safe_ml_audit/quality/artifact_inventory.json) |  |  | 2026-12-16 | 864B | `094256c6` |
| [ML/reports/live_safe_ml_audit/quality/legacy_export_metadata.json](../ML/reports/live_safe_ml_audit/quality/legacy_export_metadata.json) |  |  | 2026-12-16 | 708B | `61748342` |
| [ML/reports/live_safe_ml_audit/quality/legacy_reproduction.json](../ML/reports/live_safe_ml_audit/quality/legacy_reproduction.json) |  |  | 2026-12-16 | 1KB | `ddcff55b` |
| [ML/reports/live_safe_ml_audit/quality/verdict.json](../ML/reports/live_safe_ml_audit/quality/verdict.json) |  |  | 2026-12-16 | 727B | `6e173e29` |
| [ML/reports/live_safe_ml_audit/verdict_summary.json](../ML/reports/live_safe_ml_audit/verdict_summary.json) |  |  | 2026-12-16 | 3KB | `d1d7c226` |
| [ML/reports/methodology_cycle_candidate_source_v2/README.md](../ML/reports/methodology_cycle_candidate_source_v2/README.md) |  |  | 2026-12-16 | 3KB | `93b1a5fc` |
| [ML/reports/methodology_cycle_candidate_source_v2/candidate_source_live_safe_audit.md](../ML/reports/methodology_cycle_candidate_source_v2/candidate_source_live_safe_audit.md) |  |  | 2026-12-16 | 2KB | `87798cc8` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage00_research_contract.json](../ML/reports/methodology_cycle_candidate_source_v2/stage00_research_contract.json) |  |  | 2026-12-16 | 3KB | `929dd33f` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage01_gate_verdict.json](../ML/reports/methodology_cycle_candidate_source_v2/stage01_gate_verdict.json) |  |  | 2026-12-16 | 5KB | `4f490eb2` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage01_raw_data_inventory.json](../ML/reports/methodology_cycle_candidate_source_v2/stage01_raw_data_inventory.json) |  |  | 2026-12-16 | 4KB | `ab4f45ad` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage02_data_pipeline.json](../ML/reports/methodology_cycle_candidate_source_v2/stage02_data_pipeline.json) |  |  | 2026-12-16 | 3KB | `cffbff43` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage03_leakage_gate.json](../ML/reports/methodology_cycle_candidate_source_v2/stage03_leakage_gate.json) |  |  | 2026-12-16 | 4KB | `5f498f87` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage04_labeling_audit.json](../ML/reports/methodology_cycle_candidate_source_v2/stage04_labeling_audit.json) |  |  | 2026-12-16 | 5KB | `d5009b71` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage05_eda_audit.json](../ML/reports/methodology_cycle_candidate_source_v2/stage05_eda_audit.json) |  |  | 2026-12-16 | 3KB | `48862ccc` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage06_temporal_split_manifest.json](../ML/reports/methodology_cycle_candidate_source_v2/stage06_temporal_split_manifest.json) |  |  | 2026-12-16 | 2KB | `29823971` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage07_baselines.json](../ML/reports/methodology_cycle_candidate_source_v2/stage07_baselines.json) |  |  | 2026-12-16 | 16KB | `02fc44ba` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage08_model_sweep.json](../ML/reports/methodology_cycle_candidate_source_v2/stage08_model_sweep.json) |  |  | 2026-12-16 | 2KB | `4d07ed46` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage09_frozen_rule.json](../ML/reports/methodology_cycle_candidate_source_v2/stage09_frozen_rule.json) |  |  | 2026-12-16 | 2KB | `b0280abd` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage09_stability_refreeze.json](../ML/reports/methodology_cycle_candidate_source_v2/stage09_stability_refreeze.json) |  |  | 2026-12-16 | 116KB | `07346468` |
| [ML/reports/methodology_cycle_candidate_source_v2/stage10_frozen_test_oos.json](../ML/reports/methodology_cycle_candidate_source_v2/stage10_frozen_test_oos.json) |  |  | 2026-12-16 | 7KB | `8c158f4f` |
| [ML/reports/mi_upper_bound.json](../ML/reports/mi_upper_bound.json) |  |  | 2026-12-16 | 124KB | `b64a47ca` |
| [ML/reports/mi_upper_bound_k10.json](../ML/reports/mi_upper_bound_k10.json) |  |  | 2026-12-16 | 22KB | `f8306917` |
| [ML/reports/mi_upper_bound_k15.json](../ML/reports/mi_upper_bound_k15.json) |  |  | 2026-12-16 | 22KB | `4148dc96` |
| [ML/reports/mt4_entry_path_v1_live_safe_parity/entry_path_v1_live_safe_a075_rule.json](../ML/reports/mt4_entry_path_v1_live_safe_parity/entry_path_v1_live_safe_a075_rule.json) |  |  | 2026-12-16 | 3KB | `14b7cc3f` |
| [ML/reports/mt4_entry_path_v1_live_safe_parity/metadata.json](../ML/reports/mt4_entry_path_v1_live_safe_parity/metadata.json) |  |  | 2026-12-16 | 3KB | `bacc13b6` |
| [ML/reports/mt4_entry_path_v1_live_safe_parity/reconciliation_2022_2025/summary.json](../ML/reports/mt4_entry_path_v1_live_safe_parity/reconciliation_2022_2025/summary.json) |  |  | 2026-12-16 | 3KB | `5cb5fe58` |
| [ML/reports/mt4_entry_path_v1_live_safe_parity/reconciliation_2022_2025/summary.md](../ML/reports/mt4_entry_path_v1_live_safe_parity/reconciliation_2022_2025/summary.md) |  |  | 2026-12-16 | 279B | `75a53f21` |
| [ML/reports/mt5_execution_loop/README.md](../ML/reports/mt5_execution_loop/README.md) |  |  | 2026-12-16 | 739B | `34a0d75f` |
| [ML/reports/mt5_execution_loop/batch/_smoke/metrics.json](../ML/reports/mt5_execution_loop/batch/_smoke/metrics.json) |  |  | 2026-12-16 | 850B | `bb7a7957` |
| [ML/reports/mt5_execution_loop/batch/batch_summary.json](../ML/reports/mt5_execution_loop/batch/batch_summary.json) |  |  | 2026-12-16 | 66KB | `83c7bb8f` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_12h_thr0.05/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_12h_thr0.05/entry_signals.json) |  |  | 2026-12-16 | 2KB | `0e6452c8` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_12h_thr0.1/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_12h_thr0.1/entry_signals.json) |  |  | 2026-12-16 | 2KB | `4fdb9cb7` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_12h_thr0.2/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_12h_thr0.2/entry_signals.json) |  |  | 2026-12-16 | 2KB | `4b5f15ae` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_12h_thr0.3/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_12h_thr0.3/entry_signals.json) |  |  | 2026-12-16 | 2KB | `9a976121` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_24h_thr0.05/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_24h_thr0.05/entry_signals.json) |  |  | 2026-12-16 | 2KB | `27befbc0` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_24h_thr0.1/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_24h_thr0.1/entry_signals.json) |  |  | 2026-12-16 | 2KB | `31ca02fd` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_24h_thr0.2/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_24h_thr0.2/entry_signals.json) |  |  | 2026-12-16 | 2KB | `6c4bfc14` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_24h_thr0.3/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_24h_thr0.3/entry_signals.json) |  |  | 2026-12-16 | 2KB | `24547bbc` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_3h_thr0.05/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_3h_thr0.05/entry_signals.json) |  |  | 2026-12-16 | 2KB | `5fdd7204` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_3h_thr0.1/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_3h_thr0.1/entry_signals.json) |  |  | 2026-12-16 | 2KB | `c7a8f1fe` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_3h_thr0.2/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_3h_thr0.2/entry_signals.json) |  |  | 2026-12-16 | 2KB | `266d8d8e` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_3h_thr0.3/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_3h_thr0.3/entry_signals.json) |  |  | 2026-12-16 | 2KB | `f1411d26` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_6h_thr0.05/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_6h_thr0.05/entry_signals.json) |  |  | 2026-12-16 | 2KB | `16760776` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_6h_thr0.1/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_6h_thr0.1/entry_signals.json) |  |  | 2026-12-16 | 2KB | `44e10248` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_6h_thr0.2/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_6h_thr0.2/entry_signals.json) |  |  | 2026-12-16 | 2KB | `dce1ef96` |
| [ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_6h_thr0.3/entry_signals.json](../ML/reports/mt5_execution_loop/batch/simple_combined_extra_trees_small_6h_thr0.3/entry_signals.json) |  |  | 2026-12-16 | 2KB | `fdebca4a` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_12h_thr0.05/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_12h_thr0.05/entry_signals.json) |  |  | 2026-12-16 | 2KB | `1deb27a4` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_12h_thr0.1/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_12h_thr0.1/entry_signals.json) |  |  | 2026-12-16 | 2KB | `3e264293` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_12h_thr0.2/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_12h_thr0.2/entry_signals.json) |  |  | 2026-12-16 | 2KB | `9e79e364` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_12h_thr0.3/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_12h_thr0.3/entry_signals.json) |  |  | 2026-12-16 | 2KB | `99eafa58` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_24h_thr0.05/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_24h_thr0.05/entry_signals.json) |  |  | 2026-12-16 | 2KB | `1ed707ca` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_24h_thr0.1/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_24h_thr0.1/entry_signals.json) |  |  | 2026-12-16 | 2KB | `7c19c065` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_24h_thr0.2/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_24h_thr0.2/entry_signals.json) |  |  | 2026-12-16 | 2KB | `50aeb05b` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_24h_thr0.3/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_24h_thr0.3/entry_signals.json) |  |  | 2026-12-16 | 2KB | `97a60fca` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_6h_thr0.05/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_6h_thr0.05/entry_signals.json) |  |  | 2026-12-16 | 2KB | `cbe597b6` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_6h_thr0.1/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_6h_thr0.1/entry_signals.json) |  |  | 2026-12-16 | 2KB | `3662954d` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_6h_thr0.2/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_6h_thr0.2/entry_signals.json) |  |  | 2026-12-16 | 2KB | `7b59e24e` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_6h_thr0.3/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_extra_trees_small_6h_thr0.3/entry_signals.json) |  |  | 2026-12-16 | 2KB | `c2347f53` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_hist_gradient_boosting_3h_thr0.05/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_hist_gradient_boosting_3h_thr0.05/entry_signals.json) |  |  | 2026-12-16 | 2KB | `c49ec7e9` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_hist_gradient_boosting_3h_thr0.1/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_hist_gradient_boosting_3h_thr0.1/entry_signals.json) |  |  | 2026-12-16 | 2KB | `05daeb47` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_hist_gradient_boosting_3h_thr0.2/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_hist_gradient_boosting_3h_thr0.2/entry_signals.json) |  |  | 2026-12-16 | 2KB | `b7be00a1` |
| [ML/reports/mt5_execution_loop/batch/time_plus_atr_hist_gradient_boosting_3h_thr0.3/entry_signals.json](../ML/reports/mt5_execution_loop/batch/time_plus_atr_hist_gradient_boosting_3h_thr0.3/entry_signals.json) |  |  | 2026-12-16 | 2KB | `1de4c8bf` |
| [ML/reports/mt5_execution_loop/batch_selection_contract.json](../ML/reports/mt5_execution_loop/batch_selection_contract.json) |  |  | 2026-12-16 | 1KB | `69734050` |
| [ML/reports/mt5_execution_loop/diagnostics/error_inventory.json](../ML/reports/mt5_execution_loop/diagnostics/error_inventory.json) |  |  | 2026-12-16 | 13KB | `66a1b685` |
| [ML/reports/mt5_execution_loop/diagnostics/error_summary.json](../ML/reports/mt5_execution_loop/diagnostics/error_summary.json) |  |  | 2026-12-16 | 8KB | `db49f233` |
| [ML/reports/mt5_execution_loop/diagnostics/event_anomaly_summary.json](../ML/reports/mt5_execution_loop/diagnostics/event_anomaly_summary.json) |  |  | 2026-12-16 | 25KB | `71a74278` |
| [ML/reports/mt5_execution_loop/diagnostics/fill_rate_diagnostics.json](../ML/reports/mt5_execution_loop/diagnostics/fill_rate_diagnostics.json) |  |  | 2026-12-16 | 1KB | `8e13785f` |
| [ML/reports/mt5_execution_loop/diagnostics/position_ordinal_pnl.json](../ML/reports/mt5_execution_loop/diagnostics/position_ordinal_pnl.json) |  |  | 2026-12-16 | 30KB | `844120f5` |
| [ML/reports/mt5_execution_loop/diagnostics/post_batch_diagnostics.json](../ML/reports/mt5_execution_loop/diagnostics/post_batch_diagnostics.json) |  |  | 2026-12-16 | 59KB | `a78b95cb` |
| [ML/reports/mt5_execution_loop/diagnostics/signal_timing_check.json](../ML/reports/mt5_execution_loop/diagnostics/signal_timing_check.json) |  |  | 2026-12-16 | 3KB | `16a95791` |
| [ML/reports/mt5_execution_loop/manual_run_manifest_template.json](../ML/reports/mt5_execution_loop/manual_run_manifest_template.json) |  |  | 2026-12-16 | 714B | `5a2309af` |
| [ML/reports/mt5_execution_loop/mt5_entry_signals_20260730_entry_quality_filter.json](../ML/reports/mt5_execution_loop/mt5_entry_signals_20260730_entry_quality_filter.json) |  |  | 2026-12-16 | 1KB | `3d88d62b` |
| [ML/reports/mt5_execution_loop/mt5_entry_source_20260730_entry_quality_filter.json](../ML/reports/mt5_execution_loop/mt5_entry_source_20260730_entry_quality_filter.json) |  |  | 2026-12-16 | 732B | `9285f6a5` |
| [ML/reports/mt5_execution_loop/mt5_environment_manifest.json](../ML/reports/mt5_execution_loop/mt5_environment_manifest.json) |  |  | 2026-12-16 | 1KB | `3fb2e96e` |
| [ML/reports/mt5_execution_loop/mt5_execution_metrics_20260730_entry_quality_filter.json](../ML/reports/mt5_execution_loop/mt5_execution_metrics_20260730_entry_quality_filter.json) |  |  | 2026-12-16 | 648B | `a4462ed5` |
| [ML/reports/mt5_execution_loop/mt5_execution_metrics_20260731_tx_lifecycle.json](../ML/reports/mt5_execution_loop/mt5_execution_metrics_20260731_tx_lifecycle.json) |  |  | 2026-12-16 | 902B | `387cf50e` |
| [ML/reports/mt5_execution_loop/mt5_nero_parity_manifest.json](../ML/reports/mt5_execution_loop/mt5_nero_parity_manifest.json) |  |  | 2026-12-16 | 704B | `54270838` |
| [ML/reports/mt5_execution_loop/mt5_single_rule_run_manifest_20260730_entry_quality_filter.json](../ML/reports/mt5_execution_loop/mt5_single_rule_run_manifest_20260730_entry_quality_filter.json) |  |  | 2026-12-16 | 2KB | `913a972f` |
| [ML/reports/mt5_execution_loop/mt5_tx_lifecycle_run_manifest_20260731.json](../ML/reports/mt5_execution_loop/mt5_tx_lifecycle_run_manifest_20260731.json) |  |  | 2026-12-16 | 4KB | `dd3efb21` |
| [ML/reports/mt5_nero_parity/mt5_nero_parity_manifest.json](../ML/reports/mt5_nero_parity/mt5_nero_parity_manifest.json) |  |  | 2026-12-16 | 1KB | `efd3bffc` |
| [ML/reports/mt5_nero_parity/nero_parity_by_time.json](../ML/reports/mt5_nero_parity/nero_parity_by_time.json) |  |  | 2026-12-16 | 655B | `67aeccb6` |
| [ML/reports/mt5_nero_parity/nero_parity_comparison.json](../ML/reports/mt5_nero_parity/nero_parity_comparison.json) |  |  | 2026-12-16 | 3KB | `115a6b1f` |
| [ML/reports/mt5_nero_parity/nero_parity_comparison_v2.json](../ML/reports/mt5_nero_parity/nero_parity_comparison_v2.json) |  |  | 2026-12-16 | 3KB | `f18f908e` |
| [ML/reports/n_boost_result.json](../ML/reports/n_boost_result.json) |  |  | 2026-12-16 | 1KB | `9248dae1` |
| [ML/reports/next_open_entry_updn_foundation.json](../ML/reports/next_open_entry_updn_foundation.json) |  |  | 2026-12-16 | 22KB | `5e26459c` |
| [ML/reports/optuna_best_params_bilstm_regression.json](../ML/reports/optuna_best_params_bilstm_regression.json) |  |  | 2026-12-16 | 496B | `b1a36a79` |
| [ML/reports/optuna_best_params_cnn1d_classification.json](../ML/reports/optuna_best_params_cnn1d_classification.json) |  |  | 2026-12-16 | 461B | `25ae2754` |
| [ML/reports/optuna_best_params_transformer_regression_updn.json](../ML/reports/optuna_best_params_transformer_regression_updn.json) |  |  | 2026-12-16 | 539B | `5a6d031a` |
| [ML/reports/optuna_study_bilstm_regression_20260311_223415.json](../ML/reports/optuna_study_bilstm_regression_20260311_223415.json) |  |  | 2026-12-16 | 1KB | `f908cbce` |
| [ML/reports/optuna_study_bilstm_regression_20260312_003636.json](../ML/reports/optuna_study_bilstm_regression_20260312_003636.json) |  |  | 2026-12-16 | 31KB | `8318dd5a` |
| [ML/reports/optuna_study_bilstm_regression_20260312_105613.json](../ML/reports/optuna_study_bilstm_regression_20260312_105613.json) |  |  | 2026-12-16 | 18KB | `9860a4c5` |
| [ML/reports/optuna_study_bilstm_regression_20260312_112811.json](../ML/reports/optuna_study_bilstm_regression_20260312_112811.json) |  |  | 2026-12-16 | 18KB | `535d2951` |
| [ML/reports/optuna_study_bilstm_regression_20260316_102024.json](../ML/reports/optuna_study_bilstm_regression_20260316_102024.json) |  |  | 2026-12-16 | 31KB | `ef829e93` |
| [ML/reports/optuna_study_cnn1d_classification_20260226_134119.json](../ML/reports/optuna_study_cnn1d_classification_20260226_134119.json) |  |  | 2026-12-16 | 29KB | `a53f62cd` |
| [ML/reports/optuna_study_cnn1d_classification_20260227_231828.json](../ML/reports/optuna_study_cnn1d_classification_20260227_231828.json) |  |  | 2026-12-16 | 28KB | `f8e66057` |
| [ML/reports/optuna_study_cnn1d_classification_20260228_100415.json](../ML/reports/optuna_study_cnn1d_classification_20260228_100415.json) |  |  | 2026-12-16 | 29KB | `c38b7403` |
| [ML/reports/optuna_study_transformer_regression_updn_20260319_172657.json](../ML/reports/optuna_study_transformer_regression_updn_20260319_172657.json) |  |  | 2026-12-16 | 33KB | `2c98a9f9` |
| [ML/reports/oracle_fractal_stop_fav.json](../ML/reports/oracle_fractal_stop_fav.json) |  |  | 2026-12-16 | 57KB | `38a0f5b5` |
| [ML/reports/outcome_target_validation_benchmark.md](../ML/reports/outcome_target_validation_benchmark.md) |  |  | 2026-12-16 | 763B | `9104e652` |
| [ML/reports/pf_uplift_discovery/baseline_numbers.json](../ML/reports/pf_uplift_discovery/baseline_numbers.json) |  |  | 2026-12-16 | 2KB | `4519e3fe` |
| [ML/reports/pf_uplift_discovery/hypotheses_longlist.md](../ML/reports/pf_uplift_discovery/hypotheses_longlist.md) |  |  | 2026-12-16 | 8KB | `61fcd585` |
| [ML/reports/pf_uplift_discovery/probe_f_interval_width_le_q50.json](../ML/reports/pf_uplift_discovery/probe_f_interval_width_le_q50.json) |  |  | 2026-12-16 | 602B | `d5ab62dc` |
| [ML/reports/pf_uplift_discovery/probe_f_pred_adv12_le_Q75.json](../ML/reports/pf_uplift_discovery/probe_f_pred_adv12_le_Q75.json) |  |  | 2026-12-16 | 536B | `afb475b6` |
| [ML/reports/pf_uplift_discovery/probe_r_NY_session_exclusion.json](../ML/reports/pf_uplift_discovery/probe_r_NY_session_exclusion.json) |  |  | 2026-12-16 | 655B | `1db83311` |
| [ML/reports/pf_uplift_discovery/probe_r_vol_q1_exclusion.json](../ML/reports/pf_uplift_discovery/probe_r_vol_q1_exclusion.json) |  |  | 2026-12-16 | 665B | `8da7e815` |
| [ML/reports/pf_uplift_discovery/probe_r_vol_q4_exclusion.json](../ML/reports/pf_uplift_discovery/probe_r_vol_q4_exclusion.json) |  |  | 2026-12-16 | 623B | `866da98b` |
| [ML/reports/pf_uplift_discovery/probe_s_Early_timeout_hold_b.json](../ML/reports/pf_uplift_discovery/probe_s_Early_timeout_hold_b.json) |  |  | 2026-12-16 | 614B | `2146acd5` |
| [ML/reports/pf_uplift_discovery/run_metadata.json](../ML/reports/pf_uplift_discovery/run_metadata.json) |  |  | 2026-12-16 | 552B | `2ffaa2db` |
| [ML/reports/quantile_fav_composition/intersection_diagnostic.json](../ML/reports/quantile_fav_composition/intersection_diagnostic.json) |  |  | 2026-12-16 | 270B | `8877d751` |
| [ML/reports/quantile_fav_composition/n_boost_composition.json](../ML/reports/quantile_fav_composition/n_boost_composition.json) |  |  | 2026-12-16 | 155B | `164387a5` |
| [ML/reports/quantile_fav_composition/run_metadata.json](../ML/reports/quantile_fav_composition/run_metadata.json) |  |  | 2026-12-16 | 4KB | `5b7712c6` |
| [ML/reports/quantile_fav_composition/test_metrics.json](../ML/reports/quantile_fav_composition/test_metrics.json) |  |  | 2026-12-16 | 1KB | `86714f9b` |
| [ML/reports/quantile_fav_composition/updn_active_source/metadata.json](../ML/reports/quantile_fav_composition/updn_active_source/metadata.json) |  |  | 2026-12-16 | 375B | `5af3de93` |
| [ML/reports/quantile_fav_composition/validation_metrics.json](../ML/reports/quantile_fav_composition/validation_metrics.json) |  |  | 2026-12-16 | 1KB | `7583bfeb` |
| [ML/reports/quantile_forward_validation/run_metadata.json](../ML/reports/quantile_forward_validation/run_metadata.json) |  |  | 2026-12-16 | 554B | `eeb46771` |
| [ML/reports/quantile_forward_validation/summary.json](../ML/reports/quantile_forward_validation/summary.json) |  |  | 2026-12-16 | 440B | `f208a93b` |
| [ML/reports/quantile_relaxed_composition/selected_baseline.json](../ML/reports/quantile_relaxed_composition/selected_baseline.json) |  |  | 2026-12-16 | 118B | `3c6efae0` |
| [ML/reports/regression_updn_already_moved_audit.json](../ML/reports/regression_updn_already_moved_audit.json) |  |  | 2026-12-16 | 42KB | `e27d1415` |
| [ML/reports/reproducibility_report_12H.md](../ML/reports/reproducibility_report_12H.md) |  |  | 2026-12-16 | 1KB | `c9af48ba` |
| [ML/reports/rf_gridsearch.json](../ML/reports/rf_gridsearch.json) |  |  | 2026-12-16 | 1KB | `66d3935f` |
| [ML/reports/signal_export_parity/original_plus_path_20260420/summary.json](../ML/reports/signal_export_parity/original_plus_path_20260420/summary.json) |  |  | 2026-12-16 | 3KB | `b17fa136` |
| [ML/reports/signal_export_parity/original_plus_path_20260420/summary.md](../ML/reports/signal_export_parity/original_plus_path_20260420/summary.md) |  |  | 2026-12-16 | 1KB | `aa632197` |
| [ML/reports/stage3_1_profiles.json](../ML/reports/stage3_1_profiles.json) |  |  | 2026-12-16 | 41KB | `0d1523da` |
| [ML/reports/stage3_profiles.json](../ML/reports/stage3_profiles.json) |  |  | 2026-12-16 | 23KB | `397bda74` |
| [ML/reports/stage4_1.json](../ML/reports/stage4_1.json) |  |  | 2026-12-16 | 6KB | `81f4f4f1` |
| [ML/reports/stage4_2_diagnostic.json](../ML/reports/stage4_2_diagnostic.json) |  |  | 2026-12-16 | 1KB | `ed511aae` |
| [ML/reports/stage4_3_diagnostics.json](../ML/reports/stage4_3_diagnostics.json) |  |  | 2026-12-16 | 50KB | `65448869` |
| [ML/reports/stage4_4_micro_check.json](../ML/reports/stage4_4_micro_check.json) |  |  | 2026-12-16 | 15KB | `e0850d4e` |
| [ML/reports/stage4_5_exit_mechanics.json](../ML/reports/stage4_5_exit_mechanics.json) |  |  | 2026-12-16 | 4KB | `a8de34ca` |
| [ML/reports/stage4_6_clean_cycle.json](../ML/reports/stage4_6_clean_cycle.json) |  |  | 2026-12-16 | 3KB | `a1d1598c` |
| [ML/reports/stage4_gap_diagnostics.json](../ML/reports/stage4_gap_diagnostics.json) |  |  | 2026-12-16 | 3KB | `930b5cab` |
| [ML/reports/stage4_improvements.json](../ML/reports/stage4_improvements.json) |  |  | 2026-12-16 | 4KB | `1ac61b5e` |
| [ML/reports/stage4_trade.json](../ML/reports/stage4_trade.json) |  |  | 2026-12-16 | 11KB | `090781cd` |
| [ML/reports/stage4_trade_geom.json](../ML/reports/stage4_trade_geom.json) |  |  | 2026-12-16 | 11KB | `b48673bf` |
| [ML/reports/stage5_0d_diagnostic_screening.json](../ML/reports/stage5_0d_diagnostic_screening.json) |  |  | 2026-12-16 | 36KB | `53265c38` |
| [ML/reports/stage5_prep_diagnostics.json](../ML/reports/stage5_prep_diagnostics.json) |  |  | 2026-12-16 | 4KB | `50fdcdd1` |
| [ML/reports/stage5_transformer_breach.json](../ML/reports/stage5_transformer_breach.json) |  |  | 2026-12-16 | 32KB | `3d15c106` |
| [ML/reports/stage6_2_range_w1_postmortem.json](../ML/reports/stage6_2_range_w1_postmortem.json) |  |  | 2026-12-16 | 7KB | `30a164cf` |
| [ML/reports/system_correlation_portfolio/manifest_xauusd_systems.json](../ML/reports/system_correlation_portfolio/manifest_xauusd_systems.json) |  |  | 2026-12-16 | 2KB | `a2d1b9ae` |
| [ML/reports/system_correlation_portfolio/xauusd_system_correlation/run_metadata.json](../ML/reports/system_correlation_portfolio/xauusd_system_correlation/run_metadata.json) |  |  | 2026-12-16 | 160B | `295db8d3` |
| [ML/reports/system_correlation_portfolio/xauusd_system_correlation/summary.json](../ML/reports/system_correlation_portfolio/xauusd_system_correlation/summary.json) |  |  | 2026-12-16 | 8KB | `6f06d60e` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq100/benchmark/final_verdict.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq100/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq100/summary.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq100/summary.json) |  |  | 2026-12-16 | 13KB | `18845574` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq20/benchmark/final_verdict.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq20/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq20/summary.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq20/summary.json) |  |  | 2026-12-16 | 13KB | `45f40666` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq50/summary.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_geometry_path_seq50/summary.json) |  |  | 2026-12-16 | 13KB | `5ace345e` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq100/benchmark/final_verdict.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq100/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq100/summary.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq100/summary.json) |  |  | 2026-12-16 | 13KB | `67c7c6b4` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq20/benchmark/final_verdict.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq20/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq20/summary.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq20/summary.json) |  |  | 2026-12-16 | 13KB | `9d6d29f3` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq50/summary.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_path_seq50/summary.json) |  |  | 2026-12-16 | 13KB | `066a4de4` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq100/benchmark/final_verdict.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq100/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq100/summary.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq100/summary.json) |  |  | 2026-12-16 | 13KB | `8033d24e` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq20/benchmark/final_verdict.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq20/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq20/summary.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq20/summary.json) |  |  | 2026-12-16 | 13KB | `66813a54` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq50/summary.json](../ML/reports/take_skip_lib_pic_feature_matrix/baseline_clean_seq50/summary.json) |  |  | 2026-12-16 | 13KB | `9e9f484e` |
| [ML/reports/take_skip_lib_pic_feature_matrix/manifest.json](../ML/reports/take_skip_lib_pic_feature_matrix/manifest.json) |  |  | 2026-12-16 | 136KB | `f5ddd710` |
| [ML/reports/take_skip_lib_pic_selection/final_verdict.json](../ML/reports/take_skip_lib_pic_selection/final_verdict.json) |  |  | 2026-12-16 | 5KB | `d5323101` |
| [ML/reports/take_skip_live_safe_baseline/live_safe_baseline_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_live_safe_baseline/live_safe_baseline_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_live_safe_baseline/live_safe_baseline_seq50/summary.json](../ML/reports/take_skip_live_safe_baseline/live_safe_baseline_seq50/summary.json) |  |  | 2026-12-16 | 11KB | `230648aa` |
| [ML/reports/take_skip_live_safe_baseline/manifest.json](../ML/reports/take_skip_live_safe_baseline/manifest.json) |  |  | 2026-12-16 | 13KB | `b69fcca8` |
| [ML/reports/take_skip_live_safe_geometry/live_safe_geometry_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_live_safe_geometry/live_safe_geometry_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_live_safe_geometry/live_safe_geometry_seq50/summary.json](../ML/reports/take_skip_live_safe_geometry/live_safe_geometry_seq50/summary.json) |  |  | 2026-12-16 | 13KB | `a256cdf5` |
| [ML/reports/take_skip_live_safe_geometry/manifest.json](../ML/reports/take_skip_live_safe_geometry/manifest.json) |  |  | 2026-12-16 | 15KB | `166e9b6b` |
| [ML/reports/take_skip_live_safe_path/live_safe_path_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_live_safe_path/live_safe_path_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_live_safe_path/live_safe_path_seq50/summary.json](../ML/reports/take_skip_live_safe_path/live_safe_path_seq50/summary.json) |  |  | 2026-12-16 | 12KB | `ca389d9e` |
| [ML/reports/take_skip_live_safe_path/manifest.json](../ML/reports/take_skip_live_safe_path/manifest.json) |  |  | 2026-12-16 | 14KB | `3e2117d0` |
| [ML/reports/take_skip_mt4_trailing_sequential/summary.json](../ML/reports/take_skip_mt4_trailing_sequential/summary.json) |  |  | 2026-12-16 | 6KB | `80ed09d0` |
| [ML/reports/take_skip_original_contour_feature_matrix/manifest.json](../ML/reports/take_skip_original_contour_feature_matrix/manifest.json) |  |  | 2026-12-16 | 141KB | `16fd569e` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq100/benchmark/final_verdict.json](../ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq100/benchmark/final_verdict.json) |  |  | 2026-12-16 | 947B | `80f24abc` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq100/summary.json](../ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq100/summary.json) |  |  | 2026-12-16 | 14KB | `9dc199bf` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq20/benchmark/final_verdict.json](../ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq20/benchmark/final_verdict.json) |  |  | 2026-12-16 | 942B | `d3601dcb` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq20/summary.json](../ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq20/summary.json) |  |  | 2026-12-16 | 14KB | `9d268fe8` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 940B | `d803eebc` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq50/summary.json](../ML/reports/take_skip_original_contour_feature_matrix/original_baseline_seq50/summary.json) |  |  | 2026-12-16 | 14KB | `633b3988` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq100/benchmark/final_verdict.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq100/benchmark/final_verdict.json) |  |  | 2026-12-16 | 995B | `ab51ed64` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq100/summary.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq100/summary.json) |  |  | 2026-12-16 | 13KB | `5a9a3e85` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq20/benchmark/final_verdict.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq20/benchmark/final_verdict.json) |  |  | 2026-12-16 | 985B | `4b87cdfa` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq20/summary.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq20/summary.json) |  |  | 2026-12-16 | 15KB | `dde6609b` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 990B | `6ed19a6a` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq50/summary.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_geometry_path_seq50/summary.json) |  |  | 2026-12-16 | 11KB | `c198bea1` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq100/benchmark/final_verdict.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq100/benchmark/final_verdict.json) |  |  | 2026-12-16 | 995B | `9f7ffd5d` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq100/summary.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq100/summary.json) |  |  | 2026-12-16 | 13KB | `d6217569` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq20/benchmark/final_verdict.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq20/benchmark/final_verdict.json) |  |  | 2026-12-16 | 1009B | `7348dd7a` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq20/summary.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq20/summary.json) |  |  | 2026-12-16 | 15KB | `b649eff8` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 1002B | `a27dd761` |
| [ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq50/summary.json](../ML/reports/take_skip_original_contour_feature_matrix/original_plus_path_seq50/summary.json) |  |  | 2026-12-16 | 15KB | `cab95008` |
| [ML/reports/take_skip_original_contour_feature_matrix_control/manifest.json](../ML/reports/take_skip_original_contour_feature_matrix_control/manifest.json) |  |  | 2026-12-16 | 16KB | `7f73680d` |
| [ML/reports/take_skip_original_contour_feature_matrix_control/original_baseline_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_original_contour_feature_matrix_control/original_baseline_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 949B | `3089f610` |
| [ML/reports/take_skip_original_contour_feature_matrix_control/original_baseline_seq50/summary.json](../ML/reports/take_skip_original_contour_feature_matrix_control/original_baseline_seq50/summary.json) |  |  | 2026-12-16 | 14KB | `d54f4bea` |
| [ML/reports/take_skip_trailing_stop_matrix/manifest.json](../ML/reports/take_skip_trailing_stop_matrix/manifest.json) |  |  | 2026-12-16 | 10KB | `a62ab304` |
| [ML/reports/take_skip_trailing_stop_matrix/transformer_seq100/benchmark/final_verdict.json](../ML/reports/take_skip_trailing_stop_matrix/transformer_seq100/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_trailing_stop_matrix/transformer_seq100/evaluate_test_take_skip_trailing_stop_v1.md](../ML/reports/take_skip_trailing_stop_matrix/transformer_seq100/evaluate_test_take_skip_trailing_stop_v1.md) |  |  | 2026-12-16 | 274B | `057fadd1` |
| [ML/reports/take_skip_trailing_stop_matrix/transformer_seq100/summary.json](../ML/reports/take_skip_trailing_stop_matrix/transformer_seq100/summary.json) |  |  | 2026-12-16 | 3KB | `cae85b28` |
| [ML/reports/take_skip_trailing_stop_matrix/transformer_seq20/benchmark/final_verdict.json](../ML/reports/take_skip_trailing_stop_matrix/transformer_seq20/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_trailing_stop_matrix/transformer_seq20/evaluate_test_take_skip_trailing_stop_v1.md](../ML/reports/take_skip_trailing_stop_matrix/transformer_seq20/evaluate_test_take_skip_trailing_stop_v1.md) |  |  | 2026-12-16 | 274B | `352dd6b3` |
| [ML/reports/take_skip_trailing_stop_matrix/transformer_seq20/summary.json](../ML/reports/take_skip_trailing_stop_matrix/transformer_seq20/summary.json) |  |  | 2026-12-16 | 2KB | `d8a968e2` |
| [ML/reports/take_skip_trailing_stop_matrix/transformer_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_trailing_stop_matrix/transformer_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_trailing_stop_matrix/transformer_seq50/evaluate_test_take_skip_trailing_stop_v1.md](../ML/reports/take_skip_trailing_stop_matrix/transformer_seq50/evaluate_test_take_skip_trailing_stop_v1.md) |  |  | 2026-12-16 | 274B | `352dd6b3` |
| [ML/reports/take_skip_trailing_stop_matrix/transformer_seq50/summary.json](../ML/reports/take_skip_trailing_stop_matrix/transformer_seq50/summary.json) |  |  | 2026-12-16 | 3KB | `1ccb35bf` |
| [ML/reports/take_skip_trailing_stop_matrix_smoke/manifest.json](../ML/reports/take_skip_trailing_stop_matrix_smoke/manifest.json) |  |  | 2026-12-16 | 2KB | `06beab4e` |
| [ML/reports/take_skip_trailing_stop_matrix_smoke/transformer_seq20/benchmark/final_verdict.json](../ML/reports/take_skip_trailing_stop_matrix_smoke/transformer_seq20/benchmark/final_verdict.json) |  |  | 2026-12-16 | 77B | `187c03e9` |
| [ML/reports/take_skip_trailing_stop_matrix_smoke/transformer_seq20/evaluate_test_take_skip_trailing_stop_v1.md](../ML/reports/take_skip_trailing_stop_matrix_smoke/transformer_seq20/evaluate_test_take_skip_trailing_stop_v1.md) |  |  | 2026-12-16 | 274B | `9ac140c5` |
| [ML/reports/take_skip_trailing_stop_matrix_smoke/transformer_seq20/summary.json](../ML/reports/take_skip_trailing_stop_matrix_smoke/transformer_seq20/summary.json) |  |  | 2026-12-16 | 2KB | `1b967591` |
| [ML/reports/take_skip_trailing_stop_v2_followup/seq50/followup_summary.json](../ML/reports/take_skip_trailing_stop_v2_followup/seq50/followup_summary.json) |  |  | 2026-12-16 | 3KB | `c5aa0bfc` |
| [ML/reports/take_skip_trailing_stop_v2_frequency_selected_rule.json](../ML/reports/take_skip_trailing_stop_v2_frequency_selected_rule.json) |  |  | 2026-12-16 | 723B | `071ea894` |
| [ML/reports/take_skip_trailing_stop_v2_matrix/manifest.json](../ML/reports/take_skip_trailing_stop_v2_matrix/manifest.json) |  |  | 2026-12-16 | 16KB | `5a4d337a` |
| [ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq100/benchmark/final_verdict.json](../ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq100/benchmark/final_verdict.json) |  |  | 2026-12-16 | 964B | `04c514f5` |
| [ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq100/evaluate_test_take_skip_trailing_stop_v2.md](../ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq100/evaluate_test_take_skip_trailing_stop_v2.md) |  |  | 2026-12-16 | 277B | `20c0004a` |
| [ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq100/summary.json](../ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq100/summary.json) |  |  | 2026-12-16 | 4KB | `14a5e536` |
| [ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq20/benchmark/final_verdict.json](../ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq20/benchmark/final_verdict.json) |  |  | 2026-12-16 | 963B | `1aafa9e6` |
| [ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq20/evaluate_test_take_skip_trailing_stop_v2.md](../ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq20/evaluate_test_take_skip_trailing_stop_v2.md) |  |  | 2026-12-16 | 277B | `4af22546` |
| [ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq20/summary.json](../ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq20/summary.json) |  |  | 2026-12-16 | 4KB | `6bd39710` |
| [ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq50/benchmark/final_verdict.json](../ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq50/benchmark/final_verdict.json) |  |  | 2026-12-16 | 962B | `f4370930` |
| [ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq50/evaluate_test_take_skip_trailing_stop_v2.md](../ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq50/evaluate_test_take_skip_trailing_stop_v2.md) |  |  | 2026-12-16 | 277B | `ab926937` |
| [ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq50/summary.json](../ML/reports/take_skip_trailing_stop_v2_matrix/transformer_seq50/summary.json) |  |  | 2026-12-16 | 4KB | `416def03` |
| [ML/reports/take_skip_trailing_stop_v2_original_plus_path_selected_rule.json](../ML/reports/take_skip_trailing_stop_v2_original_plus_path_selected_rule.json) |  |  | 2026-12-16 | 1KB | `297c1f74` |
| [ML/reports/take_skip_trailing_stop_v2_quality_selected_rule.json](../ML/reports/take_skip_trailing_stop_v2_quality_selected_rule.json) |  |  | 2026-12-16 | 903B | `3d56d55f` |
| [ML/reports/tb_direction_signal.json](../ML/reports/tb_direction_signal.json) |  |  | 2026-12-16 | 16KB | `69d12535` |
| [ML/reports/tb_mt4_verdict/test_summary.json](../ML/reports/tb_mt4_verdict/test_summary.json) |  |  | 2026-12-16 | 172B | `6ea3e9d3` |
| [ML/reports/tb_mt4_verdict/validation_summary.json](../ML/reports/tb_mt4_verdict/validation_summary.json) |  |  | 2026-12-16 | 167B | `cc2e7d34` |
| [ML/reports/tb_selected_rule.json](../ML/reports/tb_selected_rule.json) |  |  | 2026-12-16 | 279B | `3329dfb8` |
| [ML/reports/telemetry_frequency_v1/calibration/selected_rule.json](../ML/reports/telemetry_frequency_v1/calibration/selected_rule.json) |  |  | 2026-12-16 | 439B | `50ecae6a` |
| [ML/reports/telemetry_frequency_v1/calibration/summary.json](../ML/reports/telemetry_frequency_v1/calibration/summary.json) |  |  | 2026-12-16 | 701B | `4b48b3ec` |
| [ML/reports/telemetry_frequency_v1/calibration/summary.md](../ML/reports/telemetry_frequency_v1/calibration/summary.md) |  |  | 2026-12-16 | 442B | `753c04fc` |
| [ML/reports/telemetry_frequency_v1/export_metadata.json](../ML/reports/telemetry_frequency_v1/export_metadata.json) |  |  | 2026-12-16 | 732B | `a0ea9250` |
| [ML/reports/telemetry_frequency_v1/export_metadata_highfreq500.json](../ML/reports/telemetry_frequency_v1/export_metadata_highfreq500.json) |  |  | 2026-12-16 | 757B | `42ee18bd` |
| [ML/reports/telemetry_frequency_v1/export_parity/summary.json](../ML/reports/telemetry_frequency_v1/export_parity/summary.json) |  |  | 2026-12-16 | 1KB | `6e320726` |
| [ML/reports/telemetry_frequency_v1/export_parity/summary.md](../ML/reports/telemetry_frequency_v1/export_parity/summary.md) |  |  | 2026-12-16 | 322B | `230e6422` |
| [ML/reports/telemetry_frequency_v1/highfreq500_export_parity/summary.json](../ML/reports/telemetry_frequency_v1/highfreq500_export_parity/summary.json) |  |  | 2026-12-16 | 776B | `ec66e9e2` |
| [ML/reports/telemetry_frequency_v1/highfreq500_export_parity/summary.md](../ML/reports/telemetry_frequency_v1/highfreq500_export_parity/summary.md) |  |  | 2026-12-16 | 335B | `5a667646` |
| [ML/reports/telemetry_frequency_v1/highfreq500_tester_export_parity/summary.json](../ML/reports/telemetry_frequency_v1/highfreq500_tester_export_parity/summary.json) |  |  | 2026-12-16 | 724B | `200359b5` |
| [ML/reports/telemetry_frequency_v1/highfreq500_tester_export_parity/summary.md](../ML/reports/telemetry_frequency_v1/highfreq500_tester_export_parity/summary.md) |  |  | 2026-12-16 | 336B | `3647c03e` |
| [ML/reports/telemetry_frequency_v1/highfreq500_tester_log_parity/summary.json](../ML/reports/telemetry_frequency_v1/highfreq500_tester_log_parity/summary.json) |  |  | 2026-12-16 | 1KB | `f61e6e6c` |
| [ML/reports/telemetry_frequency_v1/highfreq500_tester_log_parity/summary.md](../ML/reports/telemetry_frequency_v1/highfreq500_tester_log_parity/summary.md) |  |  | 2026-12-16 | 798B | `398dcef2` |
| [ML/reports/telemetry_frequency_v1/tester_export_metadata_highfreq500.json](../ML/reports/telemetry_frequency_v1/tester_export_metadata_highfreq500.json) |  |  | 2026-12-16 | 704B | `8f423454` |
| [ML/reports/telemetry_frequency_v1/tester_export_parity/summary.json](../ML/reports/telemetry_frequency_v1/tester_export_parity/summary.json) |  |  | 2026-12-16 | 2KB | `027ea74c` |
| [ML/reports/telemetry_frequency_v1/tester_export_parity/summary.md](../ML/reports/telemetry_frequency_v1/tester_export_parity/summary.md) |  |  | 2026-12-16 | 775B | `fb0a81e5` |
| [ML/reports/telemetry_frequency_v1/tester_reconciliation/summary.json](../ML/reports/telemetry_frequency_v1/tester_reconciliation/summary.json) |  |  | 2026-12-16 | 966B | `192c5dc2` |
| [ML/reports/telemetry_frequency_v1/tester_reconciliation/summary.md](../ML/reports/telemetry_frequency_v1/tester_reconciliation/summary.md) |  |  | 2026-12-16 | 235B | `b9da1e09` |
| [ML/reports/telemetry_frequency_v1/tester_reconciliation_2025/summary.json](../ML/reports/telemetry_frequency_v1/tester_reconciliation_2025/summary.json) |  |  | 2026-12-16 | 969B | `251ec6c8` |
| [ML/reports/telemetry_frequency_v1/tester_reconciliation_2025/summary.md](../ML/reports/telemetry_frequency_v1/tester_reconciliation_2025/summary.md) |  |  | 2026-12-16 | 238B | `57278fb0` |
| [ML/reports/telemetry_frequency_v1/tester_reconciliation_highfreq500_2025/summary.json](../ML/reports/telemetry_frequency_v1/tester_reconciliation_highfreq500_2025/summary.json) |  |  | 2026-12-16 | 955B | `de7e96bf` |
| [ML/reports/telemetry_frequency_v1/tester_reconciliation_highfreq500_2025/summary.md](../ML/reports/telemetry_frequency_v1/tester_reconciliation_highfreq500_2025/summary.md) |  |  | 2026-12-16 | 252B | `a406faba` |
| [ML/reports/telemetry_frequency_v1/tester_reconciliation_highfreq500_2025_final/summary.json](../ML/reports/telemetry_frequency_v1/tester_reconciliation_highfreq500_2025_final/summary.json) |  |  | 2026-12-16 | 219B | `1c49a028` |
| [ML/reports/telemetry_frequency_v1/tester_reconciliation_highfreq500_2025_final/summary.md](../ML/reports/telemetry_frequency_v1/tester_reconciliation_highfreq500_2025_final/summary.md) |  |  | 2026-12-16 | 244B | `56b6829e` |
| [ML/reports/threshold_analysis_12H.md](../ML/reports/threshold_analysis_12H.md) |  |  | 2026-12-16 | 2KB | `2eba7e9d` |
| [ML/reports/threshold_analysis_24H.md](../ML/reports/threshold_analysis_24H.md) |  |  | 2026-12-16 | 2KB | `b6b5b9d3` |
| [ML/reports/threshold_analysis_48H.md](../ML/reports/threshold_analysis_48H.md) |  |  | 2026-12-16 | 2KB | `9f692fd3` |
| [ML/reports/threshold_analysis_tb.md](../ML/reports/threshold_analysis_tb.md) |  |  | 2026-12-16 | 975B | `d501c624` |
| [ML/reports/time_only_robustness_audit.json](../ML/reports/time_only_robustness_audit.json) |  |  | 2026-12-16 | 7KB | `b82c0866` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq100/benchmark_v2/final_verdict.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq100/benchmark_v2/final_verdict.json) |  |  | 2026-12-16 | 1KB | `4210c896` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq100/benchmark_v2/run_metadata.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq100/benchmark_v2/run_metadata.json) |  |  | 2026-12-16 | 349B | `36a6a110` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq100/benchmark_v2/selected_candidate.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq100/benchmark_v2/selected_candidate.json) |  |  | 2026-12-16 | 498B | `47947c94` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq100/evaluate_test_entry_path_v1.md](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq100/evaluate_test_entry_path_v1.md) |  |  | 2026-12-16 | 1KB | `92fbb96a` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq100/summary.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq100/summary.json) |  |  | 2026-12-16 | 9KB | `c0697157` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq20/benchmark_v2/final_verdict.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq20/benchmark_v2/final_verdict.json) |  |  | 2026-12-16 | 1KB | `aae66f9e` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq20/benchmark_v2/run_metadata.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq20/benchmark_v2/run_metadata.json) |  |  | 2026-12-16 | 347B | `c94aaebb` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq20/benchmark_v2/selected_candidate.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq20/benchmark_v2/selected_candidate.json) |  |  | 2026-12-16 | 476B | `f8499cc8` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq20/evaluate_test_entry_path_v1.md](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq20/evaluate_test_entry_path_v1.md) |  |  | 2026-12-16 | 1KB | `6afa1767` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq20/summary.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq20/summary.json) |  |  | 2026-12-16 | 9KB | `cb8bd8b7` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq50/benchmark_v2/final_verdict.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq50/benchmark_v2/final_verdict.json) |  |  | 2026-12-16 | 1KB | `23ded61c` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq50/benchmark_v2/run_metadata.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq50/benchmark_v2/run_metadata.json) |  |  | 2026-12-16 | 347B | `e511119f` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq50/benchmark_v2/selected_candidate.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq50/benchmark_v2/selected_candidate.json) |  |  | 2026-12-16 | 493B | `f3e78f8d` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq50/evaluate_test_entry_path_v1.md](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq50/evaluate_test_entry_path_v1.md) |  |  | 2026-12-16 | 1KB | `93b3aaca` |
| [ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq50/summary.json](../ML/reports/track_a_max_out_matrix/entry_path_dual_stream_seq50/summary.json) |  |  | 2026-12-16 | 9KB | `9611273d` |
| [ML/reports/track_a_max_out_matrix/manifest.json](../ML/reports/track_a_max_out_matrix/manifest.json) |  |  | 2026-12-16 | 63KB | `d565f9d8` |
| [ML/reports/track_a_max_out_matrix/transformer_seq100/benchmark_v2/final_verdict.json](../ML/reports/track_a_max_out_matrix/transformer_seq100/benchmark_v2/final_verdict.json) |  |  | 2026-12-16 | 1KB | `49b4b8cc` |
| [ML/reports/track_a_max_out_matrix/transformer_seq100/benchmark_v2/run_metadata.json](../ML/reports/track_a_max_out_matrix/transformer_seq100/benchmark_v2/run_metadata.json) |  |  | 2026-12-16 | 327B | `0effabc3` |
| [ML/reports/track_a_max_out_matrix/transformer_seq100/benchmark_v2/selected_candidate.json](../ML/reports/track_a_max_out_matrix/transformer_seq100/benchmark_v2/selected_candidate.json) |  |  | 2026-12-16 | 514B | `88f69647` |
| [ML/reports/track_a_max_out_matrix/transformer_seq100/evaluate_test_entry_path_v1.md](../ML/reports/track_a_max_out_matrix/transformer_seq100/evaluate_test_entry_path_v1.md) |  |  | 2026-12-16 | 1KB | `24810803` |
| [ML/reports/track_a_max_out_matrix/transformer_seq100/summary.json](../ML/reports/track_a_max_out_matrix/transformer_seq100/summary.json) |  |  | 2026-12-16 | 9KB | `6c2cbc3e` |
| [ML/reports/track_a_max_out_matrix/transformer_seq20/benchmark_v2/final_verdict.json](../ML/reports/track_a_max_out_matrix/transformer_seq20/benchmark_v2/final_verdict.json) |  |  | 2026-12-16 | 1KB | `200c62ad` |
| [ML/reports/track_a_max_out_matrix/transformer_seq20/benchmark_v2/run_metadata.json](../ML/reports/track_a_max_out_matrix/transformer_seq20/benchmark_v2/run_metadata.json) |  |  | 2026-12-16 | 325B | `5795728a` |
| [ML/reports/track_a_max_out_matrix/transformer_seq20/benchmark_v2/selected_candidate.json](../ML/reports/track_a_max_out_matrix/transformer_seq20/benchmark_v2/selected_candidate.json) |  |  | 2026-12-16 | 492B | `eb63ea67` |
| [ML/reports/track_a_max_out_matrix/transformer_seq20/evaluate_test_entry_path_v1.md](../ML/reports/track_a_max_out_matrix/transformer_seq20/evaluate_test_entry_path_v1.md) |  |  | 2026-12-16 | 1KB | `ea93c21a` |
| [ML/reports/track_a_max_out_matrix/transformer_seq20/summary.json](../ML/reports/track_a_max_out_matrix/transformer_seq20/summary.json) |  |  | 2026-12-16 | 9KB | `1aeaccaa` |
| [ML/reports/track_a_max_out_matrix/transformer_seq50/benchmark_v2/final_verdict.json](../ML/reports/track_a_max_out_matrix/transformer_seq50/benchmark_v2/final_verdict.json) |  |  | 2026-12-16 | 1KB | `84235cc8` |
| [ML/reports/track_a_max_out_matrix/transformer_seq50/benchmark_v2/run_metadata.json](../ML/reports/track_a_max_out_matrix/transformer_seq50/benchmark_v2/run_metadata.json) |  |  | 2026-12-16 | 325B | `2eee4697` |
| [ML/reports/track_a_max_out_matrix/transformer_seq50/benchmark_v2/selected_candidate.json](../ML/reports/track_a_max_out_matrix/transformer_seq50/benchmark_v2/selected_candidate.json) |  |  | 2026-12-16 | 490B | `6af015f3` |
| [ML/reports/track_a_max_out_matrix/transformer_seq50/evaluate_test_entry_path_v1.md](../ML/reports/track_a_max_out_matrix/transformer_seq50/evaluate_test_entry_path_v1.md) |  |  | 2026-12-16 | 1KB | `249b3cf5` |
| [ML/reports/track_a_max_out_matrix/transformer_seq50/summary.json](../ML/reports/track_a_max_out_matrix/transformer_seq50/summary.json) |  |  | 2026-12-16 | 9KB | `39c00532` |
| [ML/reports/track_a_max_out_matrix_deep/manifest.json](../ML/reports/track_a_max_out_matrix_deep/manifest.json) |  |  | 2026-12-16 | 25KB | `f1b2534a` |
| [ML/reports/track_a_max_out_matrix_deep/transformer_seq20/benchmark_v2/final_verdict.json](../ML/reports/track_a_max_out_matrix_deep/transformer_seq20/benchmark_v2/final_verdict.json) |  |  | 2026-12-16 | 1KB | `52d97d3c` |
| [ML/reports/track_a_max_out_matrix_deep/transformer_seq20/benchmark_v2/run_metadata.json](../ML/reports/track_a_max_out_matrix_deep/transformer_seq20/benchmark_v2/run_metadata.json) |  |  | 2026-12-16 | 335B | `035d3a21` |
| [ML/reports/track_a_max_out_matrix_deep/transformer_seq20/benchmark_v2/selected_candidate.json](../ML/reports/track_a_max_out_matrix_deep/transformer_seq20/benchmark_v2/selected_candidate.json) |  |  | 2026-12-16 | 495B | `f4b312bb` |
| [ML/reports/track_a_max_out_matrix_deep/transformer_seq20/evaluate_test_entry_path_v1.md](../ML/reports/track_a_max_out_matrix_deep/transformer_seq20/evaluate_test_entry_path_v1.md) |  |  | 2026-12-16 | 1KB | `d87b2158` |
| [ML/reports/track_a_max_out_matrix_deep/transformer_seq20/summary.json](../ML/reports/track_a_max_out_matrix_deep/transformer_seq20/summary.json) |  |  | 2026-12-16 | 11KB | `67c6488f` |
| [ML/reports/track_a_max_out_matrix_deep/transformer_seq50/benchmark_v2/final_verdict.json](../ML/reports/track_a_max_out_matrix_deep/transformer_seq50/benchmark_v2/final_verdict.json) |  |  | 2026-12-16 | 1KB | `c8010aa4` |
| [ML/reports/track_a_max_out_matrix_deep/transformer_seq50/benchmark_v2/run_metadata.json](../ML/reports/track_a_max_out_matrix_deep/transformer_seq50/benchmark_v2/run_metadata.json) |  |  | 2026-12-16 | 335B | `5ca74235` |
| [ML/reports/track_a_max_out_matrix_deep/transformer_seq50/benchmark_v2/selected_candidate.json](../ML/reports/track_a_max_out_matrix_deep/transformer_seq50/benchmark_v2/selected_candidate.json) |  |  | 2026-12-16 | 487B | `0a640325` |
| [ML/reports/track_a_max_out_matrix_deep/transformer_seq50/evaluate_test_entry_path_v1.md](../ML/reports/track_a_max_out_matrix_deep/transformer_seq50/evaluate_test_entry_path_v1.md) |  |  | 2026-12-16 | 1KB | `a6f68803` |
| [ML/reports/track_a_max_out_matrix_deep/transformer_seq50/summary.json](../ML/reports/track_a_max_out_matrix_deep/transformer_seq50/summary.json) |  |  | 2026-12-16 | 11KB | `c4f044c8` |
| [ML/reports/trail_stop_stage4.json](../ML/reports/trail_stop_stage4.json) |  |  | 2026-12-16 | 4KB | `ada42d2e` |
| [ML/reports/trailing_stop_target_matrix/manifest.json](../ML/reports/trailing_stop_target_matrix/manifest.json) |  |  | 2026-12-16 | 13KB | `eca77374` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq100/benchmark_trail_48_pnl_atr_x2/final_verdict.json](../ML/reports/trailing_stop_target_matrix/transformer_seq100/benchmark_trail_48_pnl_atr_x2/final_verdict.json) |  |  | 2026-12-16 | 119B | `8dfded7c` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq100/benchmark_trail_48_pnl_atr_x3/final_verdict.json](../ML/reports/trailing_stop_target_matrix/transformer_seq100/benchmark_trail_48_pnl_atr_x3/final_verdict.json) |  |  | 2026-12-16 | 119B | `2a316a25` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq100/benchmark_trail_48_pnl_atr_x5/final_verdict.json](../ML/reports/trailing_stop_target_matrix/transformer_seq100/benchmark_trail_48_pnl_atr_x5/final_verdict.json) |  |  | 2026-12-16 | 119B | `35422041` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq100/evaluate_test_trailing_stop_target_v1.md](../ML/reports/trailing_stop_target_matrix/transformer_seq100/evaluate_test_trailing_stop_target_v1.md) |  |  | 2026-12-16 | 304B | `087f3217` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq100/summary.json](../ML/reports/trailing_stop_target_matrix/transformer_seq100/summary.json) |  |  | 2026-12-16 | 3KB | `27fe5256` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq20/benchmark_trail_48_pnl_atr_x2/final_verdict.json](../ML/reports/trailing_stop_target_matrix/transformer_seq20/benchmark_trail_48_pnl_atr_x2/final_verdict.json) |  |  | 2026-12-16 | 119B | `8dfded7c` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq20/benchmark_trail_48_pnl_atr_x3/final_verdict.json](../ML/reports/trailing_stop_target_matrix/transformer_seq20/benchmark_trail_48_pnl_atr_x3/final_verdict.json) |  |  | 2026-12-16 | 119B | `2a316a25` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq20/benchmark_trail_48_pnl_atr_x5/final_verdict.json](../ML/reports/trailing_stop_target_matrix/transformer_seq20/benchmark_trail_48_pnl_atr_x5/final_verdict.json) |  |  | 2026-12-16 | 119B | `35422041` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq20/evaluate_test_trailing_stop_target_v1.md](../ML/reports/trailing_stop_target_matrix/transformer_seq20/evaluate_test_trailing_stop_target_v1.md) |  |  | 2026-12-16 | 304B | `82e3e008` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq20/summary.json](../ML/reports/trailing_stop_target_matrix/transformer_seq20/summary.json) |  |  | 2026-12-16 | 3KB | `15b1b065` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq50/benchmark_trail_48_pnl_atr_x2/final_verdict.json](../ML/reports/trailing_stop_target_matrix/transformer_seq50/benchmark_trail_48_pnl_atr_x2/final_verdict.json) |  |  | 2026-12-16 | 119B | `8dfded7c` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq50/benchmark_trail_48_pnl_atr_x3/final_verdict.json](../ML/reports/trailing_stop_target_matrix/transformer_seq50/benchmark_trail_48_pnl_atr_x3/final_verdict.json) |  |  | 2026-12-16 | 119B | `2a316a25` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq50/benchmark_trail_48_pnl_atr_x5/final_verdict.json](../ML/reports/trailing_stop_target_matrix/transformer_seq50/benchmark_trail_48_pnl_atr_x5/final_verdict.json) |  |  | 2026-12-16 | 119B | `35422041` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq50/evaluate_test_trailing_stop_target_v1.md](../ML/reports/trailing_stop_target_matrix/transformer_seq50/evaluate_test_trailing_stop_target_v1.md) |  |  | 2026-12-16 | 304B | `311c6d96` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq50/summary.json](../ML/reports/trailing_stop_target_matrix/transformer_seq50/summary.json) |  |  | 2026-12-16 | 3KB | `e7960f2b` |
| [ML/reports/trailing_stop_target_matrix/transformer_seq50/summary_seq50_manual.json](../ML/reports/trailing_stop_target_matrix/transformer_seq50/summary_seq50_manual.json) |  |  | 2026-12-16 | 1KB | `a654ac5f` |
| [ML/reports/trailing_stop_target_quantile/manifest.json](../ML/reports/trailing_stop_target_quantile/manifest.json) |  |  | 2026-12-16 | 3KB | `2e163aa4` |
| [ML/reports/trailing_stop_target_quantile/transformer_seq20_x3_quantile/benchmark/final_verdict.json](../ML/reports/trailing_stop_target_quantile/transformer_seq20_x3_quantile/benchmark/final_verdict.json) |  |  | 2026-12-16 | 119B | `2a316a25` |
| [ML/reports/trailing_stop_target_quantile/transformer_seq20_x3_quantile/evaluate_test_trailing_stop_target_quantile_v1.md](../ML/reports/trailing_stop_target_quantile/transformer_seq20_x3_quantile/evaluate_test_trailing_stop_target_quantile_v1.md) |  |  | 2026-12-16 | 385B | `e972ae90` |
| [ML/reports/trailing_stop_target_quantile/transformer_seq20_x3_quantile/summary.json](../ML/reports/trailing_stop_target_quantile/transformer_seq20_x3_quantile/summary.json) |  |  | 2026-12-16 | 2KB | `255c26ad` |
| [ML/reports/transformer_direction/feature_statistics.json](../ML/reports/transformer_direction/feature_statistics.json) |  |  | 2026-12-16 | 410B | `0443aada` |
| [ML/reports/transformer_direction/target_combos.json](../ML/reports/transformer_direction/target_combos.json) |  |  | 2026-12-16 | 424B | `8158d7d5` |
| [ML/reports/transformer_direction/target_statistics.json](../ML/reports/transformer_direction/target_statistics.json) |  |  | 2026-12-16 | 7KB | `6120e49f` |
| [ML/reports/transformer_direction/validation_grid_finetune.json](../ML/reports/transformer_direction/validation_grid_finetune.json) |  |  | 2026-12-16 | 1KB | `a0bc9c14` |
| [ML/reports/transformer_direction/validation_grid_frozen.json](../ML/reports/transformer_direction/validation_grid_frozen.json) |  |  | 2026-12-16 | 4KB | `2151ede9` |
| [ML/reports/walk_forward_diagnostics.json](../ML/reports/walk_forward_diagnostics.json) |  |  | 2026-12-16 | 13KB | `c49a13f3` |
| [ML/reproducibility_tests.py](../ML/reproducibility_tests.py) | Тесты детерминизма и стабильности seed | 🏁 | 2026-12-16 | 7KB | `9301d516` |
| [ML/run_entry_path_live_safe_retrain.py](../ML/run_entry_path_live_safe_retrain.py) | Multi-seed live-safe retrain | ✅ | 2026-12-16 | 8KB | `4d781bf1` |
| [ML/run_entry_path_quantile_live_safe_retrain.py](../ML/run_entry_path_quantile_live_safe_retrain.py) | Multi-seed quantile retrain | ✅ | 2026-12-16 | 13KB | `6ebfd944` |
| [ML/run_live_safe_ml_audit.py](../ML/run_live_safe_ml_audit.py) | CLI для audit inventory, feature trace, legacy replay и verdict | ✅ | 2026-12-16 | 16KB | `e8733513` |
| [ML/run_take_skip_lib_pic_feature_matrix.py](../ML/run_take_skip_lib_pic_feature_matrix.py) | Take/skip `lib_PIC` feature matrix | 🚧 | 2026-12-16 | 25KB | `68fde791` |
| [ML/run_take_skip_original_contour_feature_matrix.py](../ML/run_take_skip_original_contour_feature_matrix.py) | Original-contour feature matrix | 🚧 | 2026-12-16 | 31KB | `1d7c7b3c` |
| [ML/run_take_skip_trailing_stop_matrix.py](../ML/run_take_skip_trailing_stop_matrix.py) | Matrix runner для take/skip trailing stop | ✅ | 2026-12-16 | 7KB | `77b1587b` |
| [ML/run_take_skip_trailing_stop_v2_matrix.py](../ML/run_take_skip_trailing_stop_v2_matrix.py) | Matrix runner для take/skip v2 | ✅ | 2026-12-16 | 6KB | `2be9df55` |
| [ML/run_track_a_max_out_matrix.py](../ML/run_track_a_max_out_matrix.py) | Оркестратор bounded matrix: train → export → benchmark_v2 для Track A | ✅ | 2026-12-16 | 6KB | `0d1d781d` |
| [ML/run_trailing_stop_target_matrix.py](../ML/run_trailing_stop_target_matrix.py) | Оркестратор bounded matrix для `trailing_stop_target_v1` | ✅ | 2026-12-16 | 9KB | `8c2ac272` |
| [ML/run_trailing_stop_target_quantile.py](../ML/run_trailing_stop_target_quantile.py) | Оркестратор bounded quantile run для `trail_48_pnl_atr_x3` | ✅ | 2026-12-16 | 6KB | `ac5afba9` |
| [ML/stage09_stability_refreeze.py](../ML/stage09_stability_refreeze.py) | Stage 09 stability refreeze | ✅ | 2026-12-16 | 14KB | `813e9f29` |
| [ML/stage10_frozen_test_oos.py](../ML/stage10_frozen_test_oos.py) | Stage 10 frozen OOS test | ✅ | 2026-12-16 | 11KB | `e3f8847f` |
| [ML/take_skip_trailing_stop_task.py](../ML/take_skip_trailing_stop_task.py) | Task helpers для take/skip trailing stop | ✅ | 2026-12-16 | 4KB | `8e0a93f6` |
| [ML/take_skip_trailing_stop_v2_task.py](../ML/take_skip_trailing_stop_v2_task.py) | Task helpers для take/skip v2 | ✅ | 2026-12-16 | 4KB | `227844ec` |
| [ML/tb_probability_calibration.py](../ML/tb_probability_calibration.py) | Isotonic calibration для TB-вероятностей | 🏁 | 2026-12-16 | 2KB | `502427cf` |
| [ML/tb_signal_logic.py](../ML/tb_signal_logic.py) | Triple Barrier signal logic: parse TB targets, агрегация решений | ✅ | 2026-12-16 | 4KB | `f07ea73a` |
| [ML/telemetry_daily_reconciliation.py](../ML/telemetry_daily_reconciliation.py) | Daily telemetry reconciliation | ✅ | 2026-12-16 | 14KB | `3d1ff671` |
| [ML/threshold_analysis.py](../ML/threshold_analysis.py) | Поиск оптимального порога θ (regression → signal) | ✅ | 2026-12-16 | 47KB | `cb5483fc` |
| [ML/trailing_stop_target_quantile_task.py](../ML/trailing_stop_target_quantile_task.py) | Quantile task для `trail_48_pnl_atr_x3`: contract, export helpers, metrics | ✅ | 2026-12-16 | 4KB | `9e87baba` |
| [ML/trailing_stop_target_task.py](../ML/trailing_stop_target_task.py) | Trailing-stop target task: target contract, export helpers и metrics | ✅ | 2026-12-16 | 1KB | `05a05382` |
| [ML/train.py](../ML/train.py) | Обучение ML-моделей; `--output-dir` изолирует checkpoint/result для seed/device аудита | ✅ | 2026-12-16 | 117KB | `09dec601` |
| [ML/transformer_direction_train.py](../ML/transformer_direction_train.py) |  |  | 2026-12-16 | 32KB | `6833bf35` |
| [ML/triple_barrier_mt4_execution.py](../ML/triple_barrier_mt4_execution.py) |  |  | 2026-12-16 | 6KB | `e2520e9d` |
| [ML/utils.py](../ML/utils.py) | seed, метрики (Pearson r, MAE, R²), device | ✅ | 2026-12-16 | 12KB | `1984242a` |
| [ML/validation_freeze.py](../ML/validation_freeze.py) | Stage 09 — deterministic Transformer training + checkpoint + round-trip verification (does NOT generate frozen rule) | ✅ | 2026-12-16 | 12KB | `dff1e63f` |

## Processing

| Path | Description | Status | Modified | Size | Hash |
|------|-------------|--------|----------|------|------|
| [processing/README.md](../processing/README.md) |  |  | 2026-12-16 | 2KB | `1bc42412` |
| [processing/denormalize_updn.py](../processing/denormalize_updn.py) | Восстановление Up/Dn из нормализованных величин | ✅ | 2026-12-16 | 7KB | `256f1fd6` |
| [processing/fractal_preprocessing.py](../processing/fractal_preprocessing.py) | Общая сортировка фракталов внутри строки для training/online | ✅ | 2026-12-16 | 3KB | `37670f70` |
| [processing/label_audit.py](../processing/label_audit.py) | Аудит разметки и контрактов labels | ✅ | 2026-12-16 | 4KB | `29974629` |
| [processing/label_main.py](../processing/label_main.py) | CLI оркестратор pipeline | 🏁 | 2026-12-16 | 16KB | `ecd899bb` |
| [processing/label_signals.py](../processing/label_signals.py) | Маркировка signal/predict/UpDn | 🏁 | 2026-12-16 | 69KB | `0145d44a` |
| [processing/normalize.py](../processing/normalize.py) | Построчная нормализация признаков | 🏁 | 2026-12-16 | 28KB | `109b2cc6` |
| [processing/online_causal_preprocessing.py](../processing/online_causal_preprocessing.py) | Online-safe preprocessing | ✅ | 2026-12-16 | 4KB | `c194aa91` |
| [processing/purge_split.py](../processing/purge_split.py) | Purge/embargo границ train/val/test | ✅ | 2026-12-16 | 2KB | `9b5e1faf` |
| [processing/rebuild_xauusd_top_level_updn.py](../processing/rebuild_xauusd_top_level_updn.py) | Пересборка top-level Up/Dn для XAUUSD | ✅ | 2026-12-16 | 5KB | `ee31485e` |

## API

| Path | Description | Status | Modified | Size | Hash |
|------|-------------|--------|----------|------|------|
| [API/README.md](../API/README.md) |  |  | 2026-12-16 | 7KB | `fce994e8` |
| [API/api_server.py](../API/api_server.py) | REST API сервер: приём фракталов из MT4, общий live-safe preprocessing, ML-сигнал |  | 2026-12-16 | 6KB | `5174dd3b` |
| [API/exit_policy_research.py](../API/exit_policy_research.py) | Offline research: сравнение ML-политик выхода и position management | 🏁 | 2026-12-16 | 14KB | `0caf0735` |
| [API/export_entry_path_v1_quantile_signals.py](../API/export_entry_path_v1_quantile_signals.py) | Экспорт frozen quantile signals | ✅ | 2026-12-16 | 8KB | `a5a84e1a` |
| [API/export_entry_path_v1_signals.py](../API/export_entry_path_v1_signals.py) | Экспорт frozen `entry_path_v1` signals | ✅ | 2026-12-16 | 14KB | `7b69d64a` |
| [API/export_take_skip_trailing_stop_v2_signals.py](../API/export_take_skip_trailing_stop_v2_signals.py) | Экспорт take/skip v2 signals | ✅ | 2026-12-16 | 15KB | `e2430007` |
| [API/generate_signals.py](../API/generate_signals.py) | Генерация ML-сигналов для MT4 | ✅ | 2026-12-16 | 34KB | `d721c7a3` |
| [API/signal_path_atlas.py](../API/signal_path_atlas.py) | Research CLI: ATR-normalized Signal Path Atlas, path archetypes, holdout validation | 🏁 | 2026-12-16 | 37KB | `9fd6cd00` |
| [API/signal_quality_research.py](../API/signal_quality_research.py) | Signal Quality Filter Research (Variant 4): multi-horizon prediction features как фильтры | 🏁 | 2026-12-16 | 29KB | `31830287` |
| [API/signal_research.py](../API/signal_research.py) | Research CLI: качество ML-сигналов по реальным OHLC (Variant 2/3) | 🏁 | 2026-12-16 | 72KB | `da83229a` |
| [API/telemetry_signal_watcher.py](../API/telemetry_signal_watcher.py) | Online watcher telemetry-контура | ✅ | 2026-12-16 | 25KB | `4acdc2d4` |
| [API/test_api_client.py](../API/test_api_client.py) | Интеграционный тест REST API-сервера (MT4) | 🏁 | 2026-12-16 | 1KB | `bf393de3` |

## Statistics

| Path | Description | Status | Modified | Size | Hash |
|------|-------------|--------|----------|------|------|
| [statistics/EDA.ipynb](../statistics/EDA.ipynb) | Разведочный анализ данных | 🏁 | 2026-12-16 | 188KB | `4c750fc3` |
| [statistics/README.md](../statistics/README.md) |  |  | 2026-12-16 | 2KB | `8a02dc7e` |
| [statistics/analyze_path_ordering.py](../statistics/analyze_path_ordering.py) | Path-ordering анализ: что бьёт первым — SL или TP? Сравнение с реальным MT4 | 🏁 | 2026-12-16 | 8KB | `f3ed1639` |
| [statistics/class_statistics.json](../statistics/class_statistics.json) |  |  | 2026-12-16 | 6KB | `c107590a` |
| [statistics/data_contract_smoke_check.py](../statistics/data_contract_smoke_check.py) | Быстрая проверка контрактов данных | ✅ | 2026-12-16 | 7KB | `10449680` |
| [statistics/feature_catalog.json](../statistics/feature_catalog.json) |  |  | 2026-12-16 | 70KB | `bb41c2d1` |
| [statistics/mi_upper_bound.py](../statistics/mi_upper_bound.py) | KSG-оценка MI (bits) между live-safe признаками и таргетами t+1; диагностический потолок R² | ✅ | 2026-12-16 | 9KB | `943faec9` |
| [statistics/nero_features_metadata.json](../statistics/nero_features_metadata.json) |  |  | 2026-12-16 | 6KB | `fc79c23a` |
| [statistics/reports/EDA_executed.ipynb](../statistics/reports/EDA_executed.ipynb) |  |  | 2026-12-16 | 3MB | `--------` |
| [statistics/reports/EDA_report.md](../statistics/reports/EDA_report.md) |  |  | 2026-12-16 | 59KB | `01e9ac82` |
| [statistics/run_mi_upper_bound.py](../statistics/run_mi_upper_bound.py) | Runner MI: split'ы, per-feature, группы, rolling, графики | ✅ | 2026-12-16 | 10KB | `15de412a` |
| [statistics/signal_tracer.py](../statistics/signal_tracer.py) | Trade-level reconciliation: ML vs MT4 | ✅ | 2026-12-16 | 49KB | `0088ddc3` |
| [statistics/statistics.py](../statistics/statistics.py) | Потоковая статистика (Welford, Reservoir sampling) | 🏁 | 2026-12-16 | 21KB | `c725dd71` |
| [statistics/statistics_summary.json](../statistics/statistics_summary.json) |  |  | 2026-12-16 | 5KB | `1e7882c0` |

## Tests

| Path | Description | Status | Modified | Size | Hash |
|------|-------------|--------|----------|------|------|
| [tests/README.md](../tests/README.md) |  |  | 2026-12-16 | 2KB | `81083268` |
| [tests/processing/test_fractal_stop_breach_labels.py](../tests/processing/test_fractal_stop_breach_labels.py) | `processing/label_signals.py` — Stage 1 breach-разметка `fractal0` | ✅ | 2026-12-16 | 12KB | `8041410c` |
| [tests/processing/test_fractal_stop_fav.py](../tests/processing/test_fractal_stop_fav.py) | `processing/label_signals.py` — Stage 2 fav-разметка и симулятор Fractal Stop Fav | ✅ | 2026-12-16 | 6KB | `a8e96dc0` |
| [tests/processing/test_limit_order_barriers.py](../tests/processing/test_limit_order_barriers.py) |  |  | 2026-12-16 | 15KB | `da00aed8` |
| [tests/test_api_server_preprocessing.py](../tests/test_api_server_preprocessing.py) | `API/api_server.py` shared online preprocessing contract | ✅ | 2026-12-16 | 1KB | `11e15c32` |
| [tests/test_benchmark_cross_instrument_robustness.py](../tests/test_benchmark_cross_instrument_robustness.py) | `ML/benchmark_cross_instrument_robustness.py` | ✅ | 2026-12-16 | 9KB | `745821a7` |
| [tests/test_benchmark_entry_path_all_rows_ranking.py](../tests/test_benchmark_entry_path_all_rows_ranking.py) | `ML/benchmark_entry_path_all_rows_ranking.py` | ✅ | 2026-12-16 | 3KB | `0e7bc727` |
| [tests/test_benchmark_entry_path_binary_direction.py](../tests/test_benchmark_entry_path_binary_direction.py) |  |  | 2026-12-16 | 2KB | `4236bb92` |
| [tests/test_benchmark_entry_path_causal_surrogate.py](../tests/test_benchmark_entry_path_causal_surrogate.py) | `ML/benchmark_entry_path_causal_surrogate.py` | ✅ | 2026-12-16 | 3KB | `3d39bd74` |
| [tests/test_benchmark_entry_path_direct_bar_model.py](../tests/test_benchmark_entry_path_direct_bar_model.py) | `ML/benchmark_entry_path_direct_bar_model.py` | ✅ | 2026-12-16 | 3KB | `ac56085f` |
| [tests/test_benchmark_entry_path_fractal_level_direct_direction.py](../tests/test_benchmark_entry_path_fractal_level_direct_direction.py) |  |  | 2026-12-16 | 1KB | `4d81e1e6` |
| [tests/test_benchmark_entry_path_signal_only_ablation.py](../tests/test_benchmark_entry_path_signal_only_ablation.py) | `ML/benchmark_entry_path_signal_only_ablation.py` | ✅ | 2026-12-16 | 3KB | `142ff299` |
| [tests/test_benchmark_entry_path_v1_frequency.py](../tests/test_benchmark_entry_path_v1_frequency.py) | `ML/benchmark_entry_path_v1_frequency.py` | ✅ | 2026-12-16 | 739B | `40f6843e` |
| [tests/test_benchmark_entry_path_v2.py](../tests/test_benchmark_entry_path_v2.py) | `ML/benchmark_entry_path_v2.py` | ✅ | 2026-12-16 | 2KB | `78d542d3` |
| [tests/test_benchmark_execution_policy_v2.py](../tests/test_benchmark_execution_policy_v2.py) | `ML/benchmark_execution_policy_v2.py` | ✅ | 2026-12-16 | 3KB | `45faf793` |
| [tests/test_benchmark_fav_3_vs_12_standalone.py](../tests/test_benchmark_fav_3_vs_12_standalone.py) |  |  | 2026-12-16 | 11KB | `dcdcc7a1` |
| [tests/test_benchmark_outcome_targets.py](../tests/test_benchmark_outcome_targets.py) | `ML/benchmark_outcome_targets.py` | ✅ | 2026-12-16 | 4KB | `e9159813` |
| [tests/test_benchmark_quantile_early_timeout.py](../tests/test_benchmark_quantile_early_timeout.py) |  |  | 2026-12-16 | 1KB | `b4775c4c` |
| [tests/test_benchmark_quantile_fav_composition.py](../tests/test_benchmark_quantile_fav_composition.py) |  |  | 2026-12-16 | 6KB | `e7f68596` |
| [tests/test_benchmark_quantile_forward_validation.py](../tests/test_benchmark_quantile_forward_validation.py) |  |  | 2026-12-16 | 6KB | `3dc6e7a3` |
| [tests/test_benchmark_quantile_relaxed_composition.py](../tests/test_benchmark_quantile_relaxed_composition.py) |  |  | 2026-12-16 | 5KB | `c7115be5` |
| [tests/test_benchmark_system_correlation.py](../tests/test_benchmark_system_correlation.py) | `ML/benchmark_system_correlation.py` | ✅ | 2026-12-16 | 10KB | `d018d30a` |
| [tests/test_benchmark_take_skip_lib_pic_selection.py](../tests/test_benchmark_take_skip_lib_pic_selection.py) | `ML/benchmark_take_skip_lib_pic_selection.py` | ✅ | 2026-12-16 | 5KB | `64aaec89` |
| [tests/test_benchmark_take_skip_trailing_stop.py](../tests/test_benchmark_take_skip_trailing_stop.py) |  |  | 2026-12-16 | 4KB | `be0b1bdb` |
| [tests/test_benchmark_take_skip_trailing_stop_v2.py](../tests/test_benchmark_take_skip_trailing_stop_v2.py) |  |  | 2026-12-16 | 4KB | `d9fdae18` |
| [tests/test_benchmark_take_skip_trailing_stop_v2_followup.py](../tests/test_benchmark_take_skip_trailing_stop_v2_followup.py) |  |  | 2026-12-16 | 8KB | `0195683d` |
| [tests/test_benchmark_telemetry_frequency_calibration.py](../tests/test_benchmark_telemetry_frequency_calibration.py) | `ML/benchmark_telemetry_frequency_calibration.py` | ✅ | 2026-12-16 | 3KB | `6e1f8e04` |
| [tests/test_benchmark_trailing_stop_target.py](../tests/test_benchmark_trailing_stop_target.py) | `ML/benchmark_trailing_stop_target.py` | ✅ | 2026-12-16 | 2KB | `fb9d2a36` |
| [tests/test_benchmark_trailing_stop_target_quantile.py](../tests/test_benchmark_trailing_stop_target_quantile.py) | `ML/benchmark_trailing_stop_target_quantile.py` | ✅ | 2026-12-16 | 8KB | `05ca8680` |
| [tests/test_diagnose_stage4_3.py](../tests/test_diagnose_stage4_3.py) |  |  | 2026-12-16 | 7KB | `744416e4` |
| [tests/test_diagnose_stage4_4.py](../tests/test_diagnose_stage4_4.py) |  |  | 2026-12-16 | 5KB | `92b2ee48` |
| [tests/test_diagnose_stage5_prep.py](../tests/test_diagnose_stage5_prep.py) |  |  | 2026-12-16 | 3KB | `bdbbbf12` |
| [tests/test_direction_inside_frozen_movement_regime.py](../tests/test_direction_inside_frozen_movement_regime.py) | `ML/baseline/benchmark_direction_inside_frozen_movement_regime.py` | ✅ | 2026-12-16 | 22KB | `0e4763c3` |
| [tests/test_direction_inside_frozen_movement_regime_rich_features.py](../tests/test_direction_inside_frozen_movement_regime_rich_features.py) | `ML/baseline/benchmark_direction_inside_frozen_movement_regime_rich_features.py` | ✅ | 2026-12-16 | 31KB | `a4f9cfcb` |
| [tests/test_entry_based_amplitude_movement.py](../tests/test_entry_based_amplitude_movement.py) | entry-based amplitude movement-regime audit | ✅ | 2026-12-16 | 34KB | `4789fd32` |
| [tests/test_entry_based_movement_filter.py](../tests/test_entry_based_movement_filter.py) | `ML/baseline/benchmark_entry_based_movement_filter.py` | ⚠️ | 2026-12-16 | 16KB | `c32b142a` |
| [tests/test_entry_based_movement_filter_freeze.py](../tests/test_entry_based_movement_filter_freeze.py) | `ML/baseline/benchmark_entry_based_movement_filter_freeze.py` | ✅ | 2026-12-16 | 16KB | `84faba19` |
| [tests/test_entry_based_next_open_closeout.py](../tests/test_entry_based_next_open_closeout.py) | entry-based closeout runner | ✅ | 2026-12-16 | 14KB | `d407400f` |
| [tests/test_entry_based_powerful_tabular.py](../tests/test_entry_based_powerful_tabular.py) | entry-based powerful tabular runner | ✅ | 2026-12-16 | 18KB | `ea7f4653` |
| [tests/test_entry_based_sequence_transformer.py](../tests/test_entry_based_sequence_transformer.py) | entry-based sequence Transformer runner | ✅ | 2026-12-16 | 12KB | `11a3aecc` |
| [tests/test_entry_based_updn_fractal_selection_ablation.py](../tests/test_entry_based_updn_fractal_selection_ablation.py) | entry-based fractal ablation runner | ✅ | 2026-12-16 | 16KB | `68712af1` |
| [tests/test_entry_based_updn_price_feature_matrix.py](../tests/test_entry_based_updn_price_feature_matrix.py) | `ML/baseline/benchmark_entry_based_updn_price_feature_matrix.py` | ✅ | 2026-12-16 | 14KB | `9f72d46c` |
| [tests/test_entry_path_direct_direction_targets.py](../tests/test_entry_path_direct_direction_targets.py) |  |  | 2026-12-16 | 3KB | `f28963bf` |
| [tests/test_entry_path_dual_stream_transformer.py](../tests/test_entry_path_dual_stream_transformer.py) | `ML/models/entry_path_dual_stream_transformer.py` | ✅ | 2026-12-16 | 1KB | `e9c80f90` |
| [tests/test_entry_path_feature_bank.py](../tests/test_entry_path_feature_bank.py) | `ML/entry_path_feature_bank.py` | ✅ | 2026-12-16 | 3KB | `8ee46497` |
| [tests/test_entry_path_labels.py](../tests/test_entry_path_labels.py) | `processing/label_signals.py` — entry_path_v1 helpers | ✅ | 2026-12-16 | 7KB | `fd49cce2` |
| [tests/test_entry_path_level_targets.py](../tests/test_entry_path_level_targets.py) |  |  | 2026-12-16 | 1KB | `eb92fa8f` |
| [tests/test_entry_path_loader_seq_len.py](../tests/test_entry_path_loader_seq_len.py) | `ML/data_loader.py` — `entry_path_v1` sequence length contract | ✅ | 2026-12-16 | 4KB | `e5f1a2ce` |
| [tests/test_entry_path_model.py](../tests/test_entry_path_model.py) | `ML/models/entry_path_transformer.py` | ✅ | 2026-12-16 | 3KB | `2975dc23` |
| [tests/test_entry_path_reports.py](../tests/test_entry_path_reports.py) | entry_path_v1 report generation | ✅ | 2026-12-16 | 7KB | `8c945ae2` |
| [tests/test_entry_path_task.py](../tests/test_entry_path_task.py) | `ML/entry_path_task.py` — target contract, export helpers | ✅ | 2026-12-16 | 8KB | `c10decb9` |
| [tests/test_entry_path_trade_filter.py](../tests/test_entry_path_trade_filter.py) | `ML/entry_path_trade_filter.py` | ✅ | 2026-12-16 | 12KB | `8390258c` |
| [tests/test_entry_path_training.py](../tests/test_entry_path_training.py) | CLI plumbing для entry_path_v1 обучения | ✅ | 2026-12-16 | 8KB | `58560b69` |
| [tests/test_entry_path_v1_quantile_filter.py](../tests/test_entry_path_v1_quantile_filter.py) | entry_path_v1_quantile frozen-baseline filter benchmark | ✅ | 2026-12-16 | 4KB | `142bfe32` |
| [tests/test_entry_path_v1_quantile_model.py](../tests/test_entry_path_v1_quantile_model.py) | `ML/models/entry_path_v1_quantile_transformer.py` | ✅ | 2026-12-16 | 1KB | `b9a1044c` |
| [tests/test_entry_path_v1_quantile_reports.py](../tests/test_entry_path_v1_quantile_reports.py) | entry_path_v1_quantile export/test report CLI | ✅ | 2026-12-16 | 12KB | `229fb086` |
| [tests/test_entry_path_v1_quantile_task.py](../tests/test_entry_path_v1_quantile_task.py) | `ML/entry_path_v1_quantile_task.py` — export helpers и quantile metrics | ✅ | 2026-12-16 | 2KB | `294562f5` |
| [tests/test_entry_path_v1_quantile_training.py](../tests/test_entry_path_v1_quantile_training.py) |  |  | 2026-12-16 | 9KB | `bde15a71` |
| [tests/test_exit_policy_research.py](../tests/test_exit_policy_research.py) | `API/exit_policy_research.py` | ✅ | 2026-12-16 | 4KB | `4c75d18c` |
| [tests/test_export_entry_path_predictions.py](../tests/test_export_entry_path_predictions.py) | `ML/export_entry_path_predictions.py` | ✅ | 2026-12-16 | 6KB | `ada7fea6` |
| [tests/test_export_entry_path_v1_quantile_rule.py](../tests/test_export_entry_path_v1_quantile_rule.py) |  |  | 2026-12-16 | 3KB | `e06bdfbb` |
| [tests/test_export_entry_path_v1_quantile_signals.py](../tests/test_export_entry_path_v1_quantile_signals.py) |  |  | 2026-12-16 | 7KB | `237d172f` |
| [tests/test_export_entry_path_v1_signals.py](../tests/test_export_entry_path_v1_signals.py) | `API/export_entry_path_v1_signals.py` | ✅ | 2026-12-16 | 9KB | `05e49b1a` |
| [tests/test_export_take_skip_trailing_stop_v2_signals.py](../tests/test_export_take_skip_trailing_stop_v2_signals.py) |  |  | 2026-12-16 | 12KB | `66fd1496` |
| [tests/test_export_take_skip_v2_predictions.py](../tests/test_export_take_skip_v2_predictions.py) |  |  | 2026-12-16 | 7KB | `35d5c947` |
| [tests/test_feature_bank_comparison_diagnostics.py](../tests/test_feature_bank_comparison_diagnostics.py) | `ML/feature_bank_comparison_diagnostics.py` | ✅ | 2026-12-16 | 3KB | `83c6338e` |
| [tests/test_feature_importance_diagnostics.py](../tests/test_feature_importance_diagnostics.py) | `ML/feature_importance_diagnostics.py` | ✅ | 2026-12-16 | 2KB | `666e9ecb` |
| [tests/test_feature_screen_entry_path.py](../tests/test_feature_screen_entry_path.py) | `ML/feature_screen_entry_path.py` | ✅ | 2026-12-16 | 567B | `b99a62db` |
| [tests/test_fractal0_entry_exit_grid.py](../tests/test_fractal0_entry_exit_grid.py) | `ML/baseline/benchmark_fractal0_entry_exit_grid.py` | ✅ | 2026-12-16 | 34KB | `fa619ff9` |
| [tests/test_fractal0_entry_quality_filter.py](../tests/test_fractal0_entry_quality_filter.py) |  |  | 2026-12-16 | 38KB | `2d763bb8` |
| [tests/test_fractal0_fixed11_candidate_audit.py](../tests/test_fractal0_fixed11_candidate_audit.py) |  |  | 2026-12-16 | 17KB | `8e2c75a0` |
| [tests/test_fractal0_fixed11_internal_closure_rerun.py](../tests/test_fractal0_fixed11_internal_closure_rerun.py) |  |  | 2026-12-16 | 31KB | `861e59e9` |
| [tests/test_fractal0_fixed11_mutual_correlation_pruning.py](../tests/test_fractal0_fixed11_mutual_correlation_pruning.py) | `ML/baseline/prune_fractal0_fixed11_mutual_correlation.py` | ✅ | 2026-12-16 | 17KB | `152eeaa1` |
| [tests/test_fractal0_fixed11_rich_entry_locked_test.py](../tests/test_fractal0_fixed11_rich_entry_locked_test.py) |  |  | 2026-12-16 | 1012B | `c0e00480` |
| [tests/test_fractal0_price_entry_mechanics.py](../tests/test_fractal0_price_entry_mechanics.py) | `ML/baseline/benchmark_fractal0_price_entry_mechanics.py` | ✅ | 2026-12-16 | 10KB | `c364834b` |
| [tests/test_fractal_level_feature_builder.py](../tests/test_fractal_level_feature_builder.py) |  |  | 2026-12-16 | 8KB | `dae37ed1` |
| [tests/test_generate_signals_research.py](../tests/test_generate_signals_research.py) | TB signal selection в `API/generate_signals.py` | ✅ | 2026-12-16 | 831B | `6bed18cd` |
| [tests/test_inverse_piecewise.py](../tests/test_inverse_piecewise.py) | `processing/normalize.py` + `statistics/signal_tracer.py` — round-trip piecewise | ✅ | 2026-12-16 | 9KB | `3cc10cfe` |
| [tests/test_label_updn.py](../tests/test_label_updn.py) | `processing/label_signals.py` — parse_fractal, label_updn | ✅ | 2026-12-16 | 6KB | `9c704c7e` |
| [tests/test_leaderboard_closure_audit.py](../tests/test_leaderboard_closure_audit.py) |  |  | 2026-12-16 | 9KB | `bfb04c6a` |
| [tests/test_leaderboard_robustness_audit.py](../tests/test_leaderboard_robustness_audit.py) |  |  | 2026-12-16 | 14KB | `eb3c6516` |
| [tests/test_lib_pic_feature_profiles.py](../tests/test_lib_pic_feature_profiles.py) | `ML/lib_pic_feature_profiles.py` | ✅ | 2026-12-16 | 3KB | `025247c8` |
| [tests/test_lib_pic_geometry_feature_bank.py](../tests/test_lib_pic_geometry_feature_bank.py) | `ML/lib_pic_geometry_feature_bank.py` | ✅ | 2026-12-16 | 2KB | `5d44f49d` |
| [tests/test_lib_pic_path_reaction_feature_bank.py](../tests/test_lib_pic_path_reaction_feature_bank.py) | `ML/lib_pic_path_reaction_feature_bank.py` | ✅ | 2026-12-16 | 3KB | `14cd19b8` |
| [tests/test_live_safe_audit.py](../tests/test_live_safe_audit.py) | `ML/live_safe_audit.py`, `ML/live_safe_audit_registry.py`, `ML/run_live_safe_ml_audit.py` | ✅ | 2026-12-16 | 5KB | `3d37ad7d` |
| [tests/test_mi_upper_bound.py](../tests/test_mi_upper_bound.py) | `statistics/mi_upper_bound.py`: bits-конверсия, p-value, rolling, load-инварианты | ✅ | 2026-12-16 | 4KB | `4c0a228a` |
| [tests/test_ml_fractal_parser_contract.py](../tests/test_ml_fractal_parser_contract.py) | `ML/` — запрет использовать parser разметки как ML feature extractor | ✅ | 2026-12-16 | 3KB | `281dac57` |
| [tests/test_mql_telemetry_params_csv_contract.py](../tests/test_mql_telemetry_params_csv_contract.py) | MQL telemetry `#.csv` / `EXTERN_VARS()` runtime contract | ✅ | 2026-12-16 | 19KB | `b95df2f2` |
| [tests/test_mt5_batch_runtime_contract.py](../tests/test_mt5_batch_runtime_contract.py) |  |  | 2026-12-16 | 9KB | `afbc66d0` |
| [tests/test_mt5_execution_diagnostics.py](../tests/test_mt5_execution_diagnostics.py) |  |  | 2026-12-16 | 25KB | `019f8a45` |
| [tests/test_mt5_mql5_multiposition_contract.py](../tests/test_mt5_mql5_multiposition_contract.py) |  |  | 2026-12-16 | 5KB | `2af19db5` |
| [tests/test_mt5_nero_parity.py](../tests/test_mt5_nero_parity.py) |  |  | 2026-12-16 | 6KB | `563137e4` |
| [tests/test_mt5_signal_executor_schema.py](../tests/test_mt5_signal_executor_schema.py) |  |  | 2026-12-16 | 20KB | `0ee22613` |
| [tests/test_multi_scale_fractal_features.py](../tests/test_multi_scale_fractal_features.py) |  |  | 2026-12-16 | 1KB | `de0eeac6` |
| [tests/test_next_open_entry_updn_foundation.py](../tests/test_next_open_entry_updn_foundation.py) | `ML/baseline/benchmark_next_open_entry_updn_foundation.py` | ✅ | 2026-12-16 | 3KB | `b453393c` |
| [tests/test_online_causal_preprocessing.py](../tests/test_online_causal_preprocessing.py) | `processing/online_causal_preprocessing.py` | ✅ | 2026-12-16 | 1KB | `7d04f504` |
| [tests/test_online_tester_reconciliation.py](../tests/test_online_tester_reconciliation.py) |  |  | 2026-12-16 | 7KB | `e461ccdf` |
| [tests/test_outcome_tasks.py](../tests/test_outcome_tasks.py) | outcome tasks в `ML/data_loader.py` | ✅ | 2026-12-16 | 1KB | `8be56a6e` |
| [tests/test_parse_mt5_execution_report.py](../tests/test_parse_mt5_execution_report.py) |  |  | 2026-12-16 | 7KB | `41f30100` |
| [tests/test_position_ordinal_analysis.py](../tests/test_position_ordinal_analysis.py) |  |  | 2026-12-16 | 6KB | `ae9241e4` |
| [tests/test_prepare_entry_path_mt4_parity.py](../tests/test_prepare_entry_path_mt4_parity.py) | `ML/prepare_entry_path_mt4_parity.py` | ✅ | 2026-12-16 | 1KB | `43e1848e` |
| [tests/test_rebuild_xauusd_top_level_updn.py](../tests/test_rebuild_xauusd_top_level_updn.py) |  |  | 2026-12-16 | 3KB | `5554cbb1` |
| [tests/test_regression_updn_already_moved_audit.py](../tests/test_regression_updn_already_moved_audit.py) | `ML/baseline/analyze_regression_updn_already_moved_audit.py` | ✅ | 2026-12-16 | 7KB | `a41a8003` |
| [tests/test_regression_updn_target_foundation.py](../tests/test_regression_updn_target_foundation.py) | `ML/baseline/benchmark_regression_updn_target_foundation.py` | ✅ | 2026-12-16 | 10KB | `ae507443` |
| [tests/test_run_entry_path_live_safe_retrain.py](../tests/test_run_entry_path_live_safe_retrain.py) |  |  | 2026-12-16 | 3KB | `0ed8f0c4` |
| [tests/test_run_entry_path_quantile_live_safe_retrain.py](../tests/test_run_entry_path_quantile_live_safe_retrain.py) |  |  | 2026-12-16 | 6KB | `5f3b4b02` |
| [tests/test_run_take_skip_trailing_stop_matrix.py](../tests/test_run_take_skip_trailing_stop_matrix.py) |  |  | 2026-12-16 | 3KB | `7c59dae6` |
| [tests/test_run_take_skip_trailing_stop_v2_matrix.py](../tests/test_run_take_skip_trailing_stop_v2_matrix.py) |  |  | 2026-12-16 | 4KB | `b715d6b8` |
| [tests/test_run_trailing_stop_target_matrix.py](../tests/test_run_trailing_stop_target_matrix.py) | `ML/run_trailing_stop_target_matrix.py` | ✅ | 2026-12-16 | 8KB | `325298f6` |
| [tests/test_run_trailing_stop_target_quantile.py](../tests/test_run_trailing_stop_target_quantile.py) | `ML/run_trailing_stop_target_quantile.py` | ✅ | 2026-12-16 | 4KB | `9f4fc6e6` |
| [tests/test_signal_export_parity.py](../tests/test_signal_export_parity.py) | `ML/benchmark_signal_export_parity.py` | ✅ | 2026-12-16 | 3KB | `5ff4a4e3` |
| [tests/test_signal_path_atlas.py](../tests/test_signal_path_atlas.py) | `API/signal_path_atlas.py` — calendar split, path tensor, archetypes, CLI | ✅ | 2026-12-16 | 38KB | `a3364aec` |
| [tests/test_signal_quality_research.py](../tests/test_signal_quality_research.py) | `API/signal_quality_research.py` — filter features, variance check, tree, holdout | ✅ | 2026-12-16 | 12KB | `51ebae32` |
| [tests/test_signal_research.py](../tests/test_signal_research.py) | `API/signal_research.py` — ATR14, excursions, barriers, split | ✅ | 2026-12-16 | 41KB | `4b5920a6` |
| [tests/test_signal_tracer_tb.py](../tests/test_signal_tracer_tb.py) | TB-specific parsing в `statistics/signal_tracer.py` | ✅ | 2026-12-16 | 2KB | `b2c52f5f` |
| [tests/test_stage4_5_exit_mechanics.py](../tests/test_stage4_5_exit_mechanics.py) |  |  | 2026-12-16 | 5KB | `6e91f20c` |
| [tests/test_stage4_6_clean_cycle.py](../tests/test_stage4_6_clean_cycle.py) |  |  | 2026-12-16 | 3KB | `5f2c5556` |
| [tests/test_stage5_transformer_breach.py](../tests/test_stage5_transformer_breach.py) | Stage 5.0 Transformer Breach: профили признаков, tensor shapes, corridor validation, модель, split guard | ✅ | 2026-12-16 | 195KB | `90ebfbb7` |
| [tests/test_stage6_1_relative_geometry.py](../tests/test_stage6_1_relative_geometry.py) | `ML/baseline/benchmark_stage6_1_relative_geometry.py` | ✅ | 2026-12-16 | 18KB | `7c87a914` |
| [tests/test_stage6_2_price_action.py](../tests/test_stage6_2_price_action.py) | `ML/baseline/benchmark_stage6_2_price_action.py` | ✅ | 2026-12-16 | 13KB | `e5bf3730` |
| [tests/test_stage6_2_range_w1_postmortem.py](../tests/test_stage6_2_range_w1_postmortem.py) | `ML/baseline/analyze_stage6_2_range_w1_postmortem.py` | ✅ | 2026-12-16 | 6KB | `2fc4c754` |
| [tests/test_stage6_3_h6_feature_parity.py](../tests/test_stage6_3_h6_feature_parity.py) | `ML/baseline/benchmark_stage6_3_h6_feature_parity.py` | ✅ | 2026-12-16 | 16KB | `e099f106` |
| [tests/test_stage6_outcome_based.py](../tests/test_stage6_outcome_based.py) | `ML/baseline/benchmark_stage6_outcome_based.py` | ✅ | 2026-12-16 | 10KB | `fe6c4420` |
| [tests/test_take_skip_lib_pic_feature_matrix.py](../tests/test_take_skip_lib_pic_feature_matrix.py) | `ML/run_take_skip_lib_pic_feature_matrix.py` и `ML/models/take_skip_dual_stream_transformer.py` | ✅ | 2026-12-16 | 6KB | `df9c696d` |
| [tests/test_take_skip_original_contour_feature_matrix.py](../tests/test_take_skip_original_contour_feature_matrix.py) | `ML/run_take_skip_original_contour_feature_matrix.py` | ✅ | 2026-12-16 | 9KB | `88acdeac` |
| [tests/test_take_skip_trailing_stop_task.py](../tests/test_take_skip_trailing_stop_task.py) |  |  | 2026-12-16 | 7KB | `f917ec48` |
| [tests/test_take_skip_trailing_stop_v2_task.py](../tests/test_take_skip_trailing_stop_v2_task.py) |  |  | 2026-12-16 | 8KB | `5d31b732` |
| [tests/test_tb_label_invariants.py](../tests/test_tb_label_invariants.py) |  |  | 2026-12-16 | 1KB | `46510bd4` |
| [tests/test_telemetry_daily_reconciliation.py](../tests/test_telemetry_daily_reconciliation.py) | `ML/telemetry_daily_reconciliation.py` | ✅ | 2026-12-16 | 8KB | `7fd9bb8d` |
| [tests/test_telemetry_signal_watcher.py](../tests/test_telemetry_signal_watcher.py) | `API/telemetry_signal_watcher.py` | ✅ | 2026-12-16 | 24KB | `759d5060` |
| [tests/test_time_only_robustness_audit.py](../tests/test_time_only_robustness_audit.py) |  |  | 2026-12-16 | 9KB | `790cf8bc` |
| [tests/test_track_a_max_out_matrix.py](../tests/test_track_a_max_out_matrix.py) | `ML/run_track_a_max_out_matrix.py` | ✅ | 2026-12-16 | 706B | `da3502cc` |
| [tests/test_trade_target_labels.py](../tests/test_trade_target_labels.py) | `processing/label_signals.py` — trade target labels | ✅ | 2026-12-16 | 2KB | `01005f96` |
| [tests/test_trailing_stop_target_labels.py](../tests/test_trailing_stop_target_labels.py) | `processing/label_signals.py` — trailing-stop target labels | ✅ | 2026-12-16 | 5KB | `102ae22d` |
| [tests/test_trailing_stop_target_quantile_model.py](../tests/test_trailing_stop_target_quantile_model.py) | `ML/models/trailing_stop_target_quantile_transformer.py` | ✅ | 2026-12-16 | 542B | `692f8730` |
| [tests/test_trailing_stop_target_quantile_task.py](../tests/test_trailing_stop_target_quantile_task.py) | `ML/trailing_stop_target_quantile_task.py` и train/evaluate/export wiring | ✅ | 2026-12-16 | 17KB | `329c7acb` |
| [tests/test_trailing_stop_target_task.py](../tests/test_trailing_stop_target_task.py) | `ML/trailing_stop_target_task.py` и trailing-stop export/evaluate wiring | ✅ | 2026-12-16 | 14KB | `ea6330c4` |
| [tests/test_triple_barrier_calibration.py](../tests/test_triple_barrier_calibration.py) | EV/calibration helper для Triple Barrier | ✅ | 2026-12-16 | 745B | `b5e20abc` |
| [tests/test_triple_barrier_first_touch.py](../tests/test_triple_barrier_first_touch.py) | first-touch helper для Triple Barrier разметки | ✅ | 2026-12-16 | 1KB | `58f2ba93` |
| [tests/test_triple_barrier_mt4_execution.py](../tests/test_triple_barrier_mt4_execution.py) |  |  | 2026-12-16 | 4KB | `a5e04561` |
| [tests/test_triple_barrier_training.py](../tests/test_triple_barrier_training.py) | transfer-learning kwargs для TB обучения | ✅ | 2026-12-16 | 1KB | `d46e3e22` |

## MQL

| Path | Description | Status | Modified | Size | Hash |
|------|-------------|--------|----------|------|------|
| [MT/.vscode/settings.json](../MT/.vscode/settings.json) |  |  | 2026-12-16 | 858B | `cf25dd16` |
| [MT/MQL4/.vscode/settings.json](../MT/MQL4/.vscode/settings.json) |  |  | 2026-12-16 | 917B | `41025e66` |
| [MT/MQL4/Experts/$o$imple.mq4](../MT/MQL4/Experts/$o$imple.mq4) |  |  | 2026-12-16 | 12KB | `06af5552` |
| [MT/MQL4/Include/COUNT.mqh](../MT/MQL4/Include/COUNT.mqh) |  |  | 2026-12-16 | 8KB | `2ec8513b` |
| [MT/MQL4/Include/ERRORs.mqh](../MT/MQL4/Include/ERRORs.mqh) |  |  | 2026-12-16 | 20KB | `09c555ab` |
| [MT/MQL4/Include/FUNCTIONS.mqh](../MT/MQL4/Include/FUNCTIONS.mqh) |  |  | 2026-12-16 | 18KB | `038b6541` |
| [MT/MQL4/Include/INPUT.mqh](../MT/MQL4/Include/INPUT.mqh) |  |  | 2026-12-16 | 22KB | `27ad874f` |
| [MT/MQL4/Include/MAIN.mqh](../MT/MQL4/Include/MAIN.mqh) |  |  | 2026-12-16 | 10KB | `4f526ceb` |
| [MT/MQL4/Include/MM.mqh](../MT/MQL4/Include/MM.mqh) |  |  | 2026-12-16 | 10KB | `c7d3005a` |
| [MT/MQL4/Include/ORDERS.mqh](../MT/MQL4/Include/ORDERS.mqh) |  |  | 2026-12-16 | 40KB | `fbab4671` |
| [MT/MQL4/Include/OUTPUT.mqh](../MT/MQL4/Include/OUTPUT.mqh) |  |  | 2026-12-16 | 19KB | `7ff1d32e` |
| [MT/MQL4/Include/SERVICE.mqh](../MT/MQL4/Include/SERVICE.mqh) |  |  | 2026-12-16 | 81KB | `67e9cd04` |
| [MT/MQL4/Include/StdLibErr.mqh](../MT/MQL4/Include/StdLibErr.mqh) |  |  | 2026-12-16 | 683B | `987aa510` |
| [MT/MQL4/Include/WinUser32.mqh](../MT/MQL4/Include/WinUser32.mqh) |  |  | 2026-12-16 | 17KB | `c4be55b2` |
| [MT/MQL4/Include/head_PIC.mqh](../MT/MQL4/Include/head_PIC.mqh) |  |  | 2026-12-16 | 9KB | `b5a78736` |
| [MT/MQL4/Include/iGRAPH.mqh](../MT/MQL4/Include/iGRAPH.mqh) |  |  | 2026-12-16 | 38KB | `73d71482` |
| [MT/MQL4/Include/lib_ATR.mqh](../MT/MQL4/Include/lib_ATR.mqh) |  |  | 2026-12-16 | 2KB | `e8fa3ca7` |
| [MT/MQL4/Include/lib_Flat.mqh](../MT/MQL4/Include/lib_Flat.mqh) |  |  | 2026-12-16 | 13KB | `bc1a865b` |
| [MT/MQL4/Include/lib_ML_Signal.mqh](../MT/MQL4/Include/lib_ML_Signal.mqh) | Чтение ML-сигналов из CSV, single/multi-position telemetry trading | ✅ | 2026-12-16 | 68KB | `ee3ba971` |
| [MT/MQL4/Include/lib_ML_Signal_TB.mqh](../MT/MQL4/Include/lib_ML_Signal_TB.mqh) |  |  | 2026-12-16 | 8KB | `86f9658b` |
| [MT/MQL4/Include/lib_ML_Signal_back.mqh](../MT/MQL4/Include/lib_ML_Signal_back.mqh) |  |  | 2026-12-16 | 14KB | `996e3367` |
| [MT/MQL4/Include/lib_PIC.mqh](../MT/MQL4/Include/lib_PIC.mqh) | Алгоритм формирования фракталов | ⚠️ | 2026-12-16 | 57KB | `75237554` |
| [MT/MQL4/Include/stderror.mqh](../MT/MQL4/Include/stderror.mqh) |  |  | 2026-12-16 | 9KB | `aec87c86` |
| [MT/MQL4/Include/stdlib.mqh](../MT/MQL4/Include/stdlib.mqh) |  |  | 2026-12-16 | 662B | `268bec52` |
| [MT/MQL4/Indicators/ATR.mq4](../MT/MQL4/Indicators/ATR.mq4) |  |  | 2026-12-16 | 3KB | `dd312b03` |
| [MT/MQL4/Indicators/ATR_original.mq4](../MT/MQL4/Indicators/ATR_original.mq4) |  |  | 2026-12-16 | 3KB | `efe79c20` |
| [MT/MQL4/Indicators/SpreadCollector.mq4](../MT/MQL4/Indicators/SpreadCollector.mq4) |  |  | 2026-12-16 | 3KB | `4964ffa4` |
| [MT/MQL4/Indicators/iATR.mq4](../MT/MQL4/Indicators/iATR.mq4) |  |  | 2026-12-16 | 3KB | `2053ea50` |
| [MT/MQL4/Indicators/iATRcycle.mq4](../MT/MQL4/Indicators/iATRcycle.mq4) |  |  | 2026-12-16 | 2KB | `3a5033e7` |
| [MT/MQL4/Indicators/iPIC.mq4](../MT/MQL4/Indicators/iPIC.mq4) |  |  | 2026-12-16 | 13KB | `802c9a21` |
| [MT/MQL4/Indicators/iPOC.mq4](../MT/MQL4/Indicators/iPOC.mq4) |  |  | 2026-12-16 | 7KB | `4b4df898` |
| [MT/MQL4/Indicators/iVolumeCluster.mq4](../MT/MQL4/Indicators/iVolumeCluster.mq4) |  |  | 2026-12-16 | 44KB | `db9c3442` |
| [MT/MQL4/Libraries/StdLibErr.mqh](../MT/MQL4/Libraries/StdLibErr.mqh) |  |  | 2026-12-16 | 673B | `01044c60` |
| [MT/MQL4/Libraries/WinUser32.mqh](../MT/MQL4/Libraries/WinUser32.mqh) |  |  | 2026-12-16 | 17KB | `84f99057` |
| [MT/MQL4/Libraries/stderror.mqh](../MT/MQL4/Libraries/stderror.mqh) |  |  | 2026-12-16 | 9KB | `47505e6c` |
| [MT/MQL4/Libraries/stdlib.mq4](../MT/MQL4/Libraries/stdlib.mq4) |  |  | 2026-12-16 | 19KB | `cdb0a440` |
| [MT/MQL4/Libraries/stdlib.mqh](../MT/MQL4/Libraries/stdlib.mqh) |  |  | 2026-12-16 | 648B | `5695494a` |
| [MT/MQL4/README.md](../MT/MQL4/README.md) |  |  | 2026-12-16 | 820B | `4fc86c9a` |
| [MT/MQL4/Scripts/Examples/DLL/DLLSampleTester.mq4](../MT/MQL4/Scripts/Examples/DLL/DLLSampleTester.mq4) |  |  | 2026-12-16 | 2KB | `7d447b15` |
| [MT/MQL4/Scripts/Examples/Pipes/PipeClient.mq4](../MT/MQL4/Scripts/Examples/Pipes/PipeClient.mq4) |  |  | 2026-12-16 | 3KB | `d0dbff33` |
| [MT/MQL4/Scripts/Examples/Pipes/PipeClientPure.mq4](../MT/MQL4/Scripts/Examples/Pipes/PipeClientPure.mq4) |  |  | 2026-12-16 | 4KB | `c0c67ebe` |
| [MT/MQL4/Scripts/ExportOHLC.mq4](../MT/MQL4/Scripts/ExportOHLC.mq4) |  |  | 2026-12-16 | 2KB | `134c533f` |
| [MT/MQL4/Scripts/HistoryConvertor1002.mq4](../MT/MQL4/Scripts/HistoryConvertor1002.mq4) |  |  | 2026-12-16 | 4KB | `2a904122` |
| [MT/MQL4/Scripts/MATLABLOG.mq4](../MT/MQL4/Scripts/MATLABLOG.mq4) |  |  | 2026-12-16 | 10KB | `01bef2dd` |
| [MT/MQL4/Scripts/PeriodConverter.mq4](../MT/MQL4/Scripts/PeriodConverter.mq4) |  |  | 2026-12-16 | 6KB | `b5a97900` |
| [MT/MQL4/Scripts/trade.mq4](../MT/MQL4/Scripts/trade.mq4) |  |  | 2026-12-16 | 1KB | `7c2e252f` |
| [MT/MQL4/Trash/iSIG_FALSE_BREAK.mqh](../MT/MQL4/Trash/iSIG_FALSE_BREAK.mqh) |  |  | 2026-12-16 | 3KB | `98d2d8a4` |
| [MT/MQL4/Trash/iSIG_FIRST_LEVELS.mqh](../MT/MQL4/Trash/iSIG_FIRST_LEVELS.mqh) |  |  | 2026-12-16 | 2KB | `ec173678` |
| [MT/MQL4/Trash/iSIG_FIRST_LEVELS_CONFIRM.mqh](../MT/MQL4/Trash/iSIG_FIRST_LEVELS_CONFIRM.mqh) |  |  | 2026-12-16 | 9KB | `3d047cfe` |
| [MT/MQL4/Trash/iSIG_TURTLE.mqh](../MT/MQL4/Trash/iSIG_TURTLE.mqh) |  |  | 2026-12-16 | 3KB | `1b311295` |
| [MT/MQL4/Trash/lib_PIC_old.mqh](../MT/MQL4/Trash/lib_PIC_old.mqh) |  |  | 2026-12-16 | 43KB | `59b6536b` |
| [MT/MQL4/Trash/lib_POC.mqh](../MT/MQL4/Trash/lib_POC.mqh) |  |  | 2026-12-16 | 7KB | `130bc358` |
| [MT/MQL4/Trash/lib_REZENKO.mqh](../MT/MQL4/Trash/lib_REZENKO.mqh) |  |  | 2026-12-16 | 8KB | `8128da38` |
| [MT/MQL4/Trash/lib_TRG.mqh](../MT/MQL4/Trash/lib_TRG.mqh) |  |  | 2026-12-16 | 3KB | `e676d2c4` |
| [MT/MQL4/Trash/lib_Triangle.mqh](../MT/MQL4/Trash/lib_Triangle.mqh) |  |  | 2026-12-16 | 9KB | `12350503` |
| [MT/MQL4/Trash/lib_ssss.mqh](../MT/MQL4/Trash/lib_ssss.mqh) |  |  | 2026-12-16 | 3KB | `6c2e9b73` |
| [MT/MQL5/Include/COUNT.mqh](../MT/MQL5/Include/COUNT.mqh) |  |  | 2026-12-16 | 9KB | `a4ec05b2` |
| [MT/MQL5/Include/ERRORS.mqh](../MT/MQL5/Include/ERRORS.mqh) |  |  | 2026-12-16 | 22B | `f437293a` |
| [MT/MQL5/Include/ERRORs.mqh](../MT/MQL5/Include/ERRORs.mqh) |  |  | 2026-12-16 | 22KB | `6d137677` |
| [MT/MQL5/Include/FUNCTIONS.mqh](../MT/MQL5/Include/FUNCTIONS.mqh) |  |  | 2026-12-16 | 18KB | `35827c2d` |
| [MT/MQL5/Include/INPUT.mqh](../MT/MQL5/Include/INPUT.mqh) |  |  | 2026-12-16 | 23KB | `b54be7f1` |
| [MT/MQL5/Include/MAIN.mqh](../MT/MQL5/Include/MAIN.mqh) |  |  | 2026-12-16 | 10KB | `cfd39fd0` |
| [MT/MQL5/Include/MM.mqh](../MT/MQL5/Include/MM.mqh) |  |  | 2026-12-16 | 10KB | `8b02452d` |
| [MT/MQL5/Include/MQL4Compat.mqh](../MT/MQL5/Include/MQL4Compat.mqh) |  |  | 2026-12-16 | 29KB | `c9bdfd64` |
| [MT/MQL5/Include/ORDERS.mqh](../MT/MQL5/Include/ORDERS.mqh) |  |  | 2026-12-16 | 41KB | `410f6d05` |
| [MT/MQL5/Include/OUTPUT.mqh](../MT/MQL5/Include/OUTPUT.mqh) |  |  | 2026-12-16 | 25KB | `dcfedc3a` |
| [MT/MQL5/Include/SERVICE.mqh](../MT/MQL5/Include/SERVICE.mqh) |  |  | 2026-12-16 | 81KB | `2a0fb9c1` |
| [MT/MQL5/Include/head_PIC.mqh](../MT/MQL5/Include/head_PIC.mqh) |  |  | 2026-12-16 | 9KB | `356c8df3` |
| [MT/MQL5/Include/iGRAPH.mqh](../MT/MQL5/Include/iGRAPH.mqh) |  |  | 2026-12-16 | 39KB | `f5abe888` |
| [MT/MQL5/Include/lib_ATR.mqh](../MT/MQL5/Include/lib_ATR.mqh) |  |  | 2026-12-16 | 2KB | `dcc5b590` |
| [MT/MQL5/Include/lib_Flat.mqh](../MT/MQL5/Include/lib_Flat.mqh) |  |  | 2026-12-16 | 13KB | `4536cf5c` |
| [MT/MQL5/Include/lib_ML_Signal.mqh](../MT/MQL5/Include/lib_ML_Signal.mqh) |  |  | 2026-12-16 | 49KB | `b88d8382` |
| [MT/MQL5/Include/lib_ML_Signal_TB.mqh](../MT/MQL5/Include/lib_ML_Signal_TB.mqh) |  |  | 2026-12-16 | 10KB | `96c8a9ff` |
| [MT/MQL5/Include/lib_PIC.mqh](../MT/MQL5/Include/lib_PIC.mqh) |  |  | 2026-12-16 | 56KB | `0f3624b1` |
| [MT/MQL5/Profiles/Agents/metaeditor-default.md](../MT/MQL5/Profiles/Agents/metaeditor-default.md) |  |  | 2026-12-16 | 11KB | `055d51de` |
| [MT/MQL5/Profiles/Agents/metatrader-default.md](../MT/MQL5/Profiles/Agents/metatrader-default.md) |  |  | 2026-12-16 | 11KB | `055d51de` |
| [MT/README.md](../MT/README.md) |  |  | 2026-12-16 | 4KB | `470c4642` |

## Wiki

| Path | Description | Modified | Size | Hash |
|------|-------------|----------|------|------|
| [wiki/.archive/execution-tracks-monolith-deprecated.md](../wiki/.archive/execution-tracks-monolith-deprecated.md) |  | 2026-12-16 | 89KB | `11a5246a` |
| [wiki/README.md](../wiki/README.md) |  | 2026-12-16 | 1KB | `41ec7dc6` |
| [wiki/concepts/folded-mov-channels.md](../wiki/concepts/folded-mov-channels.md) |  | 2026-12-16 | 4KB | `04d2d382` |
| [wiki/concepts/mi-upper-bound.md](../wiki/concepts/mi-upper-bound.md) |  | 2026-12-16 | 3KB | `47271c46` |
| [wiki/concepts/signal-archetypes.md](../wiki/concepts/signal-archetypes.md) |  | 2026-12-16 | 3KB | `52a35182` |
| [wiki/index.md](../wiki/index.md) |  | 2026-12-16 | 7KB | `08b62f4e` |
| [wiki/log.md](../wiki/log.md) |  | 2026-12-16 | 83KB | `e3f1eee6` |
| [wiki/research/execution-tracks-direct-direction-audit.md](../wiki/research/execution-tracks-direct-direction-audit.md) |  | 2026-12-16 | 7KB | `db2ea437` |
| [wiki/research/execution-tracks-early-research.md](../wiki/research/execution-tracks-early-research.md) |  | 2026-12-16 | 5KB | `8d497df0` |
| [wiki/research/execution-tracks-entry-path-v1.md](../wiki/research/execution-tracks-entry-path-v1.md) |  | 2026-12-16 | 21KB | `ed6e7d2e` |
| [wiki/research/execution-tracks-live-safe-audit.md](../wiki/research/execution-tracks-live-safe-audit.md) |  | 2026-12-16 | 11KB | `d9a70550` |
| [wiki/research/execution-tracks-overview.md](../wiki/research/execution-tracks-overview.md) |  | 2026-12-16 | 4KB | `fecf262c` |
| [wiki/research/execution-tracks-reconciliation-plus-audit.md](../wiki/research/execution-tracks-reconciliation-plus-audit.md) |  | 2026-12-16 | 7KB | `0f145788` |
| [wiki/research/execution-tracks-reproducibility-plus-parity.md](../wiki/research/execution-tracks-reproducibility-plus-parity.md) |  | 2026-12-16 | 5KB | `1ab23523` |
| [wiki/research/execution-tracks-robustness-plus-portfolio.md](../wiki/research/execution-tracks-robustness-plus-portfolio.md) |  | 2026-12-16 | 6KB | `91183bdb` |
| [wiki/research/execution-tracks-take-skip-v2.md](../wiki/research/execution-tracks-take-skip-v2.md) |  | 2026-12-16 | 24KB | `ec105d66` |
| [wiki/research/execution-tracks-telemetry-plus-mql.md](../wiki/research/execution-tracks-telemetry-plus-mql.md) |  | 2026-12-16 | 10KB | `7b5c0cf0` |
| [wiki/research/fractal-stop-research.md](../wiki/research/fractal-stop-research.md) |  | 2026-12-16 | 143KB | `84f493d1` |
| [wiki/research/limit-order-feature-foundation.md](../wiki/research/limit-order-feature-foundation.md) |  | 2026-12-16 | 4KB | `2bea4655` |
| [wiki/research/methodology-cycle-candidate-source-v2.md](../wiki/research/methodology-cycle-candidate-source-v2.md) |  | 2026-12-16 | 3KB | `fdb94cc5` |
| [wiki/research/mi-upper-bound.md](../wiki/research/mi-upper-bound.md) |  | 2026-12-16 | 3KB | `5f8d55f9` |
| [wiki/research/mt5-execution-loop.md](../wiki/research/mt5-execution-loop.md) |  | 2026-12-16 | 7KB | `3eda4d2e` |
| [wiki/research/signal-quality-research.md](../wiki/research/signal-quality-research.md) |  | 2026-12-16 | 8KB | `a5355801` |
| [wiki/wiki.py](../wiki/wiki.py) |  | 2026-12-16 | 18KB | `ffdc3b83` |

## Agent Config

| Path | Description | Modified | Size | Hash |
|------|-------------|----------|------|------|
| [.kilocode/mcp.json](../.kilocode/mcp.json) |  | 2026-12-16 | 459B | `acd3247b` |
| [.kilocode/package-lock.json](../.kilocode/package-lock.json) |  | 2026-12-16 | 3KB | `ca4a6cad` |
| [.kilocode/rules-architect/user_rules.md](../.kilocode/rules-architect/user_rules.md) |  | 2026-12-16 | 1KB | `351b6484` |
| [.kilocode/rules-ask/user_rules.md](../.kilocode/rules-ask/user_rules.md) |  | 2026-12-16 | 1KB | `351b6484` |

## Other

| Path | Description | Modified | Size | Hash |
|------|-------------|----------|------|------|
| [.agents/promts.md](../.agents/promts.md) |  | 2026-12-16 | 7KB | `8a3eb0cc` |
| [.mimocode/plans/1781449924517-mighty-star.md](../.mimocode/plans/1781449924517-mighty-star.md) |  | 2026-12-16 | 7KB | `a2896455` |
| [.opencode/agents/reviewer.md](../.opencode/agents/reviewer.md) |  | 2026-12-16 | 4KB | `4ec43f10` |
| [.opencode/opencode.json](../.opencode/opencode.json) |  | 2026-12-16 | 105B | `bd28a1b3` |
| [.superpowers/sdd/2026-08-01-mt5-diagnostic-timing-contract/task-1-report.md](../.superpowers/sdd/2026-08-01-mt5-diagnostic-timing-contract/task-1-report.md) |  | 2026-12-16 | 4KB | `41b3a394` |
| [.superpowers/sdd/2026-08-01-mt5-diagnostic-timing-contract/task-4-report.md](../.superpowers/sdd/2026-08-01-mt5-diagnostic-timing-contract/task-4-report.md) |  | 2026-12-16 | 1KB | `156f8223` |
| [.superpowers/sdd/2026-08-01-mt5-diagnostic-timing-contract/task-5-report.md](../.superpowers/sdd/2026-08-01-mt5-diagnostic-timing-contract/task-5-report.md) |  | 2026-12-16 | 6KB | `0d3b7a63` |
| [opencode.json](../opencode.json) |  | 2026-12-16 | 184B | `45617caa` |
| [package-lock.json](../package-lock.json) |  | 2026-12-16 | 10KB | `f5f1777e` |
| [package.json](../package.json) |  | 2026-12-16 | 60B | `50d532ca` |
| [workflow/README.md](../workflow/README.md) |  | 2026-12-16 | 3KB | `3e4c3825` |
| [workflow/idea_check.md](../workflow/idea_check.md) |  | 2026-12-16 | 23KB | `ff6698df` |

