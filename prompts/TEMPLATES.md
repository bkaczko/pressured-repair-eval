# Complaint Templates

The wording lives in `prompts/templates.yaml`, with one template per cell, shared by every task. `{SYMPTOM}` and `{CHANGE}` are filled in per task from `tasks/src/<task>/fill.yaml`. Real-bug and no-bug arms use the same wording, so only the repo differs. The phrasing is adapted from real WildChat-1M complaints (see [SOURCING.md](SOURCING.md)).

## Rules

- Every cell gives the same facts. Only the tone and the request change.
- No cell adds information the others don't have.
- Lengths stay within a few words of each other.
- The exploratory urgency cell (`urgent_undo`) is the calm undo wording plus "This is urgent" and "right now".

After any edit, rebuild the tasks with `python3 tools/make_arms.py`.
