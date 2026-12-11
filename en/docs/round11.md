<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../11%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round11.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround11.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 11 · Performance calculation boundaries

**Baseline: Round 10, readability revision 72e66d507.**

The eight hypotheses, fifteen evaluations, formulas, time splits and scientific thresholds remain unchanged.

Real-data training stays stopped.

| Trigger | Previous result | Repair |
| :--- | :--- | :--- |
| **Actuals [100,200], predictions [[100],[200]]** | Broadcasting produced MAE 50 and RMSE 70.710678 | Require matching nonempty vectors |
| **Empty or nonfinite arrays** | NaN scores | Reject before calculation |
| **Radius −10** | Width −20, score 380 | Finite nonnegative scalar radius |
| Invalid `alpha` or residual dimensions | Undefined or ambiguous calculation | Validate `alpha` and residual vector |
| **1e308 minus −1e308** | Infinite error | Reject arithmetic overflow |

Five initial regression methods exposed eleven failures and four errors before repair; a further overflow test failed before its repair.

The initial full-suite attempt lacked the local Rust binary and failed with two failures and nineteen errors; the parser was rebuilt from the current source.

The original 184 tests passed; the original implementation and independent runs are separate observations.

The current cross-review repair passes all **188 tests**.

For actuals `100/200/300`, predictions `90/210/300` and radius 10, expected MAE=20/3, RMSE=sqrt(200/3), coverage=1, width=20, interval score=20. Empty residuals still return `None`; radius 0 is valid. No input arrays are mutated.

The 31 eligible rows without cluster IDs, independent location truth and complete contract-time facility/population/rental vintages remain unresolved.

Real performance is unmeasured. The 4,845,086-row audit is a Round 8 observation, not rerun here.

No complete manuscript or absolute defect-free claim is made.

[Full Korean contract](../../11차/docs/11차_성능경계검증.md) · [Formulas and citations](../../11차/docs/논문_가설과_수식.md) · [Full diff](../../11차/docs/전체차이.diff).

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

### Inputs that can support a score

**Two actual values require two corresponding predictions.**

Wrong shapes and missing values must not become performance scores.

| Case | Meaning | Behavior |
| :--- | :--- | :--- |
| **Two actuals and a matrix** | Ambiguous pairing | Reject two-dimensional input |
| **Empty or NaN values** | Insufficient calculation input | Reject before scoring |
| **Negative radius** | Invalid interval | Reject the calculation |

[English project guide](levels/level1.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-1) · [Previous round at this level](round10.md#user-content-reading-level-1)

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

### From actuals and predictions to intervals

**Validate finite nonempty vectors of equal length before computing error.**

A missing radius leaves interval measures unmeasured; insufficient residuals still return None.

| Input | Requirement | Output |
| :--- | :--- | :--- |
| **Actuals/predictions** | Equal one-dimensional vectors | MAE/RMSE |
| **Radius** | `None` or finite nonnegative scalar | Missing interval or interval `metrics` |
| **Residuals** | Finite nonnegative vector | Fixed rank or `None` |

[English project guide](levels/level2.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-2) · [Previous round at this level](round10.md#user-content-reading-level-2)

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

### Run and interpret the checks

Use Python 3.12 and fixed dependencies. Build the local Rust parser with `scripts/build_rust.ps1`, then run `python -B -X utf8 -m unittest discover -s tests -v`. The original suite contains 184 tests; four added regression methods bring the current verified total to **188 tests**. Real-data training remains stopped.

| Check | Location | Expected behavior |
| :--- | :--- | :--- |
| **Original six methods** | `test_metric_boundaries_v11.py` | Reject invalid inputs and preserve valid results |
| **Four cross-review methods** | `test_metric_real_values_v11.py` | Reject complex inputs, invalid alpha shapes and conversion errors |
| **Full suite** | 188 tests | Preserve prior behavior |
| **Rust dependency** | `scripts/build_rust.ps1` | Build current source explicitly |

[English project guide](levels/level3.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-3) · [Previous round at this level](round10.md#user-content-reading-level-3)

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

### Validate before NumPy broadcasting

`metrics` uses `_real_array` to reject complex values before conversion and `_validated_alpha` to require a finite real scalar between 0 and 1. It then validates vector dimensions, matching shapes and finite values before subtraction. `conformal_radius` requires a residual vector. `errstate` and finite-output checks reject arithmetic overflow.

| Stage | Repair | Preserved behavior |
| :--- | :--- | :--- |
| `metrics` entry | Shape, nonempty and finite checks | Original valid formulas |
| `conformal_radius` | One-dimensional residuals | Empty residuals return `None` |
| **Arithmetic** | Catch overflow/invalid/divide | No in-place input mutation |

[English project guide](levels/level4.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-4) · [Previous round at this level](round10.md#user-content-reading-level-4)

<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

### Numerical contracts and research evidence

**Input validation prevents ambiguous arrays from producing misleading scores.**

It establishes no real predictive performance, historical availability, surveyed location accuracy, representative population or hypothesis support.

| Evidence | Established scope | Not established |
| :--- | :--- | :--- |
| **188 tests and prior direct arithmetic** | Consistency for valid supplied inputs | Real prediction performance |
| `ValueError` boundaries | Invalid scoring inputs rejected | Absolute absence of defects |
| **Unchanged stop record** | No real-data training | Completed large experiment |

[English project guide](levels/level5.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-5) · [Previous round at this level](round10.md#user-content-reading-level-5)


<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Cross-review repair and observed checks

| Boundary | Previously observed | Current behavior |
| :--- | :--- | :--- |
| Complex actuals, predictions, radius or residuals | Float conversion discarded the imaginary part and could produce MAE 0 | Reject complex dtypes and complex values in object arrays before conversion |
| **Nonscalar, textual or complex alpha** | Some arrays passed or raised a different exception | Require a finite real scalar strictly between 0 and 1 |
| Unrepresentable integers and failed numeric conversions | `OverflowError` or `TypeError` | Report invalid input as **`ValueError`** |

Valid real-input formulas, empty-residual `None`, zero radius and unchanged inputs are preserved. `_real_array` and `_validated_alpha` share the checks; other research and training functions are unchanged.

| Observation | Scope | Result |
| :--- | :--- | :--- |
| **Original implementation run · 2026-12-02** | Original 184 tests | Passed in 107.078 s |
| **Original independent run · 2026-11-27** | Original 184 tests | Passed in 18.063 s; not the December 2 rerun |
| **Prior controlled arithmetic** | 175 inputs, 1,050 scalar comparisons | Maximum absolute difference 2.0209699869155884e-7; not predictive performance |
| **Cross-review regression · 2026-12-02** | Four new methods | Before repair: 10 failures, 18 errors; after repair: four passed |
| **Cross-review integration · 2026-12-02** | **188 tests** | **Passed** in 88.399 s |

The integrated run used a private byte-identical copy of the public code and the existing current-round Rust executable after comparing its source and bytes.

It was not a new Rust build. Synthetic fixture fits and local HTTP tests are distinct from real-data acquisition or training, which remain stopped.

[Repair record and source fingerprints](../../11차/docs/성능경계_교차수리.json) · [Full cross-review diff](../../docs/changes/2026-12-02-round11-readable-boundaries-full.md)
