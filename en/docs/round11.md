# Round 11 · Performance calculation boundaries

Baseline: Round 10, readability revision 72e66d507. The eight hypotheses, fifteen evaluations, formulas, time splits and scientific thresholds remain unchanged. Real-data training stays stopped.

| Trigger | Previous result | Repair |
|---|---|---|
| Actuals [100,200], predictions [[100],[200]] | Broadcasting produced MAE 50 and RMSE 70.710678 | Require matching nonempty vectors |
| Empty or nonfinite arrays | NaN scores | Reject before calculation |
| Radius −10 | Width −20, score380 | Finite nonnegative scalar radius |
| Invalid alpha or residual dimensions | Undefined or ambiguous calculation | Validate alpha and residual vector |
| 1e308 minus −1e308 | Infinite error | Reject arithmetic overflow |

Five initial regression methods exposed eleven failures and four errors before repair; a further overflow test failed before its repair. The initial full-suite attempt lacked the local Rust binary and failed with two failures and nineteen errors; the parser was rebuilt from the current source. All 184 tests are required after repair. For actuals100/200/300, predictions90/210/300 and radius10, expected MAE=20/3, RMSE=sqrt(200/3), coverage=1, width=20, interval score=20. Empty residuals still return None; radius0 is valid. No input arrays are mutated.

The 31 eligible rows without cluster IDs, independent location truth and complete contract-time facility/population/rental vintages remain unresolved. Real performance is unmeasured. The 4,845,086-row audit is a Round8 observation, not rerun here. No complete manuscript or absolute defect-free claim is made. [Full Korean contract](../../11차/docs/11차_성능경계검증.md) · [Formulas and citations](../../11차/docs/논문_가설과_수식.md) · [Full diff](../../11차/docs/전체차이.diff).

<a id="reading-level-1"></a>

## LEVEL 1 - Beginner

### Inputs that can support a score

Two actual values require two corresponding predictions. Wrong shapes and missing values must not become performance scores.

| Case | Meaning | Behavior |
|---|---|---|
| Two actuals and a matrix | Ambiguous pairing | Reject two-dimensional input |
| Empty or NaN values | Insufficient calculation input | Reject before scoring |
| Negative radius | Invalid interval | Reject the calculation |

[English project guide](levels/level1.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-1) · [Previous round at this level](round10.md#user-content-reading-level-1)

<a id="reading-level-2"></a>

## LEVEL 2 - Explorer

### From actuals and predictions to intervals

Validate finite nonempty vectors of equal length before computing error. A missing radius leaves interval measures unmeasured; insufficient residuals still return None.

| Input | Requirement | Output |
|---|---|---|
| Actuals/predictions | Equal one-dimensional vectors | MAE/RMSE |
| Radius | None or finite nonnegative scalar | Missing interval or interval metrics |
| Residuals | Finite nonnegative vector | Fixed rank or None |

[English project guide](levels/level2.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-2) · [Previous round at this level](round10.md#user-content-reading-level-2)

<a id="reading-level-3"></a>

## LEVEL 3 - Practitioner

### Run and interpret the checks

Use Python 3.12 and fixed dependencies. Build the local Rust parser with scripts/build_rust.ps1, then run python -B -X utf8 -m unittest discover -s tests -v. The suite contains 184 tests. Real-data training remains stopped.

| Check | Location | Expected behavior |
|---|---|---|
| Six new methods | test_metric_boundaries_v11.py | Reject invalid inputs and preserve valid results |
| Full suite | 184 tests | Preserve prior behavior |
| Rust dependency | scripts/build_rust.ps1 | Build current source explicitly |

[English project guide](levels/level3.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-3) · [Previous round at this level](round10.md#user-content-reading-level-3)

<a id="reading-level-4"></a>

## LEVEL 4 - Advanced

### Validate before NumPy broadcasting

metrics validates vector dimensions, matching shapes and finite values before subtraction. conformal_radius requires a residual vector. errstate and finite-output checks reject arithmetic overflow.

| Stage | Repair | Preserved behavior |
|---|---|---|
| metrics entry | Shape, nonempty and finite checks | Original valid formulas |
| conformal_radius | One-dimensional residuals | Empty residuals return None |
| Arithmetic | Catch overflow/invalid/divide | No in-place input mutation |

[English project guide](levels/level4.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-4) · [Previous round at this level](round10.md#user-content-reading-level-4)

<a id="reading-level-5"></a>

## LEVEL 5 - Expert

### Numerical contracts and research evidence

Input validation prevents ambiguous arrays from producing misleading scores. It establishes no real predictive performance, historical availability, surveyed location accuracy, representative population or hypothesis support.

| Evidence | Established scope | Not established |
|---|---|---|
| 184 tests and direct arithmetic | Consistency for valid supplied inputs | Real prediction performance |
| ValueError boundaries | Invalid scoring inputs rejected | Absolute absence of defects |
| Unchanged stop record | No real-data training | Completed large experiment |

[English project guide](levels/level5.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-5) · [Previous round at this level](round10.md#user-content-reading-level-5)
