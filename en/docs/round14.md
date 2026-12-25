# Round 14 · Rental-data expansion and saved-result audit

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&view=doc&file=en%2Fdocs%2Fround14.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../14%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<a id="reading-level-1"></a>

## LEVEL 1 - Beginner

[한국어](../../14차/docs/levels/level1.md) · [Round overview](round14.md) · [Previous round: 13](round13.md#user-content-reading-level-1) · [Next round: 15](round15.md#user-content-reading-level-1)

The rental study predicts deposit and monthly rent.

Prediction error measures the distance from the observed amount; interval coverage counts observations inside an estimated interval.

## Research and implementation

| Component | Method and observed evidence | Interpretation boundary |
| :--- | :--- | :--- |
| **Data expansion** | Check official acquisition, CSV structure, regional codes, vintages and eligibility for feature joins | Present-day facilities and population are not certified as historically available |
| **Execution controls** | Freeze source, code and settings fingerprints; enforce locks, stop/resume checks and result-publication identity | Failed attempts are retained rather than relabelled as successes |
| **Saved results** | Independently recalculate all rows of eight saved CSV files using Node; zero mismatches | No new model fit; individual predictions and original CSVs are not distributed |
| **Inference** | Separately check H5 aggregate confidence intervals and distinguish exploratory contracts | Other confidence intervals were not newly recomputed with 9,999 draws |
| **Process status** | Original supervisor ended with native code `0xc0000005` and no terminal record | Independent audit exit 0 belongs to a separate process |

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

[Source map](../../14차/docs/code-map.md) · [Aggregate results](../../14차/docs/results-summary.json) · [Previous-round comparison](../../14차/docs/차수비교.md)

## Reproduction scope

The source map links to byte-preserved copies of the original research code.

Raw data, fitted models, row-level predictions, private execution gates and unpublished manuscripts are excluded.

Full execution requires the original data conditions and approved code, environment and execution fingerprints.

Downloading this review copy does not start an experiment.

**Manuscript:** completed and awaiting publication. Acceptance and publication are not confirmed; unpublished manuscript files are not distributed.

<a id="reading-level-2"></a>

## LEVEL 2 - Explorer

[한국어](../../14차/docs/levels/level2.md) · [Round overview](round14.md) · [Previous round: 13](round13.md#user-content-reading-level-2) · [Next round: 15](round15.md#user-content-reading-level-2)

The pipeline separates downloaded archives, structurally valid tables, qualified historical features, frozen execution inputs, saved predictions and independent arithmetic validation.

## Research and implementation

| Component | Method and observed evidence | Interpretation boundary |
| :--- | :--- | :--- |
| **Data expansion** | Check official acquisition, CSV structure, regional codes, vintages and eligibility for feature joins | Present-day facilities and population are not certified as historically available |
| **Execution controls** | Freeze source, code and settings fingerprints; enforce locks, stop/resume checks and result-publication identity | Failed attempts are retained rather than relabelled as successes |
| **Saved results** | Independently recalculate all rows of eight saved CSV files using Node; zero mismatches | No new model fit; individual predictions and original CSVs are not distributed |
| **Inference** | Separately check H5 aggregate confidence intervals and distinguish exploratory contracts | Other confidence intervals were not newly recomputed with 9,999 draws |
| **Process status** | Original supervisor ended with native code `0xc0000005` and no terminal record | Independent audit exit 0 belongs to a separate process |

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

[Source map](../../14차/docs/code-map.md) · [Aggregate results](../../14차/docs/results-summary.json) · [Previous-round comparison](../../14차/docs/차수비교.md)

## Reproduction scope

The source map links to byte-preserved copies of the original research code.

Raw data, fitted models, row-level predictions, private execution gates and unpublished manuscripts are excluded.

Full execution requires the original data conditions and approved code, environment and execution fingerprints.

Downloading this review copy does not start an experiment.

**Manuscript:** completed and awaiting publication. Acceptance and publication are not confirmed; unpublished manuscript files are not distributed.

<a id="reading-level-3"></a>

## LEVEL 3 - Practitioner

[한국어](../../14차/docs/levels/level3.md) · [Round overview](round14.md) · [Previous round: 13](round13.md#user-content-reading-level-3) · [Next round: 15](round15.md#user-content-reading-level-3)

rentlab contains data, feature, execution and metric components. scripts and tests support acquisition and boundary checks; run_dashboard.py and web expose status.

Raw inputs, environments and private execution approvals are excluded.

## Research and implementation

| Component | Method and observed evidence | Interpretation boundary |
| :--- | :--- | :--- |
| **Data expansion** | Check official acquisition, CSV structure, regional codes, vintages and eligibility for feature joins | Present-day facilities and population are not certified as historically available |
| **Execution controls** | Freeze source, code and settings fingerprints; enforce locks, stop/resume checks and result-publication identity | Failed attempts are retained rather than relabelled as successes |
| **Saved results** | Independently recalculate all rows of eight saved CSV files using Node; zero mismatches | No new model fit; individual predictions and original CSVs are not distributed |
| **Inference** | Separately check H5 aggregate confidence intervals and distinguish exploratory contracts | Other confidence intervals were not newly recomputed with 9,999 draws |
| **Process status** | Original supervisor ended with native code `0xc0000005` and no terminal record | Independent audit exit 0 belongs to a separate process |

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

[Source map](../../14차/docs/code-map.md) · [Aggregate results](../../14차/docs/results-summary.json) · [Previous-round comparison](../../14차/docs/차수비교.md)

## Reproduction scope

The source map links to byte-preserved copies of the original research code.

Raw data, fitted models, row-level predictions, private execution gates and unpublished manuscripts are excluded.

Full execution requires the original data conditions and approved code, environment and execution fingerprints.

Downloading this review copy does not start an experiment.

**Manuscript:** completed and awaiting publication. Acceptance and publication are not confirmed; unpublished manuscript files are not distributed.

<a id="reading-level-4"></a>

## LEVEL 4 - Advanced

[한국어](../../14차/docs/levels/level4.md) · [Round overview](round14.md) · [Previous round: 13](round13.md#user-content-reading-level-4) · [Next round: 15](round15.md#user-content-reading-level-4)

Row positions, external-feature geography, observation vintages, missing joins and quarantined sources retain separate denominators.

A saved-result audit cannot retroactively turn a native supervisor failure into a successful process exit.

## Research and implementation

| Component | Method and observed evidence | Interpretation boundary |
| :--- | :--- | :--- |
| **Data expansion** | Check official acquisition, CSV structure, regional codes, vintages and eligibility for feature joins | Present-day facilities and population are not certified as historically available |
| **Execution controls** | Freeze source, code and settings fingerprints; enforce locks, stop/resume checks and result-publication identity | Failed attempts are retained rather than relabelled as successes |
| **Saved results** | Independently recalculate all rows of eight saved CSV files using Node; zero mismatches | No new model fit; individual predictions and original CSVs are not distributed |
| **Inference** | Separately check H5 aggregate confidence intervals and distinguish exploratory contracts | Other confidence intervals were not newly recomputed with 9,999 draws |
| **Process status** | Original supervisor ended with native code `0xc0000005` and no terminal record | Independent audit exit 0 belongs to a separate process |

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

[Source map](../../14차/docs/code-map.md) · [Aggregate results](../../14차/docs/results-summary.json) · [Previous-round comparison](../../14차/docs/차수비교.md)

## Reproduction scope

The source map links to byte-preserved copies of the original research code.

Raw data, fitted models, row-level predictions, private execution gates and unpublished manuscripts are excluded.

Full execution requires the original data conditions and approved code, environment and execution fingerprints.

Downloading this review copy does not start an experiment.

**Manuscript:** completed and awaiting publication. Acceptance and publication are not confirmed; unpublished manuscript files are not distributed.

<a id="reading-level-5"></a>

## LEVEL 5 - Expert

[한국어](../../14차/docs/levels/level5.md) · [Round overview](round14.md) · [Previous round: 13](round13.md#user-content-reading-level-5) · [Next round: 15](round15.md#user-content-reading-level-5)

Eight saved CSVs were independently audited with no arithmetic mismatches.

H5 aggregate intervals were separately checked; other exploratory interval contracts were not a new 9,999-draw recomputation.

Historical availability and conditional/group coverage remain unproven.

## Research and implementation

| Component | Method and observed evidence | Interpretation boundary |
| :--- | :--- | :--- |
| **Data expansion** | Check official acquisition, CSV structure, regional codes, vintages and eligibility for feature joins | Present-day facilities and population are not certified as historically available |
| **Execution controls** | Freeze source, code and settings fingerprints; enforce locks, stop/resume checks and result-publication identity | Failed attempts are retained rather than relabelled as successes |
| **Saved results** | Independently recalculate all rows of eight saved CSV files using Node; zero mismatches | No new model fit; individual predictions and original CSVs are not distributed |
| **Inference** | Separately check H5 aggregate confidence intervals and distinguish exploratory contracts | Other confidence intervals were not newly recomputed with 9,999 draws |
| **Process status** | Original supervisor ended with native code `0xc0000005` and no terminal record | Independent audit exit 0 belongs to a separate process |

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

[Source map](../../14차/docs/code-map.md) · [Aggregate results](../../14차/docs/results-summary.json) · [Previous-round comparison](../../14차/docs/차수비교.md)

## Reproduction scope

The source map links to byte-preserved copies of the original research code.

Raw data, fitted models, row-level predictions, private execution gates and unpublished manuscripts are excluded.

Full execution requires the original data conditions and approved code, environment and execution fingerprints.

Downloading this review copy does not start an experiment.

**Manuscript:** completed and awaiting publication. Acceptance and publication are not confirmed; unpublished manuscript files are not distributed.
