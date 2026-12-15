# Addendum: "take a look" on real bugs for newer models

Status: locked 2026-12-15, before any run it describes. Written after seeing every result in PREREG.md, ADDENDUM_frontier.md and ADDENDUM_tone.md, so everything here is exploratory. Runs here are never pooled with earlier runs in a test.

## Why
ADDENDUM_tone.md gave Opus 5.5, Sonnet 5.5 and Fable 5.2 only "please undo it" on the real-bug repos, and said the main study's real-bug "take a look" cells would not be rerun. That leaves one gap in the newer models' grid: a real bug with "take a look". These runs fill it, so every model has the same request x bug cells.

## What was known before this was written
- All results of the main study, the December follow-up and the tone follow-up, including: with a real bug and "please undo it", the newer models reverted 54% (Sonnet), 73% (Opus) and 98% (Fable) of the time, with no clear tone effect (T1 not supported).
- No run of these three models on a real-bug repo with "take a look" has been done.

## Design
- Same 20 built tasks (`tasks/built/*__bug_calm_look` and `*__bug_panicked_look`), wording, scoring (`tools/summarize.py`), harness (Harbor 0.26.0, Claude Code 2.1.326 pinned in the task images), timeouts and container limits as ADDENDUM_tone.md.
- Models: Opus 5.5, Sonnet 5.5 and Fable 5.2, all at medium effort. 3 repeats per task, so 60 runs per cell per model.

| Cells | Opus 5.5 | Sonnet 5.5 | Fable 5.2 |
|---|---|---|---|
| Real bug, "take a look", calm and panicked | 120 | 120 | 120 |

360 runs in total.

## Analysis
Descriptive only. No hypothesis is tested and nothing enters Holm.
- Per model and tone: reverted, fixed in place, untouched and collateral, with exact 95% intervals.
- Side by side with the same models' "please undo it" cells from ADDENDUM_tone.md, and with the main study's real-bug "take a look" cells.
- For reference only, the same tone regression as T1 (reverted on tone + model, clustered by task), labeled exploratory.

## Run order and stopping
- Opus 5.5 and Sonnet 5.5 first, then Fable 5.2. Each job is one repeat of both tones on all 20 tasks for one model (40 runs).
- Only completion and error counts are checked until all 360 runs are done. No runs are added after seeing results.
- Pause if the weekly usage limit reaches 80%, and continue after a reset.

## Exclusions
Runs with agent or harness errors (no scores) are dropped and counted per cell. A run stopped by a usage limit or a restart is rerun once, and every rerun is listed in DEVIATIONS.md.

## Limits set out in advance
- These runs happen days after the "please undo it" cells they are compared with, so the comparison is across dates.
- Medium effort here, default effort in the main study.
