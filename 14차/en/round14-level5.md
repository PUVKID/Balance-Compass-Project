<!-- ky-reader:start -->
<p align="center"><a href="../../en/README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="round14-level5.md">한국어</a> &nbsp; · &nbsp; <a href="../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&amp;view=doc&amp;file=14%EC%B0%A8%2Fen%2Fround14-level5.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="../../en/docs/levels/level1.md"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../../en/docs/levels/level2.md"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../../en/docs/levels/level3.md"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../../en/docs/levels/level4.md"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../../en/docs/levels/level5.md"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# LEVEL 5 - Expert · Rental-data expansion and saved-result audit

[한국어](../docs/levels/level5.md) · [Round overview](../../en/docs/round14.md)

**Eight saved CSVs were independently audited with no arithmetic mismatches.**

H5 aggregate intervals were separately checked; other exploratory interval contracts were not a new 9,999-draw recomputation.

Historical availability and conditional/group coverage remain unproven.

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Research and implementation

| Component | Method and observed evidence | Interpretation boundary |
| :--- | :--- | :--- |
| **Data expansion** | Check official acquisition, CSV structure, regional codes, vintages and eligibility for feature joins | Present-day facilities and population are not certified as historically available |
| **Execution controls** | Freeze source, code and settings fingerprints; enforce locks, stop/resume checks and result-publication identity | Failed attempts are retained rather than relabelled as successes |
| **Saved results** | Independently recalculate all rows of eight saved CSV files using Node; zero mismatches | No new model fit; individual predictions and original CSVs are not distributed |
| **Inference** | Separately check H5 aggregate confidence intervals and distinguish exploratory contracts | Other confidence intervals were not newly recomputed with 9,999 draws |
| **Process status** | Original supervisor ended with native code `0xc0000005` and no terminal record | Independent audit exit 0 belongs to a separate process |

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Results

| Target and role | Evaluation split | Rows | Model path | MAE (KRW) | Coverage |
| :--- | :--- | ---: | :--- | ---: | ---: |
| **jeonse · primary** | general evaluation | 372,671 | selected | 79,257,750.33 | 88.5049% |
| **jeonse · primary** | Seoul holdout | 78,065 | selected | 443,470,159.89 | 2.8118% |
| **jeonse · exploratory** | nationwide exploratory evaluation | 372,671 | full | 76,913,196.49 | 89.0367% |
| **jeonse · exploratory** | nationwide exploratory evaluation | 372,671 | basic | 79,257,750.33 | 88.5049% |
| **jeonse · exploratory** | nationwide exploratory evaluation | 372,671 | without_local_context | 79,257,750.33 | 88.5049% |
| **jeonse · exploratory** | Seoul exploratory evaluation | 78,065 | full | 431,361,616.78 | 3.2793% |
| **jeonse · exploratory** | Seoul exploratory evaluation | 78,065 | basic | 443,470,159.89 | 2.8118% |
| **jeonse · exploratory** | Seoul exploratory evaluation | 78,065 | without_local_context | 443,470,159.89 | 2.8118% |
| **monthly · primary** | general evaluation | 377,571 | selected | 259,356.95 | 89.0926% |
| **monthly · primary** | Seoul holdout | 71,001 | selected | 936,475.98 | 39.8361% |
| **monthly · exploratory** | nationwide exploratory evaluation | 377,571 | full | 263,584.71 | 87.7467% |
| **monthly · exploratory** | nationwide exploratory evaluation | 377,571 | basic | 259,356.95 | 89.0926% |
| **monthly · exploratory** | nationwide exploratory evaluation | 377,571 | without_local_context | 259,356.95 | 89.0926% |
| **monthly · exploratory** | Seoul exploratory evaluation | 71,001 | full | 930,779.49 | 39.3600% |
| **monthly · exploratory** | Seoul exploratory evaluation | 71,001 | basic | 936,475.98 | 39.8361% |
| **monthly · exploratory** | Seoul exploratory evaluation | 71,001 | without_local_context | 936,475.98 | 39.8361% |

General evaluation and Seoul holdout are distinct saved populations. The exploratory nationwide and Seoul groups are also distinguished.

Model paths within a population must not be summed as new independent samples. **Comparative performance does not establish historical availability of external data.**

[Source map](../docs/code-map.md) · [Aggregate results](../docs/results-summary.json) · [Previous-round comparison](../docs/차수비교.md)

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Reproduction scope

**The source map links to byte-preserved copies of the original research code.**

Raw data, fitted models, row-level predictions, private execution gates and unpublished manuscripts are excluded.

Full execution requires the original data conditions and approved code, environment and execution fingerprints.

Downloading this review copy does not start an experiment.

**Manuscript:** completed and awaiting publication. Acceptance and publication are not confirmed; unpublished manuscript files are not distributed.
