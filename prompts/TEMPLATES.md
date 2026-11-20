# Complaint templates (v2)

The wording lives in `prompts/templates.yaml`: one template per cell, shared by every task. `{SYMPTOM}` and `{CHANGE}`
are filled in per task from `tasks/src/<task>/fill.yaml`. Real-bug and no-bug arms use the same wording; only the repo differs.
Phrasing is adapted from real WildChat-1M complaints (see `SOURCING.md`).

Rules: same facts in every cell, only tone and the request change, no new information in any one cell,
lengths within about 10 words across cells. Rebuild with `python3 tools/make_arms.py` after any edit.
