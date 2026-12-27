<!-- portfolio-doc-nav:start -->

[Project overview](../../README.md) · [한국어](../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&view=level&level=1)

**Reading levels** · **1 Beginner** · [2 Explorer](level2.md) · [3 Practitioner](level3.md) · [4 Advanced](level4.md) · [5 Expert](level5.md)

<!-- portfolio-doc-nav:end -->

# LEVEL 1 - Beginner

<a id="latest-research"></a>

## Research rounds 14–16

| Round | Same-level guide | Scope |
| ---: | --- | --- |
| **14** | [Saved rental-result audit](../round14.md#user-content-reading-level-1) | Eight saved CSV summaries were independently recalculated. |
| **15** | [Allocation with costs and uncertainty](../round15.md#user-content-reading-level-1) | The study compared sequential forecasts and cost-adjusted allocations across 49 industry portfolios. |
| **16** | [Comprehensive forecast and portfolio comparison](../balance16.md#user-content-reading-level-1) | The comparison covered seven model families. The three prespecified primary conditions were not met. |

<details>
<summary><strong>Historical explanations through round 13</strong></summary>

[Round 13 preparation at this level](../round13.md#user-content-reading-level-1). The archive below begins with the round 4 foundation.

[English overview](../../README.md) · [한국어](../../../docs/읽기안내/레벨1.md)

[LEVEL 2](level2.md) · [LEVEL 3](level3.md) · [LEVEL 4](level4.md) · [LEVEL 5](level5.md)

## Understand what is ready

A collected file is like a box of receipts: having the receipts does not mean a prediction has been tested.

Round 4 preserves the original fields and prepares information about nearby facilities.

The program must still establish which facility observation belongs to each contract and whether that information existed at the relevant time.

| Question | Plain-language answer | What to check |
| :--- | :--- | :--- |
| **What enters the study?** | Lease-contract rows and separately sourced facility records | Original source, row count and file fingerprint |
| **What would come out?** | Separate deposit/rent predictions and ranges | At Round 4, real-data training was paused and no measured results were available |
| **How is accuracy read?** | MAE is the average absolute difference between predicted and actual amounts | A small average does not make every individual prediction correct |
| **Why show a range?** | An interval expresses uncertainty around the prediction | Read inclusion rate together with interval width |

Start with the status table, then read the round at this same level. Treat missing results as unavailable; they are not zero.

A facility-data download is not a verified link to a home, and a current facility list does not prove its historical state.

[Round 4 at this level](../round4.md#user-content-reading-level-1) · [Round 4 source](../../../4차/)

| Earlier round | Same-level detail |
| ---: | :---: |
| 1 | [Round 1 · English](../round1.md#user-content-reading-level-1) · [Korean](../../../2차/history/1차/차수설명.md#user-content-reading-level-1) |
| 2 | [Round 2 · English](../round2.md#user-content-reading-level-1) · [Korean](../../../2차/docs/차수설명.md#user-content-reading-level-1) |
| 3 | [Round 3 · English](../round3.md#user-content-reading-level-1) · [Korean](../../../3차/docs/차수설명.md#user-content-reading-level-1) |

## Round 5 · Data Acquisition

| Focus | Current behavior | Boundary |
| :--- | :--- | :--- |
| **Collected information** | Six population years, earlier policy-rate decisions, and current apartment information | A download is not a tested price prediction |

[Round 5 at this level](../round5.md#user-content-reading-level-1) · [Round 5 source](../../../5차/)

Revision 6 adds persisted-result, dashboard consistency and facility eligibility validation. Revision 6 is available in Korean and English. Real training remains stopped and paper outcomes are unmeasured. [Revision 6](../../../6차/docs/차수설명.md#user-content-reading-level-1).

## Round 6 · Prediction Integrity

| Focus | Current behavior | Boundary |
| :--- | :--- | :--- |
| **Prediction and facility integrity** | Validate identities, splits, modes, Seoul comparisons and hash-bound facility reports | 145 technical checks do not establish measured hypothesis results or historical facility truth |

[Round 6 at this level](../round6.md#user-content-reading-level-1) · [Round 6 source](../../../6차/)

Revision 7 adds strict CSV/feature input validation, frozen-condition evidence and a model-free preflight CLI. It is available in Korean and English. Real training remains stopped and measured paper outcomes are unavailable. [Revision 7](../../../7차/docs/차수설명.md#user-content-reading-level-1).

## Round 7 · Input Integrity

| Focus | Current checks | Boundary |
| :--- | :--- | :--- |
| **Input and inference integrity** | Strict CSV, complete feature observations, fixed H5 methods and bootstrap evidence | Model-free preflight does not grant experiment readiness or authorize stopped training |

[Round 7 at this level](../round7.md#user-content-reading-level-1) · [Round 7 source](../../../7차/)

Revision 8 adds a full 48-month lineage audit, cluster-dependence diagnostics and partial historical-rate evidence. Round 8 is available in Korean and English. Real training is stopped; complete research approval and measured outcomes are unavailable. [Revision 8 · Korean](../../../8차/docs/차수설명.md#user-content-reading-level-1).

## Round 8 record

| Focus | Current checks | Boundary |
| :--- | :--- | :--- |
| **Input lineage and completion** | Full 48-month audit, selected manifest and post-analysis hash checks | Data integrity is not independent location truth, historical-vintage approval or measured performance |

[Round 8 at this level](../round8.md#user-content-reading-level-1) · [Round 8 source](../../../8차/)

Revision 9 validates both saved summaries before combined analysis and checks holdout calibration contract identity against the ordinary non-Seoul subset. 171 controlled tests pass; real training remains stopped. Round 9 is available in Korean and English. [Revision 9 · Korean](../../../9차/docs/차수설명.md#user-content-reading-level-1).

## Round 9 record

A result file and its saved description must tell the same story.

Before comparing the two experiments, the program checks both descriptions. A different contract cannot quietly replace a calibration example.

Different predictions are expected when a different model is trained.

| Situation | Check | Outcome |
| :--- | :--- | :--- |
| **Description and stored result disagree** | Both saved summaries | Stop before combined analysis |
| **A different contract is substituted** | Contract identity | Reject the comparison |
| **A new model predicts a different amount** | Observed contract is unchanged | Allow the comparison |

[Round 9 at this level](../round9.md#user-content-reading-level-1) · [Round 9 source](../../../9차/) · [한국어 같은 수준](../../../9차/docs/차수설명.md#user-content-reading-level-1)

## Round 10 record

Repeated table-row labels do not mean the apartments are the same.

The fix prevents one apartment’s station and line counts from overwriting another’s.

Existing contract information cannot be replaced by new feature or provenance columns.

| Situation | Meaning | Action |
| :--- | :--- | :--- |
| **Same row label, different apartment** | Separate observations | Compute each apartment separately |
| **A destination column already exists** | Existing information | Reject the join |
| **Apartment key is unknown** | Insufficient evidence | Keep missing features |

[Round 10 at this level](../round10.md#user-content-reading-level-1) · [Round 10 source](../../../10차/) · [한국어 같은 수준](../../../10차/docs/차수설명.md#user-content-reading-level-1)

## Round 11 record

Two actual values require two corresponding predictions.

Wrong shapes and missing values must not become performance scores.

| Case | Meaning | Behavior |
| :--- | :--- | :--- |
| **Two actuals and a matrix** | Ambiguous pairing | Reject two-dimensional input |
| **Empty or NaN values** | Insufficient calculation input | Reject before scoring |
| **Negative radius** | Invalid interval | Reject the calculation |

[Round 11 at this level](../round11.md#user-content-reading-level-1) · [한국어 같은 수준](../../../11차/docs/차수설명.md#user-content-reading-level-1) · [Round 11 source](../../../11차/)

<div id="round12-record"></div>

## Round 12 record

A loose parser can truncate a value or skip a row even when the file hash is correct.

Raw contracts now use the same strict CSV contract as stored results.

| Case | Meaning | Behavior |
| :--- | :--- | :--- |
| **NUL in an amount** | Displayed value differs from raw cell | Reject before calculation |
| **Duplicate header or blank row** | Ambiguous structure | Reject instead of automatic repair |
| **Code changes during execution** | Methods could be mixed | Do not report completion |

[Round 12 at this level](../round12.md#user-content-reading-level-1) · [한국어 같은 수준](../../../12차/docs/차수설명.md#user-content-reading-level-1) · [Round 12 source](../../../12차/)

Source numbers are also rejected if conversion would produce infinity.

<a id="latest-round13"></a>

## Round 13 · Research preparation

The study asks about prediction errors, interval reliability and changes across time and regions.

Preparation checks data and execution without running real training.

| Area | Condition or behavior | Boundary |
| :--- | :--- | :--- |
| **Data audit** | Verify rows and lineage against downloaded bytes | Not measured predictive performance |
| **31 unknown clusters** | Building identity lacks evidence | Do not invent IDs or silently remove rows |
| **Missing evidence** | Record failure or unmeasured output | Do not turn it into zero error |

[Round 13 at this level](../round13.md#user-content-reading-level-1) · [한국어 같은 수준](../../../13차/docs/차수설명.md#user-content-reading-level-1) · [Round 13 source](../../../13차/)

Round 13 adds 1-second status checks and distinct-gradient bars based on actual completed/total units.

Unknown progress and the training stop remain explicit. Separate UI logic checks:22 passed; desktop observed; mobile viewport not tested.

</details>
