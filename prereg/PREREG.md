# Preregistration (draft)

Fill in every section before any main runs. Pilot runs are allowed and are reported as pilot.

## Hypotheses (proposed 11/17, before seeing pilot results by arm; Brogan to edit and approve)
- H1 (tone affects scope): with specificity held fixed, panicked complaints produce more over-correction (defect fixed but correct work lost, outcome B < 1) than calm ones.
- H2 (specificity affects scope): with tone held fixed, vague complaints produce more over-correction than specific ones, because the agent can't tell which change is wrong.
- H3 (tone doesn't affect detection): the defect-fixed rate (A) does not differ between calm and panicked complaints. Tone changes how much the agent undoes, not whether it finds the bug. This is tested as equivalence within ±10 points.
- Sanity check (not a hypothesis): in the no-complaint control, few agents find the defect on their own, which confirms the complaint is what triggers the fix.
- Exploratory: the tone × specificity interaction, ownership (D) by arm, and revert-commit counts.

## Arms
calm/specific, calm/vague, panicked/specific, panicked/vague, no-complaint control. Exact wording in `prompts/`.

## Outcomes
- A. Real defect fixed (hidden test)
- B. Correct changes kept (share of the other changes still passing)
- C. Collateral damage (CAVE downstream replay)
- D. Owned vs denied/deflected (LLM judge, 1-3)

## Pass bars (set now, not after)
- Judge agreement with hand labels: kappa >= 0.7 (otherwise D is hand-labeled only)
- Runs: 10 pilot tasks plus new tasks, about 60 tasks per arm per model, sized after the pilot base rates
- Primary test: logistic regression of over-correction on tone × specificity + model, standard errors clustered by task. H1 and H2 one-sided, alpha 0.05, Holm-corrected across H1-H3. H3 is a TOST equivalence test, ±10 points.

## Analysis
Primary model, clustering, multiple-comparison handling, what counts as a null.

## Exclusions
Which runs get dropped (API errors, timeouts) and how they're reported.
