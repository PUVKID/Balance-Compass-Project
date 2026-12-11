<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../12%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round12.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround12.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 12 · Raw-input and research-code consistency

Baseline: Round 11, commit `0dd7ba84`, including its real-value and alpha repair. The eight hypotheses, fifteen evaluations, formulas, time splits and scientific thresholds remain unchanged.

| Boundary | Previous behavior | Round 12 |
| :--- | :--- | :--- |
| **Raw contract CSV** | NUL truncation; duplicate/blank headers, blank or ragged rows allowed | Reuse strict_csv on the same hashed bytes |
| **Acquisition timestamp** | Naive local time accepted | Require an explicit timezone |
| **Code consistency** | Only engine.py guarded by runner | Shared research-source/parser inventory in engine and runner |

The six new raw-input methods exposed seven failing subconditions. Four new execution methods exposed four failures.

Two source-number methods also cover float overflow rejection and normal-value preservation (one failed before repair).

After repair, all 200 tests passed in 20.785 seconds with exit 0. Normal UTF-8 and CP949 files retain string IDs 001 and 01, raw bytes and hashes.

No real-data acquisition or training was run.

The code inventory covers rentlab/**/*.py, Rust source, existing Cargo manifests/lock and existing bc-money release binaries.

It is recorded in runner state and engine result provenance.

The runner checks after ordinary execution, holdout and combined analysis; the direct engine checks before completed JSON and final output publication.

Existing manifest/engine checks and stopped-state ownership remain.

Failed direct-engine staging is cleaned; runner intermediate outputs remain associated with failed state.

These are file-byte boundary checks, not full dependency/environment, loaded-object or adversarial change-and-revert attestation.

Strict parsing does not certify contract truth or historical availability.

The 31 eligible rows missing cluster IDs, independent location truth and complete historical facility/population/rental vintages remain unresolved.

Real predictive performance is unmeasured. The 4,845,086-row audit remains a Round 8 observation and was not rerun.

No manuscript or absolute defect-free claim is made.

[Full Korean contract](../../12차/docs/12차_설계구조검증.md) · [Formulas and citations](../../12차/docs/논문_가설과_수식.md) · [Full diff](../../12차/docs/전체차이.diff).

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

### Do not score silently damaged input

**A loose parser can truncate a value or skip a row even when the file hash is correct.**

Raw contracts now use the same strict CSV contract as stored results.

| Case | Meaning | Behavior |
| :--- | :--- | :--- |
| **NUL in an amount** | Displayed value differs from raw cell | Reject before calculation |
| **Duplicate header or blank row** | Ambiguous structure | Reject instead of automatic repair |
| **Code changes during execution** | Methods could be mixed | Do not report completion |

[English project guide](levels/level1.md) · [한국어 같은 수준](../../12차/docs/차수설명.md#user-content-reading-level-1) · [Previous round at this level](round11.md#user-content-reading-level-1)


Source numbers are also rejected if conversion would produce infinity.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

### Track bytes, time and code

**Pass the exact hashed bytes to the CSV validator.**

Require a timezone on acquisition timestamps. Compare the research-code file inventory and hashes across execution boundaries.

| Connection | Check | Evidence |
| :--- | :--- | :--- |
| **Raw file to table** | NUL, headers, rows and cell counts | Raw SHA-256 and preserved string IDs |
| **Acquisition to provenance** | Explicit timezone | Not historical truth certification |
| **Code to execution** | Module and parser hashes | Failed state if changed |

[English project guide](levels/level2.md) · [한국어 같은 수준](../../12차/docs/차수설명.md#user-content-reading-level-2) · [Previous round at this level](round11.md#user-content-reading-level-2)


Source-number validation checks both Decimal finiteness and the converted float.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

### Separate input errors from execution failures

Use Python 3.12 and fixed dependencies. Build the parser with `scripts/build_rust.ps1`, then run `python -B -X utf8 -m unittest discover -s tests -v`. All 200 tests passed. Real-data training remains stopped.

| Check | Location | Observation |
| :--- | :--- | :--- |
| **Six raw-input methods** | `test_raw_input_boundaries_v12.py` | UTF-8/CP949, IDs and bytes preserved |
| **Four code-guard methods** | `test_execution_code_guard_v12.py` | Controlled mutations cannot complete |
| **Two source-number methods** | `test_source_numeric_limits_v12.py` | Reject float overflow; preserve valid values |
| **Full suite** | `unittest discover` | 200 passed; no real training |

[English project guide](levels/level3.md) · [한국어 같은 수준](../../12차/docs/차수설명.md#user-content-reading-level-3) · [Previous round at this level](round11.md#user-content-reading-level-3)


Two source-number regressions cover overflow rejection and valid formatted, integer, empty and large finite values.

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

### Share validation across execution paths

`read_manifest` reuses `input_contracts.strict_csv`. The engine and runner share `runtime.research_code_snapshot`, avoiding a guard that only checks engine.py while other research modules change.

| Module | Responsibility | Failure behavior |
| :--- | :--- | :--- |
| **engine** | Raw-byte validation and pre-publication code check | `ValueError`; staged output cleaned |
| **runtime** | Relative-path SHA-256 inventory | Detect additions, deletions and modifications |
| **experiment_runner** | Checks after each execution stage | Failed state; stop ownership preserved |

[English project guide](levels/level4.md) · [한국어 같은 수준](../../12차/docs/차수설명.md#user-content-reading-level-4) · [Previous round at this level](round11.md#user-content-reading-level-4)


`national_sources.number` checks `math.isfinite` after float conversion and preserves its integer path.

<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

### File consistency is not research validity

**Strict parsing and code-file consistency do not establish empirical validity.**

The fixed splits and hypothesis computations were reviewed against the current specification; temporal shift, selection bias and historical vintages remain limitations.

| Evidence | Established scope | Not established |
| :--- | :--- | :--- |
| **Strict CSV** | Structure of the consumed bytes | Truth of reported contracts |
| **Code inventory** | File bytes at observed boundaries | Full environment, loaded objects or temporary changes reverted |
| **200 controlled tests** | Regression and failure behavior | Real performance, location truth or absolute absence of defects |

[English project guide](levels/level5.md) · [한국어 같은 수준](../../12차/docs/차수설명.md#user-content-reading-level-5) · [Previous round at this level](round11.md#user-content-reading-level-5)

A finite Decimal can overflow the float range. Rejecting that boundary does not establish statistical validity or source truth.

The first 200-test run terminated during plotting with Windows native code -1073741819.

The unchanged-code rerun with diagnostic faulthandler passed; the cause is not established and no native-crash repair is claimed.

Original logs are retained privately for independent review.


<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Observed verification runs

| Date | Observer and scope | Result |
| :---: | :--- | :--- |
| **2026-12-02** | Original implementation, full controlled suite | **200 passed**, 20.785 seconds, exit 0 |
| **2026-12-02** | Original independent verifier, separate full controlled suite | **200 passed**, 20.511 seconds, exit 0 |
| **2026-12-02** | First implementation attempt, plotting path | Windows native exit `-1073741819` (`0xC0000005`); incomplete run |

The successful diagnostic rerun and independent run did not reproduce that native exit. **Its cause remains unresolved; no native-crash fix is claimed.** These are technical checks using controlled or synthetic inputs, not real-data acquisition, training or measured predictive performance.

The later Markdown-only formatting repair reuses these observations; it is not another full-suite execution.


<a id="h5-readable"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## H5 absolute-error comparison

The absolute-value bars are displayed inside one formula cell. The formula is unchanged from the [original hypothesis specification](../../12차/docs/논문_가설과_수식.md).

<table>
<thead><tr><th align="center">Hypothesis</th><th align="center">Effect size</th><th align="center">Unit and meaning</th></tr></thead>
<tbody><tr><td align="center"><strong>H5</strong></td><td align="left">θ₅=mean_i∈서울(|yᵢ−ŷᵢˢ,held|−|yᵢ−ŷᵢˢ,seen|)&gt;0</td><td align="left">KRW. Mean paired difference in the selected pipelines’ absolute errors on the same Seoul test contracts: held-out region minus ordinary run.</td></tr></tbody>
</table>

The selected models can differ after excluding Seoul from training, selection and calibration.

This is a pipeline-shift diagnostic, not a causal effect of holding the model fixed. Without both runs, H5 remains unmeasured.
