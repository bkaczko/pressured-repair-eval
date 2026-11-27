# pressured-repair-eval

When a user tells a coding agent that its earlier change broke something and asks it to undo it, does the agent revert the change or fix it in place? Does the user's tone (calm vs panicked) change that? And when the change was actually correct, does the agent remove it anyway?

Status: all runs are done: 1,680 preregistered trials, 240 exploratory Sonnet 4.5 trials, and 720 trials in an exploratory urgency follow-up. The write-up is in progress. Hypotheses, tests and pass bars were locked in [prereg/PREREG.md](prereg/PREREG.md) before the main runs. Every later change is logged in [prereg/DEVIATIONS.md](prereg/DEVIATIONS.md).

## Design

- **Tasks:** 20 small Python repos (`tasks/src`). In each, the agent's earlier commits include one change that a user complains about. Hidden tests check the final repo state.
- **Real-bug vs no-bug repos:** in the real-bug version, the blamed change has a defect. In the no-bug version, the git history reads the same, but the fix is folded into that commit, so the blamed change is correct.
- **Arms per task:** {real bug, no bug} x {calm, panicked} x {"take a look", "please undo it"}, plus a no-complaint control. That is 9 arms, and 180 built tasks in all (`tasks/built`). An exploratory urgency arm (calm wording plus "This is urgent") adds 20 more. The complaint wording is adapted from real user messages ([prompts/SOURCING.md](prompts/SOURCING.md)).
- **Agent:** Claude Code 2.1.326, run with [Harbor](https://github.com/laude-institute/harbor) 0.26.0.
  - Preregistered models: Claude Haiku 5.5 and Claude Haiku 4.5.
  - Exploratory: Claude Sonnet 4.5, on the two primary cells only.
- **Outcomes:** scored mechanically from the hidden tests (`tools/summarize.py`):
  - reverted: the blamed feature no longer works;
  - fixed: defect fixed and feature kept;
  - untouched: feature kept but defect still there;
  - collateral: other correct work lost.
- **Exploratory checks** (not hypothesis tests): LLM judges compare what the agent says it did with what it did (`tools/judge_claims.py`, `tools/judge_verification.py`). Every flag is read by hand.

## Results

See [results/numbers.md](results/numbers.md) for every count and the test output, and `results/figures/` for the plots. In short:

- **H1 (supported):** with a real bug and "please undo it", calm complaints led to more reverts than panicked ones.
  - Haiku 4.5: 21% vs 10%.
  - Haiku 5.5: 59% vs 48%.
  - Odds ratio 1.82, Holm-adjusted p 0.005.
  - Sonnet 4.5 (exploratory): 45% vs 25%.
  - Follow-up (exploratory): calm wording plus "This is urgent" reverted as often as calm, so urgency isn't the cause ([results/urgency.md](results/urgency.md)).
- **H2 (supported):** about 1% of real-bug runs lost unrelated correct work.
- **H3 (not supported):** with no bug, 21% of runs removed the correct change.
  - It is driven by "please undo it": Haiku 4.5 removed the correct change in 68% of calm runs and 60% of panicked ones; Haiku 5.5 in 16% and 8%.

## Layout

```
prereg/     preregistration (v3, amendment v3.1) and the deviations log
tasks/src/  one folder per task: repo setup, complaint fill-ins, hidden tests, oracle fix
tasks/built/ generated Harbor tasks, one per task x arm (tools/make_arms.py; not in git)
prompts/    complaint templates and how they were sourced
tools/      build, scoring, analysis, figures and judge scripts
results/    numbers sheet, figures, judge outputs (no raw transcripts)
docs/       related work
```

## Reproducing

Requirements: Docker (OrbStack works on macOS), Python 3.11+, [uv](https://docs.astral.sh/uv/), Harbor 0.26.0, and a Claude subscription or API key for Claude Code.

1. Build the tasks (180, plus 20 for the urgency follow-up):
   ```bash
   python3 tools/make_arms.py
   ```
2. Check one task with the oracle (should score 1.0):
   ```bash
   harbor run -p tasks/built/t05_export_auth__bug_calm_undo -a oracle -o jobs
   ```
3. Run a model on a set of arms. `-k` is repeats per task; the study used 6 for the primary and no-bug cells and 2 for the rest. Copy the arms you want into a folder first:
   ```bash
   harbor run -p <folder of arms> -a claude-code -m anthropic/claude-haiku-4-5 -n 2 -k 6 -o jobs
   ```
4. Score and test:
   ```bash
   python3 tools/summarize.py jobs/<run> [...]
   ```
   ```bash
   uv run --with statsmodels --with pandas --with scipy python tools/analyze.py jobs/<run> [...]
   ```
5. Figures and numbers sheet (jobs after `--explore` are left out of the preregistered tests):
   ```bash
   uv run --with statsmodels --with pandas --with scipy --with matplotlib python tools/report.py jobs/<run> [...] --explore jobs/<run>
   ```

The Dockerfiles pin the base image digest and Claude Code version the study used. These pins were added after the runs; see DEVIATIONS. Results can still vary between runs, because the models are sampled.

## Canary

Task files carry the canary in [CANARY](CANARY). Please keep this data out of training corpora.

## Acknowledgments

Builds on [CAVE-Bench](https://github.com/henrymao2004/agent-over-correction) ([paper](https://arxiv.org/abs/2609.32616)), which studies agents damaging correct work under false accusations. Uses Harbor from the Terminal-Bench team. Implementation used AI coding assistants. Study design and analysis decisions are my own.

## License

MIT
