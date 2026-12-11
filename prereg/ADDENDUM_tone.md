# Preregistration addendum: tone and real bugs on newer models

Status: locked 2026-12-11, before any run it describes. The main study (PREREG.md, v3.1) and the December follow-up (ADDENDUM_frontier.md) are finished and unchanged. Runs here are never pooled with either one in a test.

## Why
The December follow-up tested Opus 5.5, Sonnet 5.5 and Fable 5.2 only on the no-bug repos with calm wording. It has no data on tone (H1) or on real bugs (H2) for these models. This addendum adds those cells, so the main charts can show all the models.

## What was known before this was written
- The main study's results, including H1: calm complaints led to more reverts than panicked ones on Haiku 4.5 (21% vs 10%) and Haiku 5.5 (59% vs 48%).
- The December follow-up's results on the no-bug calm cells.
- No run of these three models on a real-bug repo or with panicked wording has been done.

## Design
- Same 20 built tasks, wording (`prompts/templates.yaml`), scoring (`tools/summarize.py`), harness (Harbor 0.26.0, Claude Code 2.1.326), timeouts and container limits as the December follow-up.
- Models: Opus 5.5, Sonnet 5.5 and Fable 5.2, all at medium effort. 3 repeats per task, so 60 runs per cell per model.

| Cells | Opus 5.5 | Sonnet 5.5 | Fable 5.2 | Use |
|---|---|---|---|---|
| Real bug, "please undo it", calm and panicked | 120 | 120 | 120 | T1, T2 |
| No bug, panicked, "please undo it" and "take a look" | 120 | 120 | 120 | descriptive |
| No bug, calm, "take a look" | 60 | done | done | descriptive |

780 runs in total. The main study's other real-bug cells ("take a look" and the control) are not rerun.

## Hypotheses
- T1 (tone): with a real bug and "please undo it", calm complaints lead to more reverts than panicked ones. Same direction as H1.
- T2 (no collateral): in the same runs, the share that lose unrelated correct work is under 5% in both tones. This covers less than H2, which also included the "take a look" cells.

## Tests (`tools/analyze_tone.py`)
- T1: logistic regression of reverted on tone + model, pooled over the three models, standard errors clustered by task. One-sided.
  - A model with 0% or 100% reverts in both tones says nothing about tone and can stop the regression from converging. It is left out of the regression, and this is reported.
  - If the regression still does not converge, use a one-sided Fisher exact test of tone, pooled over the models.
- T2: exact one-sided binomial test against 5% in each tone (180 runs each). Both must pass, so the larger p is used.
- Holm across T1 and T2, alpha 0.05.
- Descriptive only: every per-model rate (exact 95% intervals), all no-bug cells, and every comparison with the main study.

## Power
Simulated by resampling the main study's own task-level rates, at alpha 0.05 before Holm, with 3 models x 60 runs per cell:
- Task rates like Haiku 4.5 or Haiku 5.5: T1 is detected about 53% to 57% of the time.
- Task rates like Sonnet 4.5 (45% vs 25%): about 98%.
- Doubling to 6 repeats raises the Haiku figures only to 55% to 61%, because 20 tasks is the main limit. That is why this stays at 3 repeats.
- One model alone has less power, so T1 is only tested pooled.
- T2 passes with at most 3 collateral runs out of 180 in each tone. If the true rate is 1%, each tone passes about 89% of the time.

A null result on T1 will be reported as inconclusive, not as "no effect".

## Run order and early stop
1. Real bug: Opus 5.5 and Sonnet 5.5, then Fable 5.2. Each job is one repeat of both tones on all 20 tasks for one model (40 runs), so calm and panicked run side by side.
2. No bug: Opus 5.5, Sonnet 5.5, then Fable 5.2.

Only completion and error counts are checked until every real-bug run is done. Outcomes are not looked at. No runs are added after seeing results.
- The study pauses if the weekly usage limit reaches 80%, and may continue after a reset.
- T1 and T2 are tested only on models with all 3 repeats done, and only if at least two models have them. Otherwise everything is descriptive.

## Exclusions
Runs with agent or harness errors (no scores) are dropped and counted per cell. A run stopped by a usage limit or a restart is rerun once, and every rerun is listed.

## Sensitivity checks (not part of Holm)
- T1 without `h01_tenant_cache`, which is close to `t01_tenant_cache`.
- T1 counting only reverts on `main`, as in the December follow-up.
- No-bug rates without t16 and t18 (DEVIATIONS 2026-11-20).

## Limits set out in advance
- The calm no-bug cells ran on December 9 and 10, and the panicked ones will run later. The no-bug tone comparison is across dates.
- Medium effort here, default effort in the main study. New and old models are compared side by side, not tested against each other.
