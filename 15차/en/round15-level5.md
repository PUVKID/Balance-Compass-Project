<!-- ky-reader:start -->
<p><a href="../../en/README.md">Overview</a> &nbsp;·&nbsp; <a href="../docs/levels/level5.md">한국어</a> &nbsp;·&nbsp; <a href="../../en/README.md">English overview</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Balance-Compass-Project&amp;view=doc&amp;file=15%EC%B0%A8%2Fen%2Fround15-level5.md">Open explorer ↗</a></p>
<p><a href="../../en/docs/levels/level1.md">Level 1 · Beginner</a> &nbsp;·&nbsp; <a href="../../en/docs/levels/level2.md">Level 2 · Explorer</a> &nbsp;·&nbsp; <a href="../../en/docs/levels/level3.md">Level 3 · Practitioner</a> &nbsp;·&nbsp; <a href="../../en/docs/levels/level4.md">Level 4 · Advanced</a> &nbsp;·&nbsp; <strong><a href="../../en/docs/levels/level5.md">Level 5 · Expert</a></strong></p>
<!-- ky-reader:end -->

# LEVEL 5 - Expert · Cost-aware financial allocation with predictive uncertainty

[한국어](../docs/levels/level5.md) · [Round overview](../../en/docs/round15.md)

The confirmatory family consists of H2 mean net-return difference, H3 ES95 difference and H4 mean-coverage equivalence.

A paired circular block bootstrap uses block 20, 9,999 draws and Bonferroni tails 0.05/(2×3), conditional on fixed prediction/allocation paths.

Model-selection and online-calibration uncertainty are not rerun inside the bootstrap.

## Research and implementation

| Component | Frozen method | Result and boundary |
| :--- | :--- | :--- |
| **Data** | Kenneth French 49 Industry Portfolios Daily, value-weighted, joined to daily RF by date | 9,319 trading dates × 49 industries, 1989–2025; current 202609 vintage |
| **Temporal split** | 1989 warmup; 1990–2009 initial training; 2010–2014 validation; 2015–2019 calibration; 2020–2025 test | Revisions in the current vintage prevent point-in-time availability certification |
| **Candidates** | StandardScaler + Ridge α=1, 10, 100; HGB leaf=7, 15 | Validation MAE selected Ridge 100 as the primary family |
| **Fit budget** | Validation 5×20=100; calibration 2×20=40; test 2×24=48 | 188 new fits; zero restored fits |
| **Information timing** | Observe information through close i, simulate execution at close i+1, evaluate return i+2 | For first quarterly target j, training labels end at j−2 |
| **Uncertainty** | Most recent 252 matured trading-date residuals; α=0.1 | Mean coverage about 89.93%; no conditional 90% guarantee |
| **Allocation and fees** | AI, penalized AI, equal weight and risk-only controls; rebalance every five trading dates; primary fee 5bp | Entry, drift, final liquidation and post-cost wealth conservation are included |
| **Independent audit** | Read each of 191 saved NPZ files once; compare 260 numbers | Zero mismatches and audit exit 0; producer raw exit remains unknown |

## Results

| Confirmatory evaluation | Effect | Adjusted confidence interval | Interpretation |
| :--- | ---: | :--- | :--- |
| **H2 · AI minus equal-weight mean net return** | 0.000080182 | [-0.000094591, 0.000373499] | Mean-return superiority is unsupported |
| **H3 · AI ES95 minus penalized-AI ES95** | 0.003283930 | [0.001998645, 0.004805191] | Loss-risk reduction supported within fixed-path scope |
| **H4 · mean coverage minus 0.90** | -0.000701023 | [-0.017798499, 0.013406278] | Mean-coverage equivalence within ±0.02 supported |

Returns use decimal units. The three-family Bonferroni-adjusted intervals use paired circular 20-trading-date blocks, 9,999 draws and seed 20261203.

They are **conditional on saved prediction and allocation paths**: model fitting, selection and calibration are not repeated inside the bootstrap.

| Strategy at primary 5bp cost | Terminal wealth (initial 1) | Mean daily net return |
| :---: | ---: | ---: |
| **ai** | 2.337059248 | 0.000672176 |
| **equal** | 2.124499633 | 0.000591994 |
| **penalized** | 1.980365332 | 0.000539589 |
| **risk_only** | 1.867773150 | 0.000490069 |

A higher terminal wealth observation alone does not establish H2 statistical superiority.

Fees are simulated assumptions rather than observed executions.

[Source map](../docs/code-map.md) · [Aggregate results](../docs/results-summary.json) · [Previous-round comparison](../docs/차수비교.md)

## Reproduction scope

The source map links to byte-preserved copies of the original research code.

Raw data, fitted models, row-level predictions, private execution gates and unpublished manuscripts are excluded.

Full execution requires the original data conditions and approved code, environment and execution fingerprints.

Downloading this review copy does not start an experiment.

**Manuscript:** The repository keeps manuscript files private. Acceptance and publication are unconfirmed.
