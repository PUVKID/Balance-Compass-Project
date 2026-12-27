<a id="round13--research-preparation-without-real-training"></a>

# Round 13 · Research preparation before model fitting

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&view=doc&file=en%2Fdocs%2Fround13.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../13%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

| Area | Observed change | Scope |
| :--- | :--- | :--- |
| **Full audit** | 48 months and 4,845,086 rows. Of these, 2,857,449 met the existing eligibility rules. | 21 original fields and lineage match downloaded snapshots |
| **External tables** | 14 CSVs and 427,418 rows, with the previous nine-field projection preserved | Not all raw responses or historical vintages |
| **Expansion** | Shared code snapshot guard before final publication | Two RED failures repaired |
| **Preparation** | Aggregate consistency and split-level feature missingness | No evidence or training approval |
| **Technical checks** | All 214 Python regression tests passed in 23.453 seconds (exit code 0). Five isolated processes each produced 10 PNGs in memory, for 50 successful renders. | Real-data model fitting and predictive performance were outside these checks. |

The eight prespecified hypotheses, 15 evaluations, formulas, scientific thresholds and splits remained in place. Primary narrative H1/H3/H5 does not reduce multiplicity.

Basic and expanded experiments are separate; expanded intervals are exploratory. Current feature snapshots are not approved historical inputs.

Cluster inference for the full test is incomplete. Cluster IDs are missing in 3 jeonse cases and 1 monthly rent case. All 31 rows with unknown clusters remain.

Independent location truth and complete historical vintages remain unproven.

The earlier native access violation was not reproduced in these checks; its root cause remains unresolved.

Real training remains stopped. No manuscript or novelty claim is made.

The [published paper by Barber et al. (2023)](https://doi.org/10.1214/23-AOS2276) and its [author preprint, version 5](https://arxiv.org/abs/2202.13415v5) provide context for evaluating intervals when data change over time. Round 13 planned to measure coverage with the existing split-conformal method. It did not implement the paper’s method or measure coverage in a real training run.

[Full Korean preparation contract](../../13차/docs/13차_연구준비.md) · [Related work and source links](../../13차/docs/13차_문헌비교.md) · [Formulas](../../13차/docs/논문_가설과_수식.md) · [Full diff](../../13차/docs/전체차이.diff)

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Next round: 14](round14.md#user-content-reading-level-1)

### Understand what this study can establish

The study asks about prediction errors, interval reliability and changes across time and regions.

Preparation checks data and execution without running real training.

| Area | Condition or behavior | Boundary |
| :--- | :--- | :--- |
| **Data audit** | Verify rows and lineage against downloaded bytes | Not measured predictive performance |
| **31 unknown clusters** | Building identity lacks evidence | Do not invent IDs or silently remove rows |
| **Missing evidence** | Record failure or unmeasured output | Do not turn it into zero error |

[Common evidence and limits](../../13차/docs/13차_연구준비.md) · [English project guide](levels/level1.md) · [한국어 같은 수준](../../13차/docs/차수설명.md#user-content-reading-level-1) · [Previous round](round12.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Next round: 14](round14.md#user-content-reading-level-2)

### Connect basic and expanded experiments

The fixed eight-hypothesis experiment and external-feature comparisons have different roles.

Acquiring a current source does not establish its historical availability.

| Area | Condition or behavior | Boundary |
| :--- | :--- | :--- |
| **Basic experiment** | Contract features, observed deposit, fixed splits | Eight hypotheses and fifteen evaluations retained |
| **Expanded experiment** | Building, access, population and market groups | Exploratory intervals; qualified features required |
| **Join diagnostics** | Same rows, publication cutoff, missingness by split | Preserve denominators |

[Common evidence and limits](../../13차/docs/13차_연구준비.md) · [English project guide](levels/level2.md) · [한국어 같은 수준](../../13차/docs/차수설명.md#user-content-reading-level-2) · [Previous round](round12.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Next round: 14](round14.md#user-content-reading-level-3)

### Inspect preparation without training

Build Rust, run the regression suite, then use `research_readiness --audit --output` on an existing audit report. It validates aggregates and creates a new report; it does not fit a model.

| Area | Condition or behavior | Boundary |
| :--- | :--- | :--- |
| **Repeated full audit** | 48 months and 4,845,086 rows | 2,857,449 eligible and31 unknown clusters preserved |
| **Readiness report** | Exit code 2 when evidence gaps remain | Not training approval |
| **Regression suite** | 214 tests in 23.453 seconds (exit 0) | Synthetic/controlled checks, not real performance |

[Common evidence and limits](../../13차/docs/13차_연구준비.md) · [English project guide](levels/level3.md) · [한국어 같은 수준](../../13차/docs/차수설명.md#user-content-reading-level-3) · [Previous round](round12.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Next round: 14](round14.md#user-content-reading-level-4)

### Guard expansion and inspect join coverage

The expansion path now shares `research_code_snapshot` at entry and before publication. The preparation module checks aggregate consistency and feature joins independently of fitting.

| Area | Condition or behavior | Boundary |
| :--- | :--- | :--- |
| **Expansion guard** | Python/Rust/existing parser files | Clean staging on mutation; do not publish final output |
| **Aggregate validator** | Eight splits and all row/cluster denominators | Reject partial, nonfinite, boolean or inconsistent counts |
| `inspect_join` | As-of filter and target/split missingness | Does not certify source history or linkage truth |

[Common evidence and limits](../../13차/docs/13차_연구준비.md) · [English project guide](levels/level4.md) · [한국어 같은 수준](../../13차/docs/차수설명.md#user-content-reading-level-4) · [Previous round](round12.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Next round: 14](round14.md#user-content-reading-level-5)

### Separate empirical validity from technical checks

The narrative centers H1/H3/H5 while retaining the full 15-evaluation family.

Expanded comparisons condition comparator algorithms on the full-model selection and remain exploratory.

| Area | Condition or behavior | Boundary |
| :--- | :--- | :--- |
| **Snapshot evaluation** | Historical label vintages unproven; test aggregates already inspected | No blind preregistration or live forecasting claim |
| **Cluster uncertainty** | Three jeonse and one monthly test cluster IDs unknown | No complete full-test cluster CI approval |
| **Related work and stability** | Four primary-source abstracts and 50 plot renders in five isolated processes | No novelty certification, native root-cause repair or full-load guarantee |

[Common evidence and limits](../../13차/docs/13차_연구준비.md) · [English project guide](levels/level5.md) · [한국어 같은 수준](../../13차/docs/차수설명.md#user-content-reading-level-5) · [Previous round](round12.md#user-content-reading-level-5)

Two additional join regressions reproduced internal TypeError/AttributeError for complex rent and mixed-timezone dates.

Inputs outside the supported real-number and datetime types now raise ValueError. The 214-test suite includes 12 preparation and join tests plus two expansion safeguards.

### Additional boundary and dashboard checks

Raw rent types are checked before numeric conversion so Timestamp/Timedelta and Python/NumPy date/time families cannot become nanosecond amounts.

The complete 214-test Python regression passed in 23.453s; no real-data model fitting was performed.

The dashboard checks status every 1,000ms while visible, prevents overlapping requests, aborts requests after eight seconds, and marks stale information on failure.

Browser throttling/server latency can lengthen actual intervals; polling does not refresh the underlying measurement timestamp.

Collection, normalization, target evaluation and artifact bars show actual completed/total units separately, with unknown denominators explicit and percentages below completion truncated to two decimals.

No invented training progress or location-ground-truth accuracy is shown.

Distinct gradients, labels and units are applied to progress, model-error and split-share bars.

Light/dark, single-column small-screen CSS and reduced motion are retained.

Twenty-two separate controlled JavaScript checks passed; desktop rendering, Round 13 identity, 48/48 collection, 0/2 evaluated targets, stopped status, four distinct gradients, no horizontal overflow, theme/navigation and no app warnings/errors were observed.

Rendering in a browser at small-screen sizes was untested. The 22 JavaScript checks and desktop observation were separate from the 214 Python regression tests.
