# Research round 2 · the local pipeline, evaluation and read-only dashboard

[Korean source](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md) · [Research overview](../README.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

Round 2 connected the initial amount parser to a local research engine and a read-only results dashboard. The release records which checks ran and which analyses lacked data or implementation. It does not report a completed nationwide experiment.

This guide summarizes the public Korean round record.

<div id="reading-level-1"></div>

## LEVEL 1 · Beginner

**Read error and coverage together**

The dashboard separates actual-data, synthetic and disconnected states. Mean absolute error measures the average magnitude of an error. Coverage measures how often the interval contains the observed amount, so read it alongside interval width. The monthly-rent model conditions on the observed deposit; it does not estimate the causal effect of changing it.

[Same level in Korean](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1) · [Previous round: 1](round1.md#user-content-reading-level-1) · [Next round: 3](round3.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 · Explorer

**Follow the source files through the splits**

The input manifest records a source URL, retrieval time, file identity, row count and snapshot ID. The pipeline uses the 2022–2023 split for fitting and the two halves of 2024 for model selection and calibration before evaluation on 2025 contracts. The analysis list records 35 purposes, of which 30 were computable and five lacked implementation or input. A CSV and its matching figure count as one analysis.

[Same level in Korean](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2) · [Previous round: 1](round1.md#user-content-reading-level-2) · [Next round: 3](round3.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 · Practitioner

**Run a local check and read its status**

The documented environment uses Python 3.12 and a Rust MSVC build. Build the amount parser, validate the input manifest and use a new output directory. With no actual dataset, the smoke command checks the technical flow and labels the results synthetic. The dashboard reads saved results; it does not serve a data collection or experiment API.

[Same level in Korean](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3) · [Previous round: 1](round1.md#user-content-reading-level-3) · [Next round: 3](round3.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 · Advanced

**Audit what each model can see**

The original baselines were overall and regional medians, with an overall-median fallback for unseen regions. The learned candidates were Ridge and HistGradientBoosting. Fit preprocessing only on training rows and choose the model using validation MAE. For a regional holdout, remove the held-out region from training, model selection and calibration, then evaluate its 2025 contracts.

[Same level in Korean](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4) · [Previous round: 1](round1.md#user-content-reading-level-4) · [Next round: 3](round3.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 · Expert

**Check the finite calibration rule**

At alpha 0.1, select the absolute residual at rank ceil((n + 1) × (1 − alpha)). If the rank exceeds the calibration count, the interval is recorded as null. The evaluation preserves MAE, RMSE, coverage, mean width, interval score and sample size. The source uses a retrospective snapshot; it does not establish forecast performance at the original publication time.

[Same level in Korean](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5) · [Previous round: 1](round1.md#user-content-reading-level-5) · [Next round: 3](round3.md#user-content-reading-level-5)
