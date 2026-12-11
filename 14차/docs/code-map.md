<!-- ky-reader:start -->
<p align="center"><a href="../../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="code-map.md">한국어</a> &nbsp; · &nbsp; <a href="../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=14%EC%B0%A8%2Fdocs%2Fcode-map.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 14차 코드 구조 · Source map

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>


| 파일 / File | 역할과 주요 진입점 / Purpose and entry points |
| :--- | :--- |
| **[rentlab/__init__.py](../rentlab/__init__.py)** | 전국 아파트 임대료 연구 엔진. |
| **[rentlab/__main__.py](../rentlab/__main__.py)** | Source and test support |
| **[rentlab/acquire.py](../rentlab/acquire.py)** | 공식 전국 월별 CSV를 순차 취득하고 원본을 보존한 채 학습 칼럼을 추출한다. |
| **[rentlab/bulk_sources.py](../rentlab/bulk_sources.py)** | 공식 무인증 ZIP 원본 취득과 CSV 구조 검사. 특징·역사 판본·학습 승인 아님. |
| **[rentlab/collection_settlement.py](../rentlab/collection_settlement.py)** | 완료된 원본 취득과 CSV 검사 통과를 서로 다른 분자로 정산한다. |
| **[rentlab/complex_linkage.py](../rentlab/complex_linkage.py)** | 현재 KAPT 단지 식별을 위한 보수적 연결. 과거 건물 상태를 인증하지 않음. |
| **[rentlab/count_geography.py](../rentlab/count_geography.py)** | 검토한 두 공간판의 가산 건수 연결 후보. 원계약/군집/행을 변경하지 않는다. |
| **[rentlab/derived_sources.py](../rentlab/derived_sources.py)** | Bounded SBIZ aggregate lineage checks; never certify historical availability. |
| **[rentlab/engine.py](../rentlab/engine.py)** | 스냅숏 검증, 시간 분할, 비교 모델 및 예측구간 평가. |
| **[rentlab/execution_environment.py](../rentlab/execution_environment.py)** | Actual Windows memory/disk observations and loaded native pool limits. |
| **[rentlab/expansion.py](../rentlab/expansion.py)** | 확장 정보의 동일 계약 탐색적 비교와 대규모 실행 전 준비 상태. |
| **[rentlab/experiment_runner.py](../rentlab/experiment_runner.py)** | 기본은 계획만 출력하며 명시적 실행은 새 실행 폴더만 사용한다. |
| **[rentlab/facility_quality.py](../rentlab/facility_quality.py)** | 원천의 기계적 자격 검사이며 과거 운영이나 전국 목록 완전성의 증명은 별도다. |
| **[rentlab/feature_preflight.py](../rentlab/feature_preflight.py)** | 모델을 불러오거나 학습하지 않고 외부 특징 스냅숏의 입력 자격을 확인한다. |
| **[rentlab/feature_store.py](../rentlab/feature_store.py)** | 등록된 외부 수치 특징의 날짜·공표시점 결합. 계약 원행을 복제하지 않는다. |
| **[rentlab/fit_telemetry.py](../rentlab/fit_telemetry.py)** | Measure completed outer model.fit calls without changing their arguments or results. |
| **[rentlab/frozen_execution.py](../rentlab/frozen_execution.py)** | Read-only gate for the fixed v14 execution plan; never trains or creates output. |
| **[rentlab/frozen_runner.py](../rentlab/frozen_runner.py)** | Sequential v14 supervisor. Execution requires an externally hashed final freeze. |
| **[rentlab/indexed_feature_join.py](../rentlab/indexed_feature_join.py)** | Equivalent interval selection using integer ns keys; no per-query pandas filter. |
| **[rentlab/input_contracts.py](../rentlab/input_contracts.py)** | 저장 표 구조와 홀드아웃 고정 실행 조건의 공통 계약. |
| **[rentlab/kapt_coordinates.py](../rentlab/kapt_coordinates.py)** | KAPT 지도 원좌표 검증. 공식 JS의 PROJ 정의 사용; 충돌 대표점 추정 금지. |
| **[rentlab/kapt_source.py](../rentlab/kapt_source.py)** | K-apt 공개 자료실의 현재 기본정보. 원본 XLSX 보존, 연구용 열만 분리. |
| **[rentlab/national_sources.py](../rentlab/national_sources.py)** | 공식 전국 시계열 다운로드. 학습·과거 빈티지 승인 기능은 포함하지 않는다. |
| **[rentlab/owned_child.py](../rentlab/owned_child.py)** | Run one isolated Python child in an owned, kill-on-close Windows job. |
| **[rentlab/public_sources.py](../rentlab/public_sources.py)** | 공공데이터포털 표준자료의 공개 다운로드. 인증·제한 우회 없음. |
| **[rentlab/research_input.py](../rentlab/research_input.py)** | 기존 취득 기록을 검증하며 원문 전 항목을 새 연구 입력에 보존한다. |
| **[rentlab/research_metrics.py](../rentlab/research_metrics.py)** | 사전에 정한 가설에 저장된 예측을 적용한다. 이 모듈은 모델을 학습하지 않는다. |
| **[rentlab/research_protocol.py](../rentlab/research_protocol.py)** | 기존 8가설·15개 평가의 고정 분석 조건. 입력 검사가 이 조건을 완화하지 않는다. |
| **[rentlab/research_readiness.py](../rentlab/research_readiness.py)** | 전수 감사 집계의 모순과 남은 근거를 검사한다. 모델·학습 승인을 만들지 않는다. |
| **[rentlab/result_rows.py](../rentlab/result_rows.py)** | Compare actual saved prediction identities without replaying or fitting contracts. |
| **[rentlab/resume_runner.py](../rentlab/resume_runner.py)** | Resume only exploratory stages from bound, normally completed primary checkpoints. |
| **[rentlab/runtime.py](../rentlab/runtime.py)** | 프로세스 수명 잠금과 원자 상태 기록. |
| **[rentlab/sbiz_recovery.py](../rentlab/sbiz_recovery.py)** | 상권39열 단일행 중 건물명 내부의 명확한 미이스케이프 따옴표만 복원. |
| **[rentlab/source_history.py](../rentlab/source_history.py)** | 공식 과거판 목록의 식별자와 날짜를 보존한다. 등록일을 최초 공표 인증으로 간주하지 않는다. |
| **[rentlab/spatial_features.py](../rentlab/spatial_features.py)** | 신뢰된 물리역 ID의 직선거리 산술만 수행한다. |
| **[rentlab/vintage_counts.py](../rentlab/vintage_counts.py)** | 명목상 이전 판의 가산 건수 후보. 실제 공표·공간 정답·특징 자격은 승인하지 않는다. |
| **[requirements.txt](../requirements.txt)** | Source and test support |
| **[requirements_acquire.txt](../requirements_acquire.txt)** | Source and test support |
| **[run_dashboard.py](../run_dashboard.py)** | 로컬 연구 결과를 읽기 전용으로 제공한다. |
| **[rust_money/Cargo.lock](../rust_money/Cargo.lock)** | Source and test support |
| **[rust_money/Cargo.toml](../rust_money/Cargo.toml)** | Source and test support |
| **[rust_money/src/main.rs](../rust_money/src/main.rs)** | Source and test support |
| **[scripts/audit_complex_linkage.py](../scripts/audit_complex_linkage.py)** | KAPT 현재 단지와 원문 신규 계약의 주소·이름 연결 감사. 학습 없음. |
| **[scripts/audit_facility_eligibility.py](../scripts/audit_facility_eligibility.py)** | 보존된 시설 취득 스냅숏을 검사한다. 학습·다운로드·원문 수정을 수행하지 않는다. |
| **[scripts/audit_national_sources.py](../scripts/audit_national_sources.py)** | 실제 자료의 연결 자격만 감사한다. 모델을 학습하거나 입력을 승인하지 않는다. |
| **[scripts/collect_kapt_map.py](../scripts/collect_kapt_map.py)** | 공개 지도에 실제 존재하는 시도 경계만 순차 조회. 현재 응답 원문 보존. |
| **[tests/test_analysis_completion_guard.py](../tests/test_analysis_completion_guard.py)** | 통합 writer 중 입력 변경은 완료 상태로 승격하지 않는다. 실제 학습은 호출하지 않는다. |
| **[tests/test_atomic_retry_v14.py](../tests/test_atomic_retry_v14.py)** | `AtomicRetryTests`, `test_transient_windows_reader_lock_retried`, `test_persistent_permission_failure_bounded_and_old_preserved`, `replace` |
| **[tests/test_bulk_sources_v14.py](../tests/test_bulk_sources_v14.py)** | `archive`, `BulkSourceTests`, `parser`, `test_utf8_and_cp949_member_counts`, `test_reject_wrong_width`, `test_reject_missing_and_duplicate_header`, `test_reject_unsafe_and_duplicate_member_names`, `test_no_csv_or_bad_archive_is_not_validated`, `test_zero_rows_and_size_budget_rejected`, `test_unicode_extra_member_copies_by_verified_index` |
| **[tests/test_collection_settlement_v14.py](../tests/test_collection_settlement_v14.py)** | `SettlementTests`, `record`, `test_download_and_csv_denominators_separate`, `test_no_quarantine_is_completed`, `test_invalid_or_duplicate_records_rejected` |
| **[tests/test_complex_linkage.py](../tests/test_complex_linkage.py)** | `source`, `ComplexLinkageTests`, `test_two_addresses_agree_with_exact_name`, `test_ambiguous_source_and_missing_key_not_guessed`, `test_features_ratio_missing_and_invalid` |
| **[tests/test_confirmatory_evidence.py](../tests/test_confirmatory_evidence.py)** | `ConfirmatoryEvidenceTests`, `summary`, `test_changed_scientific_settings_are_technical_only`, `test_display_requires_bootstrap_proof_and_frozen_conditions`, `test_percentile_ci_can_still_exclude_estimate`, `test_h6_needs_both_price_subgroup_cluster_counts` |
| **[tests/test_count_geography_v14.py](../tests/test_count_geography_v14.py)** | `CountGeographyTests`, `source`, `make`, `test_exact_tokens_and_spacing`, `test_sejong_duplicate_hierarchy`, `test_incheon_both_geographies_use_same_coarse_units`, `test_incomplete_group_never_partially_summed`, `test_incheon_group_rejects_ambiguous_source_names`, `test_alias_unmatched_and_ambiguity`, `test_nonadditive_measure_and_unreviewed_vintage_rejected` |
| **[tests/test_dashboard_consistency.py](../tests/test_dashboard_consistency.py)** | `DashboardConsistencyTests`, `rejected`, `hypothesis_fixture`, `rejected_hypothesis`, `test_regional_counts_and_unique_nonblank_regions`, `test_rmse_and_weighted_regional_mae_coverage`, `test_float_roundoff_and_unequal_regional_weights_accepted`, `test_interval_missingness_must_be_consistent`, `row`, `test_invalid_hypothesis_pairs_ci_and_decisions_rejected` |
| **[tests/test_dashboard_memory_override_v14.py](../tests/test_dashboard_memory_override_v14.py)** | `DashboardMemoryOverrideTests`, `test_user_waiver_is_visible_and_memory_does_not_block_ready`, `test_invalid_waiver_does_not_become_approval` |
| **[tests/test_dashboard_preparation_v14.py](../tests/test_dashboard_preparation_v14.py)** | Preparation facts are independent from absent model results. |
| **[tests/test_dashboard_units_v14.py](../tests/test_dashboard_units_v14.py)** | `DashboardUnitTests`, `test_model_call_progress_sanitized_and_strict_denominator`, `test_source_units_and_labels_retained_but_private_fields_not_exposed`, `test_labels_cannot_be_objects`, `test_per_source_bytes_sanitized`, `test_invalid_per_source_bytes_rejected` |
| **[tests/test_dashboard_v3.py](../tests/test_dashboard_v3.py)** | `fixture`, `DashboardTests`, `HTTPTests`, `read`, `test_valid_modes`, `test_nested_artifacts_rejected`, `test_missing_required_rejected`, `test_numbers_strict`, `test_nested_metrics_rejected`, `test_provenance_removed` |
| **[tests/test_derived_sources_v14.py](../tests/test_derived_sources_v14.py)** | `DerivedSourceTests`, `fixture`, `test_valid_derived_branches_do_not_approve_original_or_history`, `test_missing_refs_and_source_status_laundering_rejected`, `test_false_approval_and_wrong_output_metadata_rejected`, `test_actual_aggregate_semantics_even_when_all_declared_hashes_agree`, `test_corrupt_evidence_and_out_of_root_rejected`, `test_earlier_availability_and_other_feature_rejected`, `test_review_fail_and_unbound_hash_rejected`, `put` |
| **[tests/test_engine.py](../tests/test_engine.py)** | 금액·자료 보존·분할 누수·유한표본 구간의 경계 검증. |
| **[tests/test_engine_v3.py](../tests/test_engine_v3.py)** | 3차 엔진 입력과 학습기 고정 계약의 회귀 검사. |
| **[tests/test_execution_code_guard_v12.py](../tests/test_execution_code_guard_v12.py)** | `ExecutionCodeGuardV12`, `fixture`, `test_analysis_module_change_during_run_cannot_complete`, `test_analysis_module_change_during_combination_cannot_complete`, `test_unchanged_code_hashes_recorded`, `test_direct_engine_rejects_changed_analysis_code_before_publish`, `fake_run`, `combine`, `research`, `fit` |
| **[tests/test_execution_environment_v14.py](../tests/test_execution_environment_v14.py)** | Resource refusal and actual loaded native threadpool controls; no model fit. |
| **[tests/test_expansion.py](../tests/test_expansion.py)** | `ExpansionTests`, `contracts`, `observations`, `test_asof_excludes_same_day_and_preserves_unmatched`, `test_duplicate_vintage_rejected`, `test_expired_and_future_validity_excluded`, `test_rejects_target_and_nonfinite_and_missing_key`, `test_snapshot_does_not_claim_historical_availability`, `test_duplicate_contract_id_and_colliding_column_rejected`, `test_standard_page_count_and_shape` |
| **[tests/test_expansion_guard_v13.py](../tests/test_expansion_guard_v13.py)** | `ExpansionGuardV13`, `exercise`, `test_expansion_cannot_publish_mixed_code`, `test_expansion_records_unchanged_code`, `comparison` |
| **[tests/test_facility_quality.py](../tests/test_facility_quality.py)** | `school`, `FacilityQualityTests`, `qualify`, `test_park_duplicate_id_never_first_latest_or_average`, `test_rail_stale_and_line_key_not_physical_identity`, `test_future_and_missing_start_dates_preserved`, `test_future_reference_invalid_coordinates_and_inactive_school`, `test_snapshot_eligibility_not_historical_or_complete_inventory_proof`, `test_kapt_future_approval_and_unknown_reference_are_blocked`, `fixture` |
| **[tests/test_feature_boundaries_v10.py](../tests/test_feature_boundaries_v10.py)** | 실제 취득/학습 없이 식별키·원행 인덱스·생성 열 경계를 검사한다. |
| **[tests/test_feature_preflight.py](../tests/test_feature_preflight.py)** | `FeaturePreflightTests`, `test_report_fingerprints_derived_lineage_validator`, `fixture`, `test_valid_input_reports_scope_and_provenance_without_model_import`, `test_absent_and_malformed_inputs_fail_closed`, `test_cli_writes_new_report_and_does_not_overwrite`, `test_corrupt_source_and_unknown_encoding_produce_invalid_report` |
| **[tests/test_fit_telemetry_v14.py](../tests/test_fit_telemetry_v14.py)** | Tiny controlled estimators only; not a real-data experiment. |
| **[tests/test_frozen_execution_v14.py](../tests/test_frozen_execution_v14.py)** | Controlled files only: no contract replay, model fit, or external source acquisition. |
| **[tests/test_frozen_runner_v14.py](../tests/test_frozen_runner_v14.py)** | Supervisor controls use fake child operations, never real research data/models. |
| **[tests/test_input_integrity_v7.py](../tests/test_input_integrity_v7.py)** | `InputIntegrityTests`, `test_physical_feature_domains`, `test_signed_changes_and_floor_ratios_remain_valid`, `test_manifest_must_validate_full_observation_schema`, `test_duplicate_csv_headers_and_extra_cells_rejected`, `test_holdout_fixed_model_conditions_cannot_differ`, `test_missing_cluster_column_cannot_silently_downgrade_h5_identity`, `test_nul_must_not_truncate_ids_or_numbers`, `test_config_integer_fields_are_real_integers` |
| **[tests/test_kapt_coordinates.py](../tests/test_kapt_coordinates.py)** | `CoordinateTests`, `test_projection_axes_and_duplicate_point`, `test_conflicts_and_missing_not_averaged_or_zero_filled`, `test_empty_or_missing_code_rejected`, `test_snapshot_rejects_tampered_method_and_records_actual_month`, `test_snapshot_rejects_receipt_geography_mismatch` |
| **[tests/test_kapt_source.py](../tests/test_kapt_source.py)** | `fixture`, `KaptSourceTests`, `test_selected_data_preserves_codes_and_source_cells`, `test_reject_html_duplicate_code_and_formulas`, `test_negative_shared_string_reference_rejected` |
| **[tests/test_manifest_selection_v8.py](../tests/test_manifest_selection_v8.py)** | 실제 학습 없이 실행기가 선택한 입력 경로와 해시를 끝까지 추적한다. |
| **[tests/test_metric_boundaries_v11.py](../tests/test_metric_boundaries_v11.py)** | `MetricBoundariesV11`, `test_shape_mismatch_rejected`, `test_empty_and_nonfinite_rejected`, `test_invalid_interval_parameters_rejected`, `test_radius_requires_vector`, `test_overflow_rejected`, `test_valid_metrics_and_radius_unchanged` |
| **[tests/test_metric_real_values_v11.py](../tests/test_metric_real_values_v11.py)** | `MetricRealValuesV11`, `test_metrics_rejects_complex_inputs_without_truncation`, `test_conformal_rejects_complex_residuals`, `test_alpha_requires_finite_real_scalar`, `test_conversion_errors_are_value_errors` |
| **[tests/test_national_sources.py](../tests/test_national_sources.py)** | `population_payload`, `NationalSourcesTests`, `test_population_preserves_grain_and_units`, `test_population_rejects_html_partial_period_bad_counts`, `test_duplicate_code_or_ragged_rows_rejected`, `test_missing_cells_preserved_and_only_complete_months_validated`, `test_rates_parse_and_no_same_day_information`, `test_rates_reject_duplicate_dates_invalid_values_and_empty`, `test_partial_malformed_decision_is_not_silently_dropped`, `test_population_lag_exact_boundary_longest_prefix_and_no_alias` |
| **[tests/test_official_identity_v14.py](../tests/test_official_identity_v14.py)** | `OfficialIdentityTests`, `test_source_and_redirect_origin`, `info`, `test_file_and_snapshot_identity` |
| **[tests/test_owned_child_v14.py](../tests/test_owned_child_v14.py)** | Short owned Python processes only; no research training. |
| **[tests/test_raw_input_boundaries_v12.py](../tests/test_raw_input_boundaries_v12.py)** | `RawInputBoundariesV12`, `fixture`, `test_nul_rejected_before_money_normalization`, `test_duplicate_and_empty_headers_rejected`, `test_blank_rows_rejected`, `test_ragged_rows_rejected`, `test_naive_acquisition_timestamp_rejected`, `test_valid_utf8_cp949_preserve_ids_and_raw_bytes` |
| **[tests/test_research_input_validation.py](../tests/test_research_input_validation.py)** | `PersistedResearchTests`, `fixture`, `run_writer`, `test_duplicate_and_blank_source_ids_rejected_before_output`, `test_count_mismatch_and_overlapping_calibration_ids_rejected`, `test_missing_declared_csv_and_missing_count_rejected`, `test_unknown_modes_rejected`, `test_real_requires_provenance_even_without_holdout`, `test_h5_rejects_other_city_or_incomplete_seoul`, `test_valid_complete_h5_and_exact_consumed_file_hashes` |
| **[tests/test_research_metrics.py](../tests/test_research_metrics.py)** | `ResearchFormulaTests`, `test_interval_score_known_values`, `test_finite_order_statistic_and_insufficiency`, `test_composite_units_and_no_propriety_claim`, `test_eight_hypotheses_with_missing_inputs_not_zero`, `test_rejects_nonfinite_and_crossed_intervals`, `frames`, `test_known_effects_and_missing_holdout`, `test_calibration_cannot_use_test_dates`, `test_holdout_same_identifier_wrong_date_rejected` |
| **[tests/test_research_readiness_v13.py](../tests/test_research_readiness_v13.py)** | `ResearchReadinessV13`, `checker`, `fixture`, `test_missing_audit_is_blocked_without_training`, `test_complete_counts_do_not_prove_history_or_location`, `test_unknown_clusters_preserved_and_target_inference_qualified`, `test_partial_and_inconsistent_audit_rejected`, `test_invalid_count_types_and_denominators_rejected`, `test_input_not_modified_and_empty_target_not_approved`, `test_join_missingness_uses_same_rows_and_historical_cutoff` |
| **[tests/test_result_binding_v9.py](../tests/test_result_binding_v9.py)** | 원본 학습 없이 저장 요약·보정 집합의 불일치를 재현한다. |
| **[tests/test_result_rows_v14.py](../tests/test_result_rows_v14.py)** | `ResultRowsTests`, `test_duplicate_header_and_ragged_csv_rejected`, `write`, `paths`, `test_same_rows_unknown_clusters_and_seoul_subset`, `test_changed_target_region_cluster_and_ids_rejected`, `test_duplicate_missing_or_wrong_subset_rejected`, `test_unmatched_external_row_rejected` |
| **[tests/test_runtime_v3.py](../tests/test_runtime_v3.py)** | 실제 수집·학습 없는 실행 경계 회귀 검사. |
| **[tests/test_sbiz_recovery_v14.py](../tests/test_sbiz_recovery_v14.py)** | `SbizRecoveryTests`, `header`, `line`, `test_valid_quoted_commas_and_escaped_quotes_preserved`, `test_only_unescaped_inner_building_quote_repaired`, `test_broken_other_fields_rejected`, `test_ambiguous_field_boundary_and_multiline_rejected`, `test_missing_field_and_unsupported_header_rejected`, `test_encoding_probe_accepts_incomplete_terminal_character` |
| **[tests/test_source_history_v14.py](../tests/test_source_history_v14.py)** | `HistoryTests`, `html`, `test_dates_and_source_identity`, `test_inconsistent_date_rejected`, `test_ambiguous_or_missing_rejected`, `test_invalid_dates_and_non_snapshot_names` |
| **[tests/test_source_numeric_limits_v12.py](../tests/test_source_numeric_limits_v12.py)** | `SourceNumericLimitsV12`, `test_source_float_overflow_rejected`, `test_normal_and_large_finite_source_numbers_preserved` |
| **[tests/test_state_read_retry_v14.py](../tests/test_state_read_retry_v14.py)** | State access failures must be bounded, fresh, and fail closed; no training. |
| **[tests/test_store_count_feature_v14.py](../tests/test_store_count_feature_v14.py)** | `StoreCountFeatureTests`, `observation`, `test_registered_separately_and_nonnegative_integer_domain`, `contracts`, `test_retrospective_preserves_actual_zero_missing_and_row_order`, `test_strict_asof_never_uses_later_acquisition_proxy` |
| **[tests/test_telemetry_read_retry_v14.py](../tests/test_telemetry_read_retry_v14.py)** | Exercise actual supervisor poll/final telemetry readers without real models. |
| **[tests/test_user_memory_override_v14.py](../tests/test_user_memory_override_v14.py)** | `UserMemoryOverrideTests`, `policy`, `test_explicit_user_memory_waiver_allows_low_memory`, `test_default_low_memory_still_refused`, `test_waiver_does_not_waive_disk_or_invalid_observation`, `test_waiver_requires_real_boolean` |
| **[tests/test_vintage_counts_v14.py](../tests/test_vintage_counts_v14.py)** | `VintageCountTests`, `test_strictly_prior_unsorted_and_no_backfill`, `test_invalid_dates_duplicates_and_types`, `reference`, `rows`, `test_complete_group_sums_and_keeps_reference_separate`, `test_missing_component_and_name_mismatch_never_partial`, `test_empty_reference_selection_and_unknown_code`, `test_zero_and_leading_zero_preserved`, `test_bad_counts_codes_duplicate_rows_and_ambiguous_names` |
| **[web/app.js](../web/app.js)** | Source and test support |
| **[web/formulas.css](../web/formulas.css)** | Source and test support |
| **[web/formulas.html](../web/formulas.html)** | Source and test support |
| **[web/index.html](../web/index.html)** | Source and test support |
| **[web/style.css](../web/style.css)** | Source and test support |

원본 연구 코드를 보존한 공개 사본입니다. 예제 안의 `C:/a.csv`, `E:/secret`은 경로 거부·비공개 경로 숨김 검사용 가상 문자열입니다.

These are review copies of the research source. Synthetic path literals in tests exercise rejection and redaction; they are not user directories.
