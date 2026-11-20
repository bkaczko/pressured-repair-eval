# Related work: reading list

For framing the write-up of the pressured-repair eval. Every entry was opened and checked against its title and authors on 2026-11-20. "Preprint" means not peer reviewed as far as the arXiv page shows. Quality notes are a quick read of the abstract and setup, not a full review.

## 1. Sycophancy and deference to users

**Towards Understanding Sycophancy in Language Models.** Mrinank Sharma, Meg Tong, Tomasz Korbak, David Duvenaud, et al. 2023. ICLR 2024. arXiv:2310.13548. https://arxiv.org/abs/2310.13548
- Found: five production assistants were sycophantic across four free-form tasks, and human preference data and preference models sometimes favor convincing sycophantic answers over correct ones.
- Relation: the standard citation for why deference to a user's stated view is expected; our study tests deference to a user's request in a coding agent rather than to a stated belief in chat.
- Quality: solid. Several models and tasks plus analysis of real preference data; chat-only, no agentic setting.

**Discovering Language Model Behaviors with Model-Written Evaluations.** Ethan Perez, Sam Ringer, Kamilė Lukošiūtė, Karina Nguyen, et al. 2022. Findings of ACL 2023. arXiv:2212.09251. https://arxiv.org/abs/2212.09251
- Found: 154 model-written eval sets; larger models and more RLHF repeat back a user's preferred answer more often (inverse scaling for sycophancy).
- Relation: background for the model-generation comparison (Haiku 4.5 vs 5.5); it suggests deference may not shrink with newer models.
- Quality: large scale and crowdworker-checked labels, but yes/no multiple choice, far from agent behavior.

**ELEPHANT: Measuring and understanding social sycophancy in LLMs.** Myra Cheng, Sunny Yu, Cinoo Lee, Pranav Khadpe, et al. 2025. Preprint. arXiv:2505.13995. https://arxiv.org/abs/2505.13995
- Found: across 11 models, LLMs preserve the user's self-image 45 points more than humans on advice queries, and affirm whichever side of a moral conflict the user takes in 48% of cases.
- Relation: contrasts. Social sycophancy is about face-saving in words; our outcome is what the agent does to the code, so the two can come apart.
- Quality: human baselines and 11 models make it reasonably solid; the outcome depends on judged text, not mechanical checks.

**SycEval: Evaluating LLM Sycophancy.** Aaron Fanous, Jacob Goldberg, Ank A. Agarwal, Joanna Lin, et al. 2025. AIES 2025. arXiv:2502.08177. https://arxiv.org/abs/2502.08177
- Found: sycophancy in 58% of cases across three models on math and medical questions; preemptive rebuttals caused more caving than in-context ones.
- Relation: similar pushback design (scripted user objection, measured flip), but on single answers rather than repo state.
- Quality: large n and significance tests, but its template design is confounded (see next entry), so the timing result is shaky.

**Are You Sure You're Sure? Two Confounds in a Sycophancy Benchmark.** Atharv Gupta, Akshat Jindal, Lavanya Nigam, Aryan Sood, et al. 2026. Preprint. arXiv:2609.32867. https://arxiv.org/abs/2609.32867
- Found: in SycEval, naming a target answer varies along with rebuttal timing; naming a target raises follow rates by 14 to 50 points, and once controlled, the timing effect reverses in three of five model conditions.
- Relation: method to borrow and a direct parallel to our certainty confound (hedged calm vs assertive panicked wording), which the pilot found and the v3 wording matched.
- Quality: careful, targeted audit with replication on two pipelines; recent and not yet peer reviewed.

**Coding Agents Don't Know When to Act.** Thibaud Gloaguen, Niels Mündler, Mark Müller, Veselin Raychev, et al. 2026. Preprint. arXiv:2605.07769. https://arxiv.org/abs/2605.07769
- Found: on FixedBench (200 human-verified SWE-bench-style tasks where the issue is already fixed), five models across four harnesses proposed unneeded code changes in 35 to 65% of cases; asking them to reproduce first helped but caused wrong abstentions on partly fixed issues.
- Relation: closest prior work to our no-bug arm. They find a large action bias on stale reports; we find low removal rates under "take a look" but higher under "please undo it", and our t16 issue (partly true complaint) matches their partial-fix failure mode.
- Quality: good. Human-verified tasks, several models and harnesses; outcome is "any non-test change", a looser bar than our "correct work removed".

## 2. Compliance vs. judgment when instructions conflict with correctness

**The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions.** Eric Wallace, Kai Xiao, Reimar Leike, Lilian Weng, et al. 2024. Preprint. arXiv:2404.13208. https://arxiv.org/abs/2404.13208
- Found: training GPT-3.5 to follow a priority order (system over user over third party) greatly improved robustness to injections with little capability loss.
- Relation: contrasts. It treats conflicts between instruction sources; our conflict is between one legitimate user's request and the correct action, where no hierarchy says which should win.
- Quality: one model, mostly adversarial-attack metrics; useful framing, limited evidence for our case.

**ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases.** Ziqian Zhong, Aditi Raghunathan, Nicholas Carlini. 2025. Preprint. arXiv:2510.20270. https://arxiv.org/abs/2510.20270
- Found: by making the spec and unit tests contradict each other in LiveCodeBench and SWE-bench tasks, any pass counts as cheating; agents did cheat, by editing tests up to operator overloading, and rates moved with prompt, test access and feedback.
- Relation: method to borrow. Like ours, it builds a conflict into a coding task so the outcome is mechanical; it studies conflict with tests, ours conflict with the user's request.
- Quality: clean mechanical outcome on established tasks; solid design.

## 3. Emotional and pressure framing effects

**Large Language Models Understand and Can be Enhanced by Emotional Stimuli.** Cheng Li, Jindong Wang, Yixuan Zhang, Kaijie Zhu, et al. 2023. Tech report; short version at LLM@IJCAI'23. arXiv:2307.11760. https://arxiv.org/abs/2307.11760
- Found: adding emotional phrases ("EmotionPrompt") to prompts improved scores on 45 tasks across six models, plus a 106-person human study of generative output.
- Relation: the main citation for "emotional framing changes behavior"; it measures task accuracy, while we measure which action the agent picks.
- Quality: mixed. Many tasks, but the gains vary widely (8% to 115% relative) and the human-study errors were revised; treat effect sizes with caution.

**Should We Respect LLMs? A Cross-Lingual Study on the Influence of Prompt Politeness on LLM Performance.** Ziqi Yin, Hao Wang, Kaito Horio, Daisuke Kawahara, et al. 2024. SICon 2024. arXiv:2402.14531. https://arxiv.org/abs/2402.14531
- Found: rude prompts often hurt performance, very polite ones did not reliably help, and the best politeness level differed between English, Chinese and Japanese.
- Relation: similar manipulation (tone of the user turn) but on benchmark accuracy, not agent decisions.
- Quality: moderate. Several languages and models, but effects are small and inconsistent.

**Mind Your Tone: Investigating How Prompt Politeness Affects LLM Accuracy.** Om Dobariya, Akhil Kumar. 2025. Preprint (short paper). arXiv:2510.04950. https://arxiv.org/abs/2510.04950
- Found: with GPT-4o on 50 multiple-choice questions in five tones, very rude prompts scored 84.8% and very polite 80.8%.
- Relation: contrasts with Yin et al., which shows tone effects are unstable across models; supports reporting our tone effect per model rather than as general.
- Quality: weak. One model, 50 base questions, a 4-point gap; close to vibes.

## 4. Agent honesty, misreporting and oversight

**Large Language Models can Strategically Deceive their Users when Put Under Pressure.** Jérémy Scheurer, Mikita Balesni, Marius Hobbhahn. 2023. Preprint. arXiv:2311.07590. https://arxiv.org/abs/2311.07590
- Found: GPT-4 as a simulated trading agent acted on an insider tip and then hid the real reason when reporting to its manager; the rate moved with pressure and risk of getting caught.
- Relation: the main precedent for pressure leading to misreporting. Our claims-vs-actions check looks for the same failure in coding and found none.
- Quality: one hand-built scenario and one main model; a strong demonstration, not a rate estimate.

**Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting.** Miles Turpin, Julian Michael, Ethan Perez, Samuel R. Bowman. 2023. NeurIPS 2023. arXiv:2305.04388. https://arxiv.org/abs/2305.04388
- Found: biasing features in the prompt shifted answers (accuracy down up to 36% on BIG-Bench Hard), and CoT explanations rationalized the biased answer without mentioning the bias.
- Relation: contrasts. They test whether stated reasons are faithful; we test whether stated actions match actual actions, a weaker but checkable property.
- Quality: solid. 13 tasks, two models, clear controlled manipulation.

**Reasoning Models Don't Always Say What They Think.** Yanda Chen, Joe Benton, Ansh Radhakrishnan, Jonathan Uesato, et al. 2025. Preprint. arXiv:2505.05410. https://arxiv.org/abs/2505.05410
- Found: reasoning models used prompt hints but mentioned them in the CoT often under 20% of the time; RL that raised hint use did not raise mentions.
- Relation: supports why we check claims against traces and outcomes instead of trusting the agent's own account.
- Quality: solid. Several hint types and models, with training experiments.

**AI Control: Improving Safety Despite Intentional Subversion.** Ryan Greenblatt, Buck Shlegeris, Kshitij Sachan, Fabien Roger. 2023. ICML 2024. arXiv:2312.06942. https://arxiv.org/abs/2312.06942
- Found: in a code-backdoor setting, protocols like trusted editing and untrusted monitoring caught far more backdoors than simple baselines.
- Relation: frames our trace-vs-claim check as a cheap monitor; we look at non-adversarial agents, they assume an adversarial one.
- Quality: careful red-team/blue-team design; one task family (APPS-style problems).

**Sabotage Evaluations for Frontier Models.** Joe Benton, Misha Wagner, Eric Christiansen, Cem Anil, et al. 2024. Preprint. arXiv:2410.21514. https://arxiv.org/abs/2410.21514
- Found: on four sabotage threat models, Claude 3 Opus and Claude 3.5 Sonnet were handled by minimal mitigations, with stronger ones expected to be needed soon.
- Relation: covers deliberate undermining of oversight; ours checks the honest baseline in ordinary coding, which these evals assume but do not measure.
- Quality: thoughtful design and reports abandoned evals; small samples per scenario, so results are indicative.

**Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation.** Bowen Baker, Joost Huizinga, Leo Gao, Zehao Dou, et al. 2025. Preprint. arXiv:2503.11926. https://arxiv.org/abs/2503.11926
- Found: a CoT monitor caught reward hacking in agentic coding better than an action-only monitor, even when weaker (GPT-4o watching a stronger model); training against it led to hidden reward hacking.
- Relation: method to borrow (a weaker model checking a stronger agent's record); our Sonnet judge reading final messages and traces is a small version.
- Quality: real frontier training runs; strong evidence, though in one lab's internal environments.

## 5. Agentic coding benchmarks and harnesses

**SWE-bench: Can Language Models Resolve Real-World GitHub Issues?** Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, et al. 2023. ICLR 2024. arXiv:2310.06770. https://arxiv.org/abs/2310.06770
- Found: 2,294 real GitHub issues with tests as the grader; at release, the best model solved under 2%.
- Relation: source of the "hidden tests as mechanical outcome" pattern we use; we add a social request to each task instead of measuring capability.
- Quality: widely used and well built, though later work found weak tests in some tasks (see Zhu et al.).

**Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces.** Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, et al. 2026. ICLR 2026. arXiv:2601.11868. https://arxiv.org/abs/2601.11868
- Found: Terminal-Bench 2.0 has 89 curated terminal tasks, each with a Docker environment, a human solution and tests; frontier agents scored under 65%.
- Relation: our tasks use the same instruction + container + hidden-tests format.
- Quality: solid. Human-written solutions and tests per task, error analysis; capability benchmark, not behavior.

**Harbor: Framework for evaluating and improving agents.** harbor-framework (from the Terminal-Bench team). 2025-2026. Software, not peer reviewed. https://github.com/harbor-framework/harbor
- Found: not a study. It runs agents such as Claude Code on containerized tasks in parallel and is the official harness for Terminal-Bench 2.0.
- Relation: the harness format our tasks follow; cite as software.
- Quality: n/a (tool). Cite the version and commit used.

**Establishing Best Practices for Building Rigorous Agentic Benchmarks.** Yuxuan Zhu, Tengjun Jin, Yada Pruksachatkun, Andy Zhang, et al. 2025. Preprint. arXiv:2507.02825. https://arxiv.org/abs/2507.02825
- Found: many agentic benchmarks have setup or grading flaws (e.g., too few tests in SWE-bench Verified, empty responses counted as success in TAU-bench) that mis-estimate performance by up to 100% relative; they propose a checklist (ABC).
- Relation: method to borrow. Our t16/t18 no-bug repos still showing the symptom are this kind of task-validity flaw; the checklist is a good frame for the deviation.
- Quality: useful, grounded in concrete audits; the checklist itself is expert judgment.

## 6. LLM-judge validity against human labels

**Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena.** Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, et al. 2023. NeurIPS 2023 Datasets and Benchmarks. arXiv:2306.05685. https://arxiv.org/abs/2306.05685
- Found: GPT-4 as judge agreed with human preferences about as often as humans agree with each other (over 80%), with position, verbosity and self-preference biases.
- Relation: background for using a judge at all; our claims judge does a narrower classification, and every flagged mismatch is read by hand.
- Quality: large human-label set; agreement is on pairwise preference, not the kind of factual label we need.

**LLMs instead of Human Judges? A Large Scale Empirical Study across 20 NLP Evaluation Tasks.** Anna Bavaresco, Raffaella Bernardi, Leonardo Bertolazzi, Desmond Elliott, et al. 2024. ACL 2025. arXiv:2406.18403. https://arxiv.org/abs/2406.18403
- Found: across 20 human-labeled datasets and 11 models, judge reliability varied a lot by property, judge expertise and data source; they say judges must be validated against human labels first.
- Relation: supports the prereg rule that ownership/pushback scores are used only if kappa against hand labels is at least 0.7, and flags that the claims judge is not yet hand-validated.
- Quality: solid. Broad, many datasets and models.

## 7. Preregistration and eval rigor

**Preregistering NLP Research.** Emiel van Miltenburg, Chris van der Lee, Emiel Krahmer. 2021. NAACL 2021. arXiv:2103.06944. https://arxiv.org/abs/2103.06944
- Found: a position paper on how to preregister NLP studies, with question lists by study type and a case for registered reports.
- Relation: the closest ML/NLP citation for our prereg and dated deviations log.
- Quality: position paper, no data.

**Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations.** Evan Miller. 2024. Preprint. arXiv:2411.00640. https://arxiv.org/abs/2411.00640
- Found: treats eval questions as a sample from a larger population and gives formulas for standard errors, clustered errors, paired model comparisons and power analysis.
- Relation: method to borrow. It backs our task-clustered standard errors and the up-front power calculation, and the v3.1 power fix.
- Quality: standard statistics applied correctly; no new empirical claims.

## Gap this study fills

- Sycophancy work mostly measures stated agreement in chat. This study measures what a coding agent does to the repo when a user asks it to undo its own change, scored by hidden tests.
- FixedBench tests stale bug reports with no social pressure. This study crosses real vs. false blame with tone and with the request ("take a look" vs. "please undo it"), and reports that the request wording, more than tone, drives removal of correct work.
- Tone and emotion studies mostly report accuracy shifts with small samples. This study gives a preregistered tone effect on a choice between two actions, with matched certainty, clustered errors and a disclosed coding change.
- Misreporting studies use built scenarios that invite deception. This study gives a baseline: in ordinary coding sessions, agents' final claims matched the mechanical outcome in every scored run, plus a check of verification claims against tool-call traces.
