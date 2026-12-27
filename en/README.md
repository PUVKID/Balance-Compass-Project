<!-- ky-reader:start -->
<p><a href="https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project"><img alt="PUVKID" src="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/logo.svg" width="38" /></a></p>
<p><strong>Balance Compass</strong></p>
<p>Trace the analysis behind a reproducible dashboard.</p>
<p><a href="https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project">Open portfolio ↗</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&amp;view=rounds">Revisions</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&amp;view=docs">Documents</a> &nbsp;·&nbsp; <a href="../README.md">한국어</a> &nbsp;·&nbsp; <a href="README.md">English</a></p>
<p><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/Balance-Compass-Project-dark.svg" /><img alt="Prepare analysis inputs → Transform data → Compute metrics → Inspect the dashboard → Check for regressions" src="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/Balance-Compass-Project-light.svg" width="540" /></picture></p>
<p>Prepare analysis inputs → Transform data → Compute metrics → Inspect the dashboard → Check for regressions</p>
<p><strong>Reading level</strong> &nbsp; <a href="docs/levels/level1.md">1 Beginner</a> &nbsp;·&nbsp; <a href="docs/levels/level2.md">2 Explorer</a> &nbsp;·&nbsp; <a href="docs/levels/level3.md">3 Practitioner</a> &nbsp;·&nbsp; <a href="docs/levels/level4.md">4 Advanced</a> &nbsp;·&nbsp; <a href="docs/levels/level5.md">5 Expert</a></p>
<!-- ky-reader:end -->

# Balance Compass

<!-- portfolio-doc-nav:start -->

[한국어](../README.md) · [English](README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&view=rounds)

**Reading levels** · [1 Beginner](docs/levels/level1.md) · [2 Explorer](docs/levels/level2.md) · [3 Practitioner](docs/levels/level3.md) · [4 Advanced](docs/levels/level4.md) · [5 Expert](docs/levels/level5.md)

<!-- portfolio-doc-nav:end -->

[한국어](../README.md) · **English**

**Rental prediction and uncertainty-aware financial allocation.** Round 14 independently audited saved rental results. [Round 16](docs/balance16.md) extends the 49-industry study from round 15 and evaluates forecast performance and net-of-cost allocations separately.

| Round | Research | Evidence and limit |
| ---: | :--- | :--- |
| **[14](docs/round14.md)** | Rental data expansion | Eight saved CSV audits, no arithmetic mismatches; original supervisor failure retained |
| **[15](docs/round15.md)** | Financial allocation | 188 new fits, 260 independent comparisons; H2 superiority unsupported, H3/H4 conditional on fixed paths |
| **[16](docs/balance16.md)** | Comprehensive financial comparison | Seven model families across 42 forecast contexts; the three prespecified primary conditions were not met |

Round 16 completed the Korean and English manuscripts. The round 16 record confirms that no journal submission was made. The manuscripts remain private.

| Reading level | Round 14 | Round 15 |
| :---: | :---: | :---: |
| **LEVEL 1** | [Read](../14차/en/round14-level1.md) | [Read](../15차/en/round15-level1.md) |
| **LEVEL 2** | [Read](../14차/en/round14-level2.md) | [Read](../15차/en/round15-level2.md) |
| **LEVEL 3** | [Read](../14차/en/round14-level3.md) | [Read](../15차/en/round15-level3.md) |
| **LEVEL 4** | [Read](../14차/en/round14-level4.md) | [Read](../15차/en/round15-level4.md) |
| **LEVEL 5** | [Read](../14차/en/round14-level5.md) | [Read](../15차/en/round15-level5.md) |

[All revisions](../docs/REVISION_INDEX.md) · [English revision index](docs/REVISION_INDEX.md)

## Round 16 · comprehensive comparison

**Round 16 completed 514 external model fits and compared 42 forecast contexts.** Its 5,670 reported rows use 4,380 unique accounting paths. The three primary conditions were not met. Manuscripts are complete but unpublished and remain private. This archive does not restart research.

| Round | Files | Details | Comparison |
| :---: | :---: | :---: | :---: |
| **16** | [Source](../16차/) | [LEVEL 1–5](docs/balance16.md) | [Compare](../16차/comparison.md) |

<details>
<summary><strong>Historical research notes through round 13</strong></summary>

<a name="balance-compass-1"></a>

Round 13 prepared the study, repeated full input audits and added safeguards for expanded runs. [Read round 13 in English](docs/round13.md).

[한국어](../README.md) · **English**

Balance Compass studies **apartment lease deposits, monthly rent, and prediction-interval reliability** across time and regions in South Korea.

Deposits and monthly rent are separate targets; a monthly-rent prediction is conditional on the observed deposit, not an estimate of the causal effect of changing it.

**Status through Round 13.** The 48 monthly source files collected for 2022–2025 contained 4,845,086 rows. This is the source collection count. Real-data training was paused at that point. Synthetic checks confirmed technical behavior, and measured model performance and a completed manuscript were still pending.

| Reading level | Start here |
| :--- | :---: |
| **LEVEL 1 - Beginner** | [Open guide](docs/levels/level1.md) |
| **LEVEL 2 - Explorer** | [Open guide](docs/levels/level2.md) |
| **LEVEL 3 - Practitioner** | [Open guide](docs/levels/level3.md) |
| **LEVEL 4 - Advanced** | [Open guide](docs/levels/level4.md) |
| **LEVEL 5 - Expert** | [Open guide](docs/levels/level5.md) |

| Material or step | Available now | Still required |
| :--- | :--- | :--- |
| **Contract input** | Original 21 columns, row/source lineage and integrity checks | Final eligible analysis population and experiment freeze |
| **Current facility snapshots** | 12,004 school rows, 18,376 park rows, 898 railway-station rows acquired | Verified apartment coordinates, contract linkage and historical operation records |
| **Apartment identifiers** | 307,834 downloaded rows | Reconciliation with the advertised 44,628; the file is quarantined |
| **Coordinate quality** | One anomalous park coordinate recorded | Validation before using it as a predictor |
| **National inputs** | Population 2020–2025 (21,156 region-months), policy-rate history (63 changes), KAPT information (21,805 codes) | Historical vintages, mortgage rates, inflation, price indices and unsold housing |
| **Current complex linkage** | 387,989 source-new contracts across 3,162 complex codes (~13.47%) | Manual accuracy checks and unmatched-sample bias; no nationwide representativeness claim |
| **Current map** | 21,207 valid unique points among 22,641 codes | Quarantined conflicts/missing/invalid coordinates; facility integration outstanding |
| **Modeling** | Eight existing hypotheses and 15 evaluations retained | Resource checks, frozen experiment and explicitly authorized real training |

## Research rounds

| Research round | Scope | Detailed source | Comparison |
| ---: | :--- | :--- | :--- |
| 1 | Initial design and Rust money parser; no Python pipeline or dashboard yet | [Round 1 · English](docs/round1.md) · [Round 1 · Korean](../2차/history/1차/차수설명.md) | [Initial scope · Korean](../2차/history/1차/차수설명.md) |
| 2 | Local research pipeline, evaluation and read-only dashboard; nationwide experiment incomplete | [Round 2 · English](docs/round2.md) · [Round 2 · Korean](../2차/docs/차수설명.md) | [1 → 2 · Korean](../2차/docs/차수비교.md) |
| 3 | Strict inputs, target-specific summaries, locks/recovery, eight hypotheses and 15 evaluations | [Round 3 · English](docs/round3.md) · [Round 3 · Korean](../3차/docs/차수설명.md) | [2 → 3 · Korean](../3차/docs/차수비교.md) |
| 4 | Full-column preservation, public-source acquisition, time-aware feature joins and exploratory comparisons | [Round 4 · English](docs/round4.md) | [3 → 4 · Korean](../4차/docs/차수비교.md) |
| 5 | MOIS/BOK/KAPT acquisition, exact complex linkage and current-coordinate validation; training stopped | [Round 5 · English](docs/round5.md) | [4 → 5 · Korean](../5차/docs/차수비교.md) |
| 6 | Saved-prediction identity/split/mode validation, complete Seoul H5, dashboard consistency and facility eligibility | [Round 6 · English](docs/round6.md) | [5 → 6 · Korean](../6차/docs/차수비교.md) |
| 7 | Strict CSV/feature validation, fixed-condition evidence and a model-free preflight CLI; training stopped | [Round 7 · English](docs/round7.md) | [6 → 7 · Korean](../7차/docs/차수비교.md) |
| 8 | Full 48-month lineage audit, selected-manifest execution and analysis completion guards, cluster diagnostics and partial historical evidence | [Round 8 · English](docs/round8.md) | [7 → 8 · Korean](../8차/docs/차수비교.md) |
| 9 | Bind both saved summaries before combined analysis; match the exact non-Seoul calibration population and observations while allowing different predictions and row order | [Round 9 · English](docs/round9.md) | [8 → 9 · Korean](../9차/docs/차수비교.md) |
| 10 | Preserve spatial values under duplicate row labels; reject mixed identifier types and generated-column collisions | [Round 10 · English](docs/round10.md) | [9 → 10 · Korean](../10차/docs/차수비교.md) |
| 11 | Performance calculation boundaries | [Round 11 · English](docs/round11.md) · [Korean](../11차/docs/차수설명.md) | [10→11 · Korean](../11차/docs/차수비교.md) |
| 12 | Strict raw inputs and shared research-code guards | [Round 12 · English](docs/round12.md) · [Korean](../12차/docs/차수설명.md) | [11→12 · Korean](../12차/docs/차수비교.md) |
| 13 | Read-only research preparation and full re-audit | [Round 13 · English](docs/round13.md) · [Korean](../13차/docs/차수설명.md) | [12→13 · Korean](../13차/docs/차수비교.md) |

Rounds 1–3 remain in Korean and are explicitly labeled. Rounds 4–13 and the five current reading guides have English explanations.

[Round 13 source](../13차/) · [Round 13 execution and pending conditions](docs/round13.md#user-content-reading-level-3) · [Formulas and interpretation · Korean](../4차/docs/확장분석_수식과해석.md)

Revision 6 adds persisted-result, dashboard consistency and facility eligibility validation. Revision 6 is available in Korean and English. Real training remains stopped and paper outcomes are unmeasured. [Revision 6](../6차/docs/차수설명.md).

Revision 7 adds strict CSV/feature input validation, frozen-condition evidence and a model-free preflight CLI. It is available in Korean and English. Real training remains stopped and measured paper outcomes are unavailable. [Revision 7](../7차/docs/차수설명.md).

Revision 8 adds a full 48-month lineage audit, cluster-dependence diagnostics and partial historical-rate evidence. Round 8 is available in Korean and English. Real training is stopped; complete research approval and measured outcomes are unavailable. [Revision 8 · Korean](../8차/docs/차수설명.md).

Revision 9 validates both saved summaries before combined analysis and checks holdout calibration contract identity against the ordinary non-Seoul subset. 171 controlled tests pass; real training remains stopped. Round 9 is available in Korean and English. [Revision 9 · Korean](../9차/docs/차수설명.md).

| Previous revision | English | Korean | Status |
| :---: | :--- | :--- | :--- |
| **Round 9** | [Five reading levels](docs/round9.md) | [Detailed source revision](../9차/docs/차수설명.md) | 171 controlled tests; real training stopped |

| Previous revision | English | Korean | Status |
| :---: | :--- | :--- | :--- |
| **Round 10** | [Five reading levels](docs/round10.md) | [Detailed revision](../10차/docs/차수설명.md) | 178 controlled tests; real training stopped |

| Previous revision | English | Korean | Status |
| :---: | :---: | :--- | :--- |
| **Round 11** | [Five levels](docs/round11.md) | [Detailed revision](../11차/docs/차수설명.md) | **188 controlled tests** (original 184 + four added); real training stopped |

**Round 11 cross-review repair:** complex inputs, alpha shape and conversion exceptions are now checked. All **188 tests passed**. [Observed checks and repair](docs/round11.md#user-content-cross-review-repair-and-observed-checks) distinguishes the original 184-test observations from this repair.

| Previous revision | English | Korean | Status |
| :---: | :---: | :--- | :--- |
| **Round 12** | [Five levels](docs/round12.md) | [Detailed revision](../12차/docs/차수설명.md) | 200 controlled tests; real training stopped |

| Revision | English | Korean | Status |
| :---: | :---: | :--- | :--- |
| **Round 13** | [Five levels](docs/round13.md) | [Detailed revision](../13차/docs/차수설명.md) | 214 Python regression tests passed. Real-data training remained stopped. |

The Round 13 dashboard checks status every second and shows completed and total units. It labels unknown totals and shows when training has stopped.

Separately, all 22 JavaScript dashboard tests passed, and the display was checked in a desktop browser. Rendering in a browser at small-screen sizes was untested.

</details>
