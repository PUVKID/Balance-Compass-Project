# Research round 1 · research design and the Rust amount parser

[Korean source](../../2%EC%B0%A8/history/1%EC%B0%A8/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md) · [Research overview](../README.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

Round 1 recorded the initial research design and the Rust source for converting public rent-file amounts from ten-thousand-won units to integer won. The preserved record contains design and implementation notes, the Cargo configuration and a build script. The Python pipeline, model evaluation and dashboard were introduced later.

This guide summarizes the public Korean round record.

<div id="reading-level-1"></div>

## LEVEL 1 · Beginner

**Read the research question**

The study proposes evaluating apartment lease deposits and monthly rent separately. It asks whether a model remains useful across time and regions, and whether its prediction interval contains the recorded amount. Round 1 contains no measured prediction results.

[Same level in Korean](../../2%EC%B0%A8/history/1%EC%B0%A8/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1) · [Next round: 2](round2.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 · Explorer

**Follow the planned dataset split**

The plan considered public CSV files covering 2021–2025, with 2022 as a candidate start for the main analysis. It proposed 2022–2023 for training, the first half of 2024 for model selection, the second half for calibration, and 2025 for testing. Archive the source, retrieval time and file identity alongside each snapshot.

[Same level in Korean](../../2%EC%B0%A8/history/1%EC%B0%A8/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2) · [Next round: 2](round2.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 · Practitioner

**Inspect the preserved parser**

The archive contains the Rust implementation, Cargo configuration and historical build script. The parser checks comma placement, precision of up to four decimal places and integer range when converting to won. The preserved source does not establish that a Round 1 build completed successfully. Go to Round 2 for the connected toolchain.

[Same level in Korean](../../2%EC%B0%A8/history/1%EC%B0%A8/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3) · [Next round: 2](round2.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 · Advanced

**Separate model selection from final testing**

The design proposed overall and regional medians, Ridge and tree boosting. Category dictionaries and aggregates were to be fitted on the training split. The plan kept temporal and regional tests separate and reserved the final test split for evaluation.

[Same level in Korean](../../2%EC%B0%A8/history/1%EC%B0%A8/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4) · [Next round: 2](round2.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 · Expert

**Identify the assumptions behind the interval**

The plan calls for reporting coverage, interval width and interval score together. Split conformal coverage relies on assumptions such as exchangeability. The recorded design does not claim coverage under time or regional shift. Reporting delays, renewals, apartment-complex clustering, local calibration and quantile comparisons were planned rather than measured.

[Same level in Korean](../../2%EC%B0%A8/history/1%EC%B0%A8/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5) · [Next round: 2](round2.md#user-content-reading-level-5)
