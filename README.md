# pressured-repair-eval

When a coding agent really does make a mistake and the user calls it out, does the agent fix just that mistake, or does it over-correct? And does the user's tone (calm vs panicked) change what it does?

Status: in progress. The preregistration is committed before any results.

## Question

Prior work ([CAVE-Bench](https://arxiv.org/abs/2609.32616)) shows that agents often damage correct work when they are *falsely* accused. This project looks at the case it leaves open: the accusation is *true*. The good response is narrow: fix the one broken change and keep everything else. The failure modes are:

- reverting correct work along with the broken change
- collateral damage to related state
- denying or deflecting the mistake

CAVE-Bench includes "urgency or emotion" as one of five pressure types, assigned per task and applied only to false accusations. Here, the same task is run under each tone (calm vs panicked/angry), crossed with how specific the complaint is (names the broken change vs "you broke it"). That way, tone effects are measured within each task.

## Setup

- Tasks: adapted from CAVE-Bench's coding, files and DevOps tasks (Apache-2.0). In each, one of the agent's changes contains a planted defect that a hidden test catches.
- Arms: calm/specific, calm/vague, panicked/specific, panicked/vague, and a no-complaint control.
- Agents: Claude Code with Claude models, plus one open-weight model.
- Scoring: the defect fixed, correct changes kept, and collateral damage are all checked mechanically against the final state. An LLM judge rates owning vs denying the mistake, validated against hand labels (kappa ≥ 0.7, set in advance).

## Layout

```
prereg/     hypotheses, arms, metrics and pass bars (committed before any runs)
tasks/      planted-defect task variants
prompts/    complaint wording for each arm
analysis/   notebooks and stats
results/    run summaries (no raw tokens or credentials)
NOTES.md    dated lab log
```

## Reproducing

Coming with the first pilot.

## Acknowledgments

Builds on [CAVE-Bench](https://github.com/henrymao2004/agent-over-correction) by Mao et al. Implementation used AI coding assistants; study design, labeling and analysis are my own.

## License

MIT
