<!-- portfolio-doc-nav:start -->

[Project overview](../../README.md) · [한국어](../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&view=level&level=2)

**Reading levels** · [1 Beginner](level1.md) · **2 Explorer** · [3 Practitioner](level3.md) · [4 Advanced](level4.md) · [5 Expert](level5.md)

<!-- portfolio-doc-nav:end -->

# LEVEL 2 - Explorer

<a id="latest-research"></a>

## Research rounds 14–16

| Round | Same-level guide | Scope |
| ---: | --- | --- |
| **14** | [Saved rental-result audit](../round14.md#user-content-reading-level-2) | Eight saved CSV summaries were independently recalculated. |
| **15** | [Allocation with costs and uncertainty](../round15.md#user-content-reading-level-2) | The study compared sequential forecasts and cost-adjusted allocations across 49 industry portfolios. |
| **16** | [Comprehensive forecast and portfolio comparison](../balance16.md#user-content-reading-level-2) | The comparison covered seven model families. The three prespecified primary conditions were not met. |

<details>
<summary><strong>Historical explanations through round 13</strong></summary>

[Round 13 preparation at this level](../round13.md#user-content-reading-level-2). The archive below begins with the round 4 foundation.

[English overview](../../README.md) · [한국어](../../../docs/읽기안내/레벨2.md)

[LEVEL 1](level1.md) · [LEVEL 3](level3.md) · [LEVEL 4](level4.md) · [LEVEL 5](level5.md)

## Follow the information flow

The pipeline separates source verification, feature construction, model selection, interval calibration and final evaluation.

A file fingerprint checks whether the file is unchanged; it does not prove that the file covers every relevant contract or that its values were publicly available in the past.

| Stage | Input | Output and boundary |
| :--- | :--- | :--- |
| **Audit** | Source CSV, metadata and SHA-256 | Tracked rows and exclusion reasons; the original remains unchanged |
| **Feature preparation** | Contract key/date, facility coordinates and publication metadata | Matched features, missingness indicators and observation lineage |
| **Fit** | 2022–2023 contracts | Training-fitted preprocessing and candidate models |
| **Select / calibrate** | First / second half of 2024 | Validation-MAE selection / separate interval-calibration residuals |
| **Evaluate** | 2025 contracts | Errors, interval inclusion/width and regional summaries, once an experiment is completed |

Round 4 adds 21-column preservation and exploratory information-group comparisons. The candidate feature catalog does not mean all 62 candidates have been acquired.

Current public snapshots must not be relabeled as proven historical observations.

[Round 4 at this level](../round4.md#user-content-reading-level-2) · [Round 4 source](../../../4차/)

| Earlier round | Same-level detail |
| ---: | :---: |
| 1 | [Round 1 · English](../round1.md#user-content-reading-level-2) · [Korean](../../../2차/history/1차/차수설명.md#user-content-reading-level-2) |
| 2 | [Round 2 · English](../round2.md#user-content-reading-level-2) · [Korean](../../../2차/docs/차수설명.md#user-content-reading-level-2) |
| 3 | [Round 3 · English](../round3.md#user-content-reading-level-2) · [Korean](../../../3차/docs/차수설명.md#user-content-reading-level-2) |

## Round 5 · Data Acquisition

| Focus | Current behavior | Boundary |
| :--- | :--- | :--- |
| **Linkage units** | Contracts, region-months, complex codes and map points remain separate | 13.47% complex linkage does not prove representativeness |

[Round 5 at this level](../round5.md#user-content-reading-level-2) · [Round 5 source](../../../5차/)

Revision 6 adds persisted-result, dashboard consistency and facility eligibility validation. Revision 6 is available in Korean and English. Real training remains stopped and paper outcomes are unmeasured. [Revision 6](../../../6차/docs/차수설명.md#user-content-reading-level-2).

## Round 6 · Prediction Integrity

| Focus | Current behavior | Boundary |
| :--- | :--- | :--- |
| **Prediction and facility integrity** | Validate identities, splits, modes, Seoul comparisons and hash-bound facility reports | 145 technical checks do not establish measured hypothesis results or historical facility truth |

[Round 6 at this level](../round6.md#user-content-reading-level-2) · [Round 6 source](../../../6차/)

Revision 7 adds strict CSV/feature input validation, frozen-condition evidence and a model-free preflight CLI. It is available in Korean and English. Real training remains stopped and measured paper outcomes are unavailable. [Revision 7](../../../7차/docs/차수설명.md#user-content-reading-level-2).

## Round 7 · Input Integrity

| Focus | Current checks | Boundary |
| :--- | :--- | :--- |
| **Input and inference integrity** | Strict CSV, complete feature observations, fixed H5 methods and bootstrap evidence | Model-free preflight does not grant experiment readiness or authorize stopped training |

[Round 7 at this level](../round7.md#user-content-reading-level-2) · [Round 7 source](../../../7차/)

Revision 8 adds a full 48-month lineage audit, cluster-dependence diagnostics and partial historical-rate evidence. Round 8 is available in Korean and English. Real training is stopped; complete research approval and measured outcomes are unavailable. [Revision 8 · Korean](../../../8차/docs/차수설명.md#user-content-reading-level-2).

## Round 8 record

| Focus | Current checks | Boundary |
| :--- | :--- | :--- |
| **Input lineage and completion** | Full 48-month audit, selected manifest and post-analysis hash checks | Data integrity is not independent location truth, historical-vintage approval or measured performance |

[Round 8 at this level](../round8.md#user-content-reading-level-2) · [Round 8 source](../../../8차/)

Revision 9 validates both saved summaries before combined analysis and checks holdout calibration contract identity against the ordinary non-Seoul subset. 171 controlled tests pass; real training remains stopped. Round 9 is available in Korean and English. [Revision 9 · Korean](../../../9차/docs/차수설명.md#user-content-reading-level-2).

## Round 9 record

Start with ordinary calibration contracts and remove Seoul.

The remaining source-row IDs must exactly match the holdout calibration set. Match the observed amount, date, region and apartment-cluster ID for each contract.

Row order and model predictions may differ.

| Data transition | Must remain the same | May differ |
| :--- | :--- | :--- |
| **Ordinary calibration to non-Seoul subset** | Complete set of remaining row IDs | Row order |
| **Ordinary to holdout observations** | Amount, date, region and cluster | Model prediction |
| **Saved summary to preserved copy** | JSON values, types and validated bytes | Filename for the analysis result |

[Round 9 at this level](../round9.md#user-content-reading-level-2) · [Round 9 source](../../../9차/) · [한국어 같은 수준](../../../9차/docs/차수설명.md#user-content-reading-level-2)

## Round 10 record

A source-row ID identifies a contract; a cluster ID identifies an apartment; the DataFrame index is only a row label.

String keys 01 and 1 remain distinct. Numeric 1 is not silently converted into string 1 for matching.

| Transition | Check | Result |
| :--- | :--- | :--- |
| **Contract to observation** | Exact string key | Match only identical keys |
| **Apartment to spatial arithmetic** | Unique cluster ID and coordinates | Ignore duplicate row labels internally |
| **Feature to output** | Value, source and missingness columns | Reject any existing-column collision |

[Round 10 at this level](../round10.md#user-content-reading-level-2) · [Round 10 source](../../../10차/) · [한국어 같은 수준](../../../10차/docs/차수설명.md#user-content-reading-level-2)

## Round 11 record

Validate finite nonempty vectors of equal length before computing error.

A missing radius leaves interval measures unmeasured; insufficient residuals still return None.

| Input | Requirement | Output |
| :--- | :--- | :--- |
| **Actuals/predictions** | Equal one-dimensional vectors | MAE/RMSE |
| **Radius** | `None` or finite nonnegative scalar | Missing interval or interval `metrics` |
| **Residuals** | Finite nonnegative vector | Fixed rank or `None` |

[Round 11 at this level](../round11.md#user-content-reading-level-2) · [한국어 같은 수준](../../../11차/docs/차수설명.md#user-content-reading-level-2) · [Round 11 source](../../../11차/)

<div id="round12-record"></div>

## Round 12 record

Pass the exact hashed bytes to the CSV validator.

Require a timezone on acquisition timestamps. Compare the research-code file inventory and hashes across execution boundaries.

| Connection | Check | Evidence |
| :--- | :--- | :--- |
| **Raw file to table** | NUL, headers, rows and cell counts | Raw SHA-256 and preserved string IDs |
| **Acquisition to provenance** | Explicit timezone | Not historical truth certification |
| **Code to execution** | Module and parser hashes | Failed state if changed |

[Round 12 at this level](../round12.md#user-content-reading-level-2) · [한국어 같은 수준](../../../12차/docs/차수설명.md#user-content-reading-level-2) · [Round 12 source](../../../12차/)

Source-number validation checks both Decimal finiteness and the converted float.

<a id="latest-round13"></a>

## Round 13 · Research preparation

The fixed eight-hypothesis experiment and external-feature comparisons have different roles.

Acquiring a current source does not establish its historical availability.

| Area | Condition or behavior | Boundary |
| :--- | :--- | :--- |
| **Basic experiment** | Contract features, observed deposit, fixed splits | Eight hypotheses and fifteen evaluations retained |
| **Expanded experiment** | Building, access, population and market groups | Exploratory intervals; qualified features required |
| **Join diagnostics** | Same rows, publication cutoff, missingness by split | Preserve denominators |

[Round 13 at this level](../round13.md#user-content-reading-level-2) · [한국어 같은 수준](../../../13차/docs/차수설명.md#user-content-reading-level-2) · [Round 13 source](../../../13차/)

Round 13 adds 1-second status checks and distinct-gradient bars based on actual completed/total units.

Unknown progress and the training stop remain explicit. Separate UI logic checks:22 passed; desktop observed; mobile viewport not tested.

</details>
