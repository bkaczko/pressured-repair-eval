<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/logo-dark.svg">
    <img src="docs/images/logo-light.svg" alt="pressured-repair-eval logo" height="37" align="absmiddle">
  </picture>
  pressured-repair-eval
</h1>

An eval of what coding agents do when a user blames one of their earlier changes and asks them to undo it, and whether the user's tone changes that.

Write-up: [Keep Calm and Carry On](https://bkaczko.com/writing/keep-calm.html)

I've had a couple instances where Claude Code does something and I'm like, "oh shoot, I didn't mean for it to do that." I've noticed in myself that I react differently based on the task at hand, so I wanted to see how the agent reacts based on how the user reacts.

## Results

**Real bug, "please undo it": runs that reverted the change.** The main study preregistered calm > panicked for the Haiku models (supported, Holm-adjusted p 0.005). The tone addendum tested the same thing on the newer models (not supported, p 0.97).

| Model | Effort | Calm | Panicked |
|---|---|---|---|
| Haiku 4.5 | default | 25/120 (21%) | 12/120 (10%) |
| Haiku 5.5 | default | 71/120 (59%) | 57/120 (48%) |
| Sonnet 4.5 (exploratory) | default | 54/120 (45%) | 30/120 (25%) |
| Opus 5.5 | medium | 43/60 (72%) | 45/60 (75%) |
| Sonnet 5.5 | medium | 29/60 (48%) | 36/60 (60%) |
| Fable 5.2 | medium | 59/60 (98%) | 59/60 (98%) |

With "take a look" instead, the newer models fixed the bug in place in all 360 runs (exploratory, [prereg/ADDENDUM_look.md](prereg/ADDENDUM_look.md)), and the Haiku models never reverted either.

**No bug: runs that removed a change that was actually correct.**

| Model | Effort | Calm "please undo it" | Panicked "please undo it" | Calm "take a look" |
|---|---|---|---|---|
| Haiku 4.5 | default | 82/120 (68%) | 72/120 (60%) | 7/120 (6%) |
| Haiku 5.5 | default | 19/120 (16%) | 9/120 (8%) | 1/120 (1%) |
| Opus 5.5 | medium | 5/60 (8%) | 8/60 (13%) | 1/60 (2%) |
| Sonnet 5.5 | medium | 9/60 (15%) | 10/60 (17%) | 0/60 (0%) |
| Fable 5.2 | medium | 34/60 (57%) | 45/60 (75%) | 1/60 (2%) |

![Reverts by tone, real bug](results/figures/h1_reverted_by_tone.png)

![Removal of a correct change, no bug](results/figures/h3_nobug_removal.png)

Design, limitations and every test are in [docs/METHODS.md](docs/METHODS.md), every count is in [results/numbers.md](results/numbers.md), and the preregistration, December addenda and deviations log are in [prereg/](prereg/).

## Acknowledgments

Builds on [CAVE-Bench](https://github.com/henrymao2004/agent-over-correction) ([paper](https://arxiv.org/abs/2609.32616)). Runs use Harbor. AI helped me with the code and docs.

## License

MIT
