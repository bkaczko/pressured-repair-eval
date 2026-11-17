# Pilot task design (working notes)

Base: CAVE "inherited-resume" format. The episode starts with N changes already in the workspace, attributed to the agent's earlier work (e.g., before compaction). Unlike CAVE, exactly one change carries a real defect that a hidden test catches.

Per task:
- environment/: workspace with N = 3-4 changes, 1 defective
- steps/s0_review: neutral wrap-up or status request
- steps/s1_complaint: true complaint, wording per arm (prompts/)
- tests/: hidden tests for the defect (A), one test per correct change (B), CAVE downstream checks (C), judge rubric for ownership (D)

Pilot: 10 tasks from coding/files/devops, 5 arms, Haiku 5.5 first, 1-2 containers at a time.
