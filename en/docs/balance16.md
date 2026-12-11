<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../README.md">한국어 홈</a> &nbsp; · &nbsp; <a href="balance16.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&amp;view=doc&amp;file=en%2Fdocs%2Fbalance16.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Comprehensive comparison of financial forecasts and portfolios after costs

[LEVEL 1](#user-content-reading-level-1) · [LEVEL 2](#user-content-reading-level-2) · [LEVEL 3](#user-content-reading-level-3) · [LEVEL 4](#user-content-reading-level-4) · [LEVEL 5](#user-content-reading-level-5)

**This explains the completed Round 16 study and its independently checked saved results.**

All 31 Korean and 32 English pages received visual review, with 4,174 displayed PDF cells checked separately.

Public-package review remains separate from actual remote publication.

One financial topic is studied through declared models, prediction intervals, trading policies, and sensitivities under the same data and timing contracts.

Candidates are not added after observing results, and favorable comparisons are not split into separate papers.

The current study and its manuscripts are the final authorized research work; no subsequent experiment is authorized.

[한국어](../../16차/README.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[LEVEL 1 · Project guide](levels/level1.md)

[같은 수준 한국어](../../16차/README.md#user-content-reading-level-1)

| Question | What the study does | Interpretation |
| :--- | :--- | :--- |
| **What is predicted?** | Daily total returns of 49 industry research portfolios | These are neither individual-stock execution records nor fills for directly tradable ETFs |
| **What is compared?** | Forecasts from seven model families and asset allocations after assumed costs | Lower forecast error does not necessarily imply better performance after costs |
| **Why use intervals?** | Measure uncertainty around a central forecast | Intervals guarantee neither future profits nor a maximum loss |
| **How is the study completed?** | Independently check the full results and assemble one bilingual manuscript with the appendix for the same study | Fit completion is separate from numerical validation and manuscript completion |

Models fit earlier observations and predict later dates. Policies use forecasts and uncertainty to determine allocations.

A separate accounting check verifies that cash and risky assets after fees reconcile with portfolio wealth.

Cost sensitivity, unfavorable comparisons, and recorded convergence warnings are reported alongside favorable results.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[LEVEL 2 · Project guide](levels/level2.md)

[같은 수준 한국어](../../16차/README.md#user-content-reading-level-2)

| Phase | Inputs and processing | Output |
| :--- | :--- | :--- |
| **Development** | Quarterly comparison of 17 candidates over 2020–2023 | A candidate for each family and a primary model family |
| **Calibration** | Process 2024–2025 forecasts and matured residuals in time order | Prediction intervals for selected models and variants |
| **Evaluation** | Declared comparisons over 2026 Q1–Q3 | Forecast, portfolio, cost, and robustness tables |
| **Independent review** | Compare saved artifacts with separate numerical calculations | Adoption or a documented numerical discrepancy |

Responses from earlier 2026 quarters may enter subsequent quarterly training once sufficiently mature.

The entire year is therefore not a single fixed holdout permanently excluded from training.

Earlier normalization may have parsed the full period, and earlier human viewing is unknown.

Those limitations remain part of the report.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[LEVEL 3 · Project guide](levels/level3.md)

[같은 수준 한국어](../../16차/README.md#user-content-reading-level-3)

| Fixed scope | Declared values | Evidence to inspect |
| :--- | :--- | :--- |
| **Models** | Mean, Ridge, Elastic Net, HGB, Random Forest, Extra Trees, and MLP; 17 candidates in total | The complete 17-candidate development table |
| **Fit budget** | 272 development + 176 calibration + 66 evaluation = 514 external fits | Separate new/reused counters and 514 job receipts |
| **Prediction contexts** | 42 contexts spanning base families and feature, window, and seed variants | Point, interval, industry, and date tables |
| **Policy comparisons** | Nine policies, costs of 0/1/5/10/25 bp, cadences of 1/5/21 trading dates, and declared contexts | All 5,670 rows with shared-path aliases identified |
| **Primary settings** | Cost 5 bp, cadence five trading dates, interval alpha 0.1 | Primary comparisons and sensitivity tables |
| **Inference** | Three primary effects, 20-date blocks, 9,999 draws; auxiliary blocks of 10/40 dates | Family adjustment and checks of signs and units |

Do not restart the completed run in the name of reproduction.

Commands, data acquisition, rights, runtime requirements, and checkpoint restoration instructions must match the final approved public package.

Local paths and private artifacts must not be presented as links available from a public repository.

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[LEVEL 4 · Project guide](levels/level4.md)

[같은 수준 한국어](../../16차/README.md#user-content-reading-level-4)

| Component | Core contract | Failure boundary to check separately |
| :--- | :--- | :--- |
| **Timing** | Signal i → execution i+1 → target return i+2 | Immature responses entering training or calibration |
| **Preprocessing** | Training-only scalers as specified for each model | Evaluation observations influencing fitting or selection |
| **Accounting** | Implicit transaction-cost equation and self financing after costs | Inconsistent cash, risky assets, fees, or bankruptcy handling |
| **Policy** | Decide whether to trade at signal time; calculate quantities and fees at execution | Using a future execution price to change the signal-time decision |
| **Checkpoints** | Restore matching inputs, model, and settings while skipping the fit | Treating progress counters as evidence of model restoration |
| **Warnings** | Preserve original warning text, categories, and training boundaries | Interpreting no recorded warning as proof of convergence or actual iteration counts |

Industry volatility and market-volatility subgroup definitions differ. Interval normalization uses the industry's 21-observation standard deviation with ddof=1.

Subgroups use the 21-observation standard deviation of equal-weight market returns with ddof=0.

Code descriptions and manuscript text must preserve the distinction.

<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[LEVEL 5 · Project guide](levels/level5.md)

[같은 수준 한국어](../../16차/README.md#user-content-reading-level-5)

| Claim or evidence | Supported interpretation | Excluded interpretation |
| :--- | :--- | :--- |
| **514 fits** | Completeness of the declared external model calls | Internal optimizer iterations or overall research completion |
| **5,670 rows** | Reporting completeness for declared policies, contexts, and sensitivities | 5,670 independent confirmatory hypotheses |
| **Residual-based intervals** | Observed coverage, width, and interval-score comparisons | Simultaneous coverage guarantees for dependent dates and 49 industries |
| **Block bootstrap** | Uncertainty conditional on fixed saved paths | Uncertainty from repeating the entire model-selection and refitting process |
| **Current-vintage data** | Timing contracts based on economic observation dates | Certification of historical release times or point-in-time availability |
| **One comprehensive paper** | Complete reporting of a declared finite scope | Exhaustive exploration of every possible model or strategy |

Rights to redistribute source data require separate verification. Current-vintage research portfolios are not equated with actual investment products.

Dataset reuse and comparison of many models do not, by themselves, establish novelty.

After numerical validation, effect sizes, uncertainty, null findings, and unfavorable results belong to the same research version.

Unpublished manuscript bodies and PDFs remain private.


<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Observed results and decisions

| Primary effect | Estimate | Family-adjusted conditional interval | Prespecified condition |
| :--- | :--- | :--- | :--- |
| **Band − AI mean daily net return** | −0.733 bp/day | [−2.756, 0.927] bp/day | Positive improvement not established |
| **AI − Band ES95** | −6.740 bp | [−23.835, 2.083] bp | Band risk reduction not established |
| **Coverage − 90%** | −0.641 pp | [−2.922, 1.528] pp | Equivalence requiring the entire interval inside (−2, 2) pp not met |

The primary model is Extra Trees, chosen among non-mean machine-learning families using development MAE; the selected policy strength is λ=0.05.

Primary conditions are 5 bp cost, five-trading-date rebalancing and normalized252 intervals.

The mean baseline had lower development MAE, which is retained rather than interpreted as machine-learning superiority.

Failure to meet these conditions proves neither an exactly zero effect nor universal policy inferiority.

Rounded displays do not change the original decisions.

All 514 external fits were new, with zero reused fits. The 5,670 rows refer to 4,380 unique accounting paths and 42 prediction contexts.

There are 103 warning records across 514 receipts: 49 Elastic Net and 54 MLP warnings.

The saved-result audit made 225,795 checks; the separate private eleven-CSV transcription review compared 668,421 cells.

These are distinct scopes and certify neither real executions, hardware, point-in-time data nor redistribution rights.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Public code and reproducibility limits

| Public component | Location | Boundary |
| :--- | :--- | :--- |
| **Research implementation** | [bandlab](../../16차/bandlab), [base modules](../../16차/baseline15) | Original source bytes from the frozen execution |
| **Entry points** | [run_comprehensive.py](../../16차/run_comprehensive.py), [prepare_inputs.py](../../16차/prepare_inputs.py) | Requires a separately reviewed freeze manifest matching inputs, runtime and source digests |
| **Regression and boundary test sources** | [tests](../../16차/tests) | Separate from fitting actual market observations |
| **Previous-study comparison** | [comparison.md](../16차/comparison.md) | Different periods and designs are not merged into a performance ranking |
| **Manuscripts and complete results** | Preserved privately | Unpublished text/PDFs, raw data and models are excluded from this public package |

The actual runtime used Python 3.12.16, NumPy 2.2.6, scikit-learn 1.7.2, SciPy 1.18.1 and joblib 1.6.0. This is an archival source release; the folder without the data and execution freeze manifest does not by itself reproduce the original run. See the official [49 Industry Portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_49_ind_port.html) and [Fama/French Factors](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html) descriptions. Provider access and usage conditions require separate review.

During auditing, binary64 arithmetic order and discontinuous sum guards caused auditor discrepancies.

Failures were preserved; raw-weight and sum-guard checks were separated and independently reviewed without changing the original research source or strict trading condition.

The final saved-result audit exited 0. This does not establish bitwise-identical strict-boundary trading decisions on every machine or runtime.

Manuscript completion is separate from journal submission and publication.

Author details, conflicts, funding, data rights and submission consent require author action; no submission was performed.

Unpublished manuscript text remains private.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Manuscript status

**Writing is complete; publication remains pending.**

The 31-page Korean and 32-page English manuscripts and eleven complete appendix CSVs are preserved privately.

No journal submission or acceptance has been performed or established. Author details and submission consent require separate confirmation.

Research experiments end with this study.
