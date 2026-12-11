<!-- ky-reader:start -->
<p align="center"><a href="../../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="code-map.md">한국어</a> &nbsp; · &nbsp; <a href="../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=15%EC%B0%A8%2Fdocs%2Fcode-map.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 15차 코드 구조 · Source map

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>


| 파일 / File | 역할과 주요 진입점 / Purpose and entry points |
| :--- | :--- |
| **[audit_finance_results_independent.py](../audit_finance_results_independent.py)** | 15차 저장 결과 독립 검산. 생산 financelab 함수를 import하거나 fit하지 않는다. |
| **[financelab/__init__.py](../financelab/__init__.py)** | Round15 finance research. Separate from the round14 housing population. |
| **[financelab/checkpoint.py](../financelab/checkpoint.py)** | Actual fit hook. A validated completed checkpoint skips factory and fit entirely. |
| **[financelab/costs.py](../financelab/costs.py)** | Long-only exact self-financing proportional risky-asset transaction costs. |
| **[financelab/data.py](../financelab/data.py)** | Strict reader for one explicitly selected French daily research-return block. |
| **[financelab/engine.py](../financelab/engine.py)** | Expanding quarterly prediction engine; execution authorization is external. |
| **[financelab/evaluation.py](../financelab/evaluation.py)** | Protocol1 descriptive and conditional paired-date uncertainty calculations. |
| **[financelab/evaluation_store.py](../financelab/evaluation_store.py)** | Atomic per-family evaluation receipt, explicit reuse, and partial-save refusal. |
| **[financelab/execution_gate.py](../financelab/execution_gate.py)** | Read-only fail-closed authorization and frozen-file gate. |
| **[financelab/features.py](../financelab/features.py)** | Protocol1 features at close i; target return is i+2, never i+1. |
| **[financelab/portfolio.py](../financelab/portfolio.py)** | Daily accounting. targets[t] was signalled at t-2, executed at t-1 close. |
| **[financelab/protocol.py](../financelab/protocol.py)** | Frozen-candidate preparation; no returns or performance inspected here. |
| **[financelab/result_paths.py](../financelab/result_paths.py)** | Build fixed-path intervals and strategy accounting after prediction stages. |
| **[normalize_official_data.py](../normalize_official_data.py)** | One normalization of downloaded official ZIPs; no model fitting or strategy results. |
| **[run_finance.py](../run_finance.py)** | One explicitly gated run. No schedule, retry loop, installation, or14 retraining. |
| **[tests/test_checkpoint.py](../tests/test_checkpoint.py)** | `CheckpointTests`, `test_reparse_point_and_escape_refused`, `test_hgb_real_fit_restore_skip`, `test_row_order_and_contract_changes_do_not_reuse`, `test_existing_lock_refuses_factory`, `test_real_fit_restore_skip`, `test_changed_data_cannot_reuse`, `test_corruption_refused_no_refit`, `test_user_stop_before_fit_or_restore`, `test_interrupted_save_refuses_automatic_refit` |
| **[tests/test_costs.py](../tests/test_costs.py)** | `CostTests`, `test_buy_implicit_cost`, `test_sell_to_cash`, `test_no_trade_no_fee`, `test_zero_cost`, `test_cash_identity`, `test_total_loss_not_below`, `test_cash_rf`, `test_domain`, `test_dimension` |
| **[tests/test_data.py](../tests/test_data.py)** | `DataContractTests`, `test_weighting_blocks_are_not_mixed`, `test_missing_codes_are_not_losses`, `test_minus_one_is_real_total_loss`, `test_below_total_loss_rejected`, `test_duplicate_dates_rejected`, `test_invalid_date_rejected`, `test_nonfinite_and_junk_rejected`, `test_duplicate_columns_rejected`, `test_malformed_row_does_not_silently_truncate` |
| **[tests/test_engine.py](../tests/test_engine.py)** | `EngineTests`, `test_full_plan_wiring_without_actual_fit`, `test_quarters_use_observed_target_dates`, `test_candidate_selection_excludes_unmatured_last_date`, `test_feature_bank_labels_have_exact_two_day_delay`, `FakeModel`, `fake_fit`, `predict` |
| **[tests/test_evaluation.py](../tests/test_evaluation.py)** | `EvaluationTests`, `test_finite_sample_rank_and_maturity`, `test_primary_effects_hand_calculation`, `test_circular_blocks_are_joint_date_indices`, `test_invalid_effect_panel_refused` |
| **[tests/test_evaluation_store.py](../tests/test_evaluation_store.py)** | `EvaluationStoreTests`, `test_stopped_evaluation_cannot_publish_completion`, `test_changed_finite_summary_refused`, `test_completed_evaluation_reuse_and_corruption_refusal`, `test_partial_evaluation_not_automatically_recomputed`, `test_user_stop_blocks_accounting_and_bootstrap` |
| **[tests/test_execution_gate.py](../tests/test_execution_gate.py)** | `GateTests`, `test_resume_requires_original_entire_gate_fingerprint`, `test_no_approval_no_execution`, `test_modified_source_blocks`, `test_pause_stop_and_intent_fail_closed` |
| **[tests/test_features.py](../tests/test_features.py)** | `FeaturesTests`, `setUp`, `test_future_changes_do_not_change_features`, `test_hand_windows_and_onehot`, `test_fit_boundary_purges_two_unavailable_targets`, `test_invalid_and_warmup`, `test_noninteger_time_boundaries_fail_closed` |
| **[tests/test_portfolio.py](../tests/test_portfolio.py)** | `PortfolioTests`, `test_drift_weights_rounding_does_not_create_leverage`, `test_entry_and_terminal_fees`, `test_drift_not_daily_target_reset`, `test_cash_earns_matching_rf`, `test_bankruptcy_absorbs_without_dropping_dates` |
| **[tests/test_protocol.py](../tests/test_protocol.py)** | `ProtocolTests`, `test_budget_is_fixed_before_results`, `test_selection_must_mature_at_first_calibration_origin`, `test_allocation_is_long_only_without_float_excess`, `test_bad_allocation_input_refused` |
| **[tests/test_result_paths.py](../tests/test_result_paths.py)** | `ResultPathTests`, `test_future_errors_do_not_enter_current_interval`, `test_duplicate_or_overlapping_dates_refused` |

원본 연구 코드를 보존한 공개 사본입니다. 예제 안의 `C:/a.csv`, `E:/secret`은 경로 거부·비공개 경로 숨김 검사용 가상 문자열입니다.

These are review copies of the research source. Synthetic path literals in tests exercise rejection and redaction; they are not user directories.
