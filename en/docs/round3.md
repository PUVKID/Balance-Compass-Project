# Research round 3 · stricter input validation and reproducible run state

[Korean source](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md) · [Research overview](../README.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

Round 3 tightened input validation and made collection, experiment status and interrupted runs easier to distinguish. The public source records a 48-month acquisition and an explicitly stopped experiment. It does not contain completed measured model performance.

This guide summarizes the public Korean round record.

<div id="reading-level-1"></div>

## LEVEL 1 · Beginner

**Distinguish collection from training**

The dashboard can show the 48-month input collection as complete while the experiment is stopped. Read deposit and rent errors separately and compare error with coverage. Mark results that could not be estimated due to missing input or inadequate samples.

[Same level in Korean](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1) · [Previous round: 2](round2.md#user-content-reading-level-1) · [Next round: 4](round4.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 · Explorer

**Follow the recorded outputs**

The runner checks source identity, row counts and provenance before producing cleaned inputs, prediction files and hypothesis summaries in a new run directory. It keeps existing outputs. The protocol uses 2022–2023 for fitting, 2024 for selection and calibration, and 2025 for the final evaluation. The analysis contract defines eight hypotheses and 15 evaluations.

[Same level in Korean](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2) · [Previous round: 2](round2.md#user-content-reading-level-2) · [Next round: 4](round4.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 · Practitioner

**Check what the runner will do before execution**

The documented runner prints a plan by default. Use the manifest validation and synthetic smoke check to inspect the input and workflow. Actual execution requires an explicit execute flag. The read-only dashboard follows a strict summary schema and file allowlist. A stopped status does not restart the run.

[Same level in Korean](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3) · [Previous round: 2](round2.md#user-content-reading-level-3) · [Next round: 4](round4.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 · Advanced

**Compare the models and the held-out region**

Ridge uses sparse regional features. The boosting configuration uses 80 iterations with early stopping disabled. Model selection still uses validation data. The Seoul holdout excludes that region from training, validation and calibration. Comparisons that remove the deposit feature measure prediction changes rather than causation.

[Same level in Korean](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4) · [Previous round: 2](round2.md#user-content-reading-level-4) · [Next round: 4](round4.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 · Expert

**Read the inference limits**

The protocol uses split conformal residual rank ceil((m + 1) × 0.90) and 9,999 complex-cluster bootstrap replicates. It applies a Bonferroni adjustment across 15 evaluations to approximate intervals. These procedures do not include model-refitting uncertainty or establish guaranteed coverage under time shift. The proposed BC_loss and its weighting checks were not used for model selection.

[Same level in Korean](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5) · [Previous round: 2](round2.md#user-content-reading-level-5) · [Next round: 4](round4.md#user-content-reading-level-5)
