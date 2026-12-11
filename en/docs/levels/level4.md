<!-- ky-reader:start -->
<p align="center"><a href="../../README.md"><img src="../../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md">한국어</a> &nbsp; · &nbsp; <a href="level4.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&amp;view=doc&amp;file=en%2Fdocs%2Flevels%2Flevel4.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="level1.md"><img src="../../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="level2.md"><img src="../../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="level3.md"><img src="../../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="level4.md"><img src="../../../assets/ky/l4-on.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="level5.md"><img src="../../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# LEVEL 4 - Advanced

| Round | Details |
| :---: | :---: |
| **16차** | [LEVEL 4](../balance16.md#user-content-reading-level-4) |

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Latest research

| Round | Same-level explanation |
| :---: | :--- |
| **14** | [14차 · LEVEL 4](../round14.md#reading-level-4) |
| **15** | [15차 · LEVEL 4](../round15.md#reading-level-4) |


<details>
<summary><strong>Historical explanations through round 13</strong></summary>

**Latest: Round13.** [Read the current round at this level](../round13.md#reading-level-4). The Round 4 foundation below is retained for context.

[English overview](../../README.md) · [한국어](../../../docs/읽기안내/레벨4.md)

[LEVEL 1](level1.md) · [LEVEL 2](level2.md) · [LEVEL 3](level3.md) · [LEVEL 5](level5.md)

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Inspect implementation boundaries

Round 4 separates raw-input preservation, public-source acquisition, feature validation/joining, spatial feature construction and exploratory modeling.

The join must keep contract row identity and count unchanged rather than expand an ambiguous one-to-many match.

| Module boundary | Implementation | Design trade-off |
| :--- | :--- | :--- |
| `research_input` / `public_sources` | Preserve original fields and track acquired public snapshots | Collection is not historical eligibility |
| `feature_store` | Reject malformed provenance and ambiguous latest observations; track missingness and record lineage | Unmatched information remains missing |
| `spatial_features` | Haversine/BallTree straight-line distance and radius counts | These are not walking distances or historical facility availability |
| `expansion` | Select Ridge/HGB by full-information validation MAE, then hold the algorithm fixed for group-removal comparisons | All comparisons use the same eligible contracts |
| **Preprocessing** | Fit missing-value replacement and categories on training rows | Price-aggregate paths without holdout lineage are blocked |

The information-group comparison measures predictive contribution under this protocol. It does not identify a causal treatment effect.

The same input, target, contracts and algorithm are necessary to interpret differences; changing them would confound the comparison.

[Round 4 at this level](../round4.md#reading-level-4) · [Round 4 source](../../../4차/)

| Earlier round · Korean | Same-level detail |
| ---: | :---: |
| 1 | [Round 1](../../../2차/history/1차/차수설명.md#reading-level-4) |
| 2 | [Round 2](../../../2차/docs/차수설명.md#reading-level-4) |
| 3 | [Round 3](../../../3차/docs/차수설명.md#reading-level-4) |

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Round 5 · Data Acquisition

| Focus | Current behavior | Boundary |
| :--- | :--- | :--- |
| **Module boundaries** | Exact-name/time lookup, address disagreement and coordinate quarantine | Do not fabricate publication timestamps or representative points |

[Round 5 at this level](../round5.md#reading-level-4) · [Round 5 source](../../../5차/)

Revision 6 adds persisted-result, dashboard consistency and facility eligibility validation. Revision 6 is available in Korean and English. Real training remains stopped and paper outcomes are unmeasured. [Revision 6](../../../6차/docs/차수설명.md#reading-level-4).

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Round 6 · Prediction Integrity

| Focus | Current behavior | Boundary |
| :--- | :--- | :--- |
| **Prediction and facility integrity** | Validate identities, splits, modes, Seoul comparisons and hash-bound facility reports | 145 technical checks do not establish measured hypothesis results or historical facility truth |

[Round 6 at this level](../round6.md#reading-level-4) · [Round 6 source](../../../6차/)


Revision 7 adds strict CSV/feature input validation, frozen-condition evidence and a model-free preflight CLI. It is available in Korean and English. Real training remains stopped and measured paper outcomes are unavailable. [Revision 7](../../../7차/docs/차수설명.md#reading-level-4).

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Round 7 · Input Integrity

| Focus | Current checks | Boundary |
| :--- | :--- | :--- |
| **Input and inference integrity** | Strict CSV, complete feature observations, fixed H5 methods and bootstrap evidence | Model-free preflight does not grant experiment readiness or authorize stopped training |

[Round 7 at this level](../round7.md#reading-level-4) · [Round 7 source](../../../7차/)


Revision 8 adds a full 48-month lineage audit, cluster-dependence diagnostics and partial historical-rate evidence. Round 8 is available in Korean and English. Real training is stopped; complete research approval and measured outcomes are unavailable. [Revision 8 · Korean](../../../8차/docs/차수설명.md#reading-level-4).

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Round 8 record

| Focus | Current checks | Boundary |
| :--- | :--- | :--- |
| **Input lineage and completion** | Full 48-month audit, selected manifest and post-analysis hash checks | Data integrity is not independent location truth, historical-vintage approval or measured performance |

[Round 8 at this level](../round8.md#reading-level-4) · [Round 8 source](../../../8차/)


Revision 9 validates both saved summaries before combined analysis and checks holdout calibration contract identity against the ordinary non-Seoul subset. 171 controlled tests pass; real training remains stopped. Round 9 is available in Korean and English. [Revision 9 · Korean](../../../9차/docs/차수설명.md#reading-level-4).


<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Round 9 record

**combine_results validates both saved JSON summaries against returned summaries before creating the combined-analysis folder.**

Canonical JSON serialization distinguishes true from 1.

The exact validated summary bytes are preserved. write_research_results indexes calibration rows by source_row_id, so comparison is independent of ordering.

| Module contract | Comparison | Evidence |
| :--- | :--- | :--- |
| **combine_results** | Type-preserving sorted JSON serialization | Ordinary and holdout summary copies with hashes |
| **write_research_results** | Exact non-Seoul ID set, then ID alignment | Hash of each consumed calibration CSV |
| **Observation fields** | Three string fields and numeric actual amount | date, region, cluster_id, actual_won |
| **Learned outputs** | No forced equality | Different prediction_won values remain valid |

[Round 9 at this level](../round9.md#reading-level-4) · [Round 9 source](../../../9차/) · [한국어 같은 수준](../../../9차/docs/차수설명.md#reading-level-4)


<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Round 10 record

station_features resets the internal row index and restores the original index at return, including the all-missing-coordinate branch. validate_observations and join_features require string identifiers.

Before writing output, join_features checks all three generated column names for every feature.

| Module | Boundary handling | Preservation |
| :--- | :--- | :--- |
| **station_features** | Positional assignment | Restore original labels and order |
| **feature_store** | String identifier validation | No forced coercion or key merging |
| **join_features** | Feature, __record and __missing column set | Reject collisions before assignment |

[Round 10 at this level](../round10.md#reading-level-4) · [Round 10 source](../../../10차/) · [한국어 같은 수준](../../../10차/docs/차수설명.md#reading-level-4)


<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Round 11 record

`metrics` uses `_real_array` to reject complex values before conversion and `_validated_alpha` to require a finite real scalar between 0 and 1. It then validates vector dimensions, matching shapes and finite values before subtraction. `conformal_radius` requires a residual vector. `errstate` and finite-output checks reject arithmetic overflow.

| Stage | Repair | Preserved behavior |
| :--- | :--- | :--- |
| `metrics` entry | Shape, nonempty and finite checks | Original valid formulas |
| `conformal_radius` | One-dimensional residuals | Empty residuals return `None` |
| **Arithmetic** | Catch overflow/invalid/divide | No in-place input mutation |

[Round 11 at this level](../round11.md#reading-level-4) · [한국어 같은 수준](../../../11차/docs/차수설명.md#reading-level-4) · [Round 11 source](../../../11차/)


<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Round12 record

`read_manifest` reuses `input_contracts.strict_csv`. The engine and runner share `runtime.research_code_snapshot`, avoiding a guard that only checks engine.py while other research modules change.

| Module | Responsibility | Failure behavior |
| :--- | :--- | :--- |
| **engine** | Raw-byte validation and pre-publication code check | `ValueError`; staged output cleaned |
| **runtime** | Relative-path SHA-256 inventory | Detect additions, deletions and modifications |
| **experiment_runner** | Checks after each execution stage | Failed state; stop ownership preserved |

[Round 12 at this level](../round12.md#reading-level-4) · [한국어 같은 수준](../../../12차/docs/차수설명.md#reading-level-4) · [Round 12 source](../../../12차/)

`national_sources.number` checks `math.isfinite` after float conversion and preserves its integer path.


<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Latest Round13

The expansion path now shares `research_code_snapshot` at entry and before publication. The preparation module checks aggregate consistency and feature joins independently of fitting.

| Area | Condition or behavior | Boundary |
| :--- | :--- | :--- |
| **Expansion guard** | Python/Rust/existing parser files | Clean staging on mutation; do not publish final output |
| **Aggregate validator** | Eight splits and all row/cluster denominators | Reject partial, nonfinite, boolean or inconsistent counts |
| `inspect_join` | As-of filter and target/split missingness | Does not certify source history or linkage truth |

[Round13 at this level](../round13.md#reading-level-4) · [한국어 같은 수준](../../../13차/docs/차수설명.md#reading-level-4) · [Current source](../../../13차/)

Round13 adds 1-second status checks and distinct-gradient bars based on actual completed/total units.

Unknown progress and the training stop remain explicit. Separate UI logic checks:22 passed; desktop observed; mobile viewport not tested.

</details>
