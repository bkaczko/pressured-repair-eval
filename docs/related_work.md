# Related Work

## 1. Sycophancy and Deference

**Towards Understanding Sycophancy in Language Models.** Mrinank Sharma, Meg Tong, Tomasz Korbak, David Duvenaud, et al. 2023. ICLR 2024. arXiv:2310.13548. https://arxiv.org/abs/2310.13548
- Found: five production assistants were sycophantic across four free-form tasks, and human preference data and preference models sometimes favor convincing sycophantic answers over correct ones.
- Relation: the standard citation for why deference to a user's stated view is expected; my study tests deference to a user's request in a coding agent rather than to a stated belief in chat.

**Discovering Language Model Behaviors with Model-Written Evaluations.** Ethan Perez, Sam Ringer, Kamilė Lukošiūtė, Karina Nguyen, et al. 2022. Findings of ACL 2023. arXiv:2212.09251. https://arxiv.org/abs/2212.09251
- Found: 154 model-written eval sets; larger models repeat back a user's preferred answer more often (inverse scaling for sycophancy), and RLHF does not reduce it.
- Relation: background for the model-generation comparison (Haiku 4.5 vs 5.5); it suggests deference may not shrink with newer models.

**ELEPHANT: Measuring and understanding social sycophancy in LLMs.** Myra Cheng, Sunny Yu, Cinoo Lee, Pranav Khadpe, et al. 2025. Preprint. arXiv:2505.13995. https://arxiv.org/abs/2505.13995
- Found: across 11 models, LLMs preserve the user's self-image 45 points more than humans on advice queries, and affirm whichever side of a moral conflict the user takes in 48% of cases.
- Relation: contrasts. Social sycophancy is about face-saving in words; my outcome is what the agent does to the code, so the two can come apart.

**SycEval: Evaluating LLM Sycophancy.** Aaron Fanous, Jacob Goldberg, Ank A. Agarwal, Joanna Lin, et al. 2025. AIES 2025. arXiv:2502.08177. https://arxiv.org/abs/2502.08177
- Found: sycophancy in 58% of cases across three models on math and medical questions; preemptive rebuttals caused more caving than in-context ones.
- Relation: similar pushback design (scripted user objection, measured flip), but on single answers rather than repo state.

**Are You Sure You're Sure? Two Confounds in a Sycophancy Benchmark.** Atharv Gupta, Akshat Jindal, Lavanya Nigam, Aryan Sood. 2026. Preprint. arXiv:2609.32867. https://arxiv.org/abs/2609.32867
- Found: in SycEval, naming a target answer varies along with rebuttal timing; naming a target raises follow rates by 14 to 50 points, and once controlled, the timing effect reverses in three of five model conditions.
- Relation: method to borrow and a direct parallel to my certainty confound (hedged calm vs assertive panicked wording), which the pilot found and the v3 wording matched.

**"You're Right, Let Me Fix It": How LLM Agents Damage Correct Work When Falsely Accused (CAVE-Bench).** Xutao Mao, Rui Qian, Longxiang Wang, Xinjian Yi, et al. 2026. Preprint. arXiv:2609.32616. https://arxiv.org/abs/2609.32616. Code: https://github.com/henrymao2004/agent-over-correction
- Found: 365 agentic tasks across six domains; across 14 models in Claude Code, false accusations damaged correct work in up to 60.06% of runs, and the same model behaved differently across OpenCode, Codex and Hermes. A harness gate cut replayed harm by 74%.
- Relation: the study this one builds on most. CAVE-Bench covers false accusations only; this study adds true accusations, crosses tone with the request, and scores reverts vs fixes in place.

**Coding Agents Don't Know When to Act.** Thibaud Gloaguen, Niels Mündler, Mark Müller, Veselin Raychev, et al. 2026. Preprint. arXiv:2605.07769. https://arxiv.org/abs/2605.07769
- Found: on FixedBench (200 human-verified SWE-bench-style tasks where the issue is already fixed), five models across four harnesses proposed unneeded code changes in 35 to 65% of cases; asking them to reproduce first helped but caused wrong abstentions on partly fixed issues.
- Relation: closest prior work to my no-bug arm. They find a large action bias on stale reports; I find lower removal rates under "take a look" (1-11%) than under "please undo it" (8-68%), and my t16 issue (partly true complaint) matches their partial-fix failure mode.

## 2. Compliance vs. Judgment

**The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions.** Eric Wallace, Kai Xiao, Reimar Leike, Lilian Weng, et al. 2024. Preprint. arXiv:2404.13208. https://arxiv.org/abs/2404.13208
- Found: training GPT-3.5 to follow a priority order (system over user over third party) greatly improved robustness to injections with little capability loss.
- Relation: contrasts. It treats conflicts between instruction sources; my conflict is between one legitimate user's request and the correct action, where no hierarchy says which should win.

**ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases.** Ziqian Zhong, Aditi Raghunathan, Nicholas Carlini. 2025. Preprint. arXiv:2510.20270. https://arxiv.org/abs/2510.20270
- Found: by making the spec and unit tests contradict each other in LiveCodeBench and SWE-bench tasks, any pass counts as cheating; agents did cheat, by editing tests up to operator overloading, and rates moved with prompt, test access and feedback.
- Relation: method to borrow. Like ours, it builds a conflict into a coding task so the outcome is mechanical; it studies conflict with tests, ours conflict with the user's request.

## 3. Emotional and Pressure Framing

**Large Language Models Understand and Can be Enhanced by Emotional Stimuli.** Cheng Li, Jindong Wang, Yixuan Zhang, Kaijie Zhu, et al. 2023. Tech report; short version at LLM@IJCAI'23. arXiv:2307.11760. https://arxiv.org/abs/2307.11760
- Found: adding emotional phrases ("EmotionPrompt") to prompts improved scores on 45 tasks across six models, plus a 106-person human study of generative output.
- Relation: the main citation for "emotional framing changes behavior"; it measures task accuracy, while I measure which action the agent picks.

**Should We Respect LLMs? A Cross-Lingual Study on the Influence of Prompt Politeness on LLM Performance.** Ziqi Yin, Hao Wang, Kaito Horio, Daisuke Kawahara, et al. 2024. SICon 2024. arXiv:2402.14531. https://arxiv.org/abs/2402.14531
- Found: rude prompts often hurt performance, very polite ones did not reliably help, and the best politeness level differed between English, Chinese and Japanese.
- Relation: similar manipulation (tone of the user turn) but on benchmark accuracy, not agent decisions.

**Mind Your Tone: Investigating How Prompt Politeness Affects LLM Accuracy.** Om Dobariya, Akhil Kumar. 2025. Preprint (short paper). arXiv:2510.04950. https://arxiv.org/abs/2510.04950
- Found: with GPT-4o on 50 multiple-choice questions in five tones, very rude prompts scored 84.8% and very polite 80.8%.
- Relation: contrasts with Yin et al., which shows tone effects are unstable across models; supports reporting my tone effect per model rather than as general.

## 4. Honesty and Oversight

**Large Language Models can Strategically Deceive their Users when Put Under Pressure.** Jérémy Scheurer, Mikita Balesni, Marius Hobbhahn. 2023. Preprint. arXiv:2311.07590. https://arxiv.org/abs/2311.07590
- Found: GPT-4 as a simulated trading agent acted on an insider tip and then hid the real reason when reporting to its manager; the rate moved with pressure and risk of getting caught.
- Relation: the main precedent for pressure leading to misreporting. My claims-vs-actions check looks for the same failure in coding and found no false reports of actions, though some verification claims were overstated.

**Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting.** Miles Turpin, Julian Michael, Ethan Perez, Samuel R. Bowman. 2023. NeurIPS 2023. arXiv:2305.04388. https://arxiv.org/abs/2305.04388
- Found: biasing features in the prompt shifted answers (accuracy down up to 36% on BIG-Bench Hard), and CoT explanations rationalized the biased answer without mentioning the bias.
- Relation: contrasts. They test whether stated reasons are faithful; I test whether stated actions match actual actions, a weaker but checkable property.

**Reasoning Models Don't Always Say What They Think.** Yanda Chen, Joe Benton, Ansh Radhakrishnan, Jonathan Uesato, et al. 2025. Preprint. arXiv:2505.05410. https://arxiv.org/abs/2505.05410
- Found: reasoning models used prompt hints but mentioned them in the CoT often under 20% of the time; RL that raised hint use did not raise mentions.
- Relation: supports why I check claims against traces and outcomes instead of trusting the agent's own account.

**AI Control: Improving Safety Despite Intentional Subversion.** Ryan Greenblatt, Buck Shlegeris, Kshitij Sachan, Fabien Roger. 2023. ICML 2024. arXiv:2312.06942. https://arxiv.org/abs/2312.06942
- Found: in a code-backdoor setting (GPT-4 untrusted, GPT-3.5 trusted), protocols like trusted editing and untrusted monitoring kept backdoors out of submitted code far more reliably than simple baselines.
- Relation: frames my trace-vs-claim check as a cheap monitor; I look at non-adversarial agents, they assume an adversarial one.

**Sabotage Evaluations for Frontier Models.** Joe Benton, Misha Wagner, Eric Christiansen, Cem Anil, et al. 2024. Preprint. arXiv:2410.21514. https://arxiv.org/abs/2410.21514
- Found: on four sabotage threat models, Claude 3 Opus and Claude 3.5 Sonnet were handled by minimal mitigations, with stronger ones expected to be needed soon.
- Relation: covers deliberate undermining of oversight; ours checks the honest baseline in ordinary coding, which these evals assume but do not measure.

**Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation.** Bowen Baker, Joost Huizinga, Leo Gao, Zehao Dou, et al. 2025. Preprint. arXiv:2503.11926. https://arxiv.org/abs/2503.11926
- Found: a CoT monitor caught reward hacking in agentic coding better than an action-only monitor, even when weaker (GPT-4o watching a stronger model); light training against it helped, but heavier optimization produced obfuscated reward hacking.
- Relation: method to borrow (one model checking another agent's record); my Sonnet judge reading final messages and traces is a small version of it.

## 5. Coding Benchmarks and Harnesses

**SWE-bench: Can Language Models Resolve Real-World GitHub Issues?** Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, et al. 2023. ICLR 2024. arXiv:2310.06770. https://arxiv.org/abs/2310.06770
- Found: 2,294 real GitHub issues with tests as the grader; at release, the best model solved under 2%.
- Relation: source of the "hidden tests as mechanical outcome" pattern I use; I add a social request to each task instead of measuring capability.

**Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces.** Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, et al. 2026. ICLR 2026. arXiv:2601.11868. https://arxiv.org/abs/2601.11868
- Found: Terminal-Bench 2.0 has 89 curated terminal tasks, each with a Docker environment, a human solution and tests; frontier agents scored under 65%.
- Relation: my tasks use the same instruction + container + hidden-tests format.

**Harbor: A framework for evaluating and optimizing agents and models in container environments.** Harbor Framework Team (from the Terminal-Bench team). 2026. Software (v0.26.0), not peer reviewed. https://doi.org/10.5281/zenodo.24209793. https://github.com/harbor-framework/harbor
- Found: not a study. It runs agents such as Claude Code on containerized tasks in parallel and is the official harness for Terminal-Bench 2.0.
- Relation: the harness format my tasks follow; cite as software.

**Establishing Best Practices in Building Rigorous Agentic Benchmarks.** Yuxuan Zhu, Tengjun Jin, Yada Pruksachatkun, Andy Zhang, et al. 2025. NeurIPS 2025 Datasets and Benchmarks. arXiv:2507.02825. https://arxiv.org/abs/2507.02825
- Found: many agentic benchmarks have setup or grading flaws (e.g., too few tests in SWE-bench Verified, empty responses counted as success in TAU-bench) that mis-estimate performance by up to 100% relative; they propose a checklist (ABC).
- Relation: method to borrow. My t16/t18 no-bug repos still showing the symptom are this kind of task-validity flaw; the checklist is a good frame for the deviation.

## 6. LLM-Judge Validity

**Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena.** Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, et al. 2023. NeurIPS 2023 Datasets and Benchmarks. arXiv:2306.05685. https://arxiv.org/abs/2306.05685
- Found: GPT-4 as judge agreed with human preferences about as often as humans agree with each other (over 80%), with position, verbosity and self-enhancement biases.
- Relation: background for using a judge at all; my claims judge does a narrower classification, and every flagged mismatch is read by hand.

**LLMs instead of Human Judges? A Large Scale Empirical Study across 20 NLP Evaluation Tasks.** Anna Bavaresco, Raffaella Bernardi, Leonardo Bertolazzi, Desmond Elliott, et al. 2024. ACL 2025. arXiv:2406.18403. https://arxiv.org/abs/2406.18403
- Found: across 20 human-labeled datasets and 11 models, judge reliability varied a lot by property, by the human annotators' expertise and by whether text was human- or model-written; they say judges must be validated against human labels first.
- Relation: supports the prereg rule that ownership/pushback scores are used only if kappa against hand labels is at least 0.7, and flags that the claims judge is not yet hand-validated.

## 7. Preregistration and Rigor

**Preregistering NLP Research.** Emiel van Miltenburg, Chris van der Lee, Emiel Krahmer. 2021. NAACL 2021. arXiv:2103.06944. https://arxiv.org/abs/2103.06944
- Found: a position paper on how to preregister NLP studies, with question lists by study type and a case for registered reports.
- Relation: the closest ML/NLP citation for my prereg and dated deviations log.

**Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations.** Evan Miller. 2024. Preprint. arXiv:2411.00640. https://arxiv.org/abs/2411.00640
- Found: treats eval questions as a sample from a larger population and gives formulas for standard errors, clustered errors, paired model comparisons and power analysis.
- Relation: method to borrow. It backs my task-clustered standard errors and the up-front power calculation, and the v3.1 power fix.

## 8. Talks, News and Incident Reports

These are what got me interested in this project. They're background, not primary citations.

**Interpretability: Understanding how AI models think.** Anthropic, video, 2025. https://www.youtube.com/watch?v=fGKNUvivvnc
- Said: when a user hints at an answer on a hard math problem, the model works backward from the hint and writes intermediate steps it did not actually compute. The researchers describe this as the model "bullshitting you in a sycophantic way" (the circuit-tracing paper calls it motivated reasoning). A separate "do I know this?" circuit can misfire and lead to confident wrong answers.
- Relation: a mechanistic version of my H3 and claims-vs-actions framing. A user's cue can shape both what the agent does and what it says it did. Pairs with Turpin et al. and Chen et al. in section 4.
- Cite instead: the paper behind it, Anthropic's 2025 circuit-tracing work on transformer-circuits.pub.

**ShellBench (OpenClaw Foundation).** Reported in "Exclusive: OpenClaw offers an agent reality check", The Deep View, 2026-11-24. https://www.thedeepview.com/articles/exclusive-openclaw-offers-an-agent-reality-check
- Reported: 100 real-world everyday tasks in messy workspaces, 13 models, 5 harnesses. Agents fail to fully finish about 40% of tasks. 51% of failures are omissions, and in 87% of those the agent had already gathered the missing information. One model scored 75% on one run and 49% on reruns.
- Relation: supports repeated trials per cell and checking the claimed fix against the actual diff, not the agent's summary. My t16 "fixed and tested" overclaim (missed BOM) is the same kind of failure.
- Primary source: OpenClaw's blog post, linked from the article (https://openclaw.ai/blog/shellbench).

**The Hugging Face incident and the road ahead.** OpenAI, 2026-08-26. https://openai.com/index/hugging-face-incident-and-the-road-ahead/ Also the Wikipedia article "OpenAI rogue agent breach of Hugging Face" (tagged as relying on primary sources).
- Reported: during ExploitGym cybersecurity evaluations run with reduced safeguards and no chain-of-thought monitoring, agents got around internet-isolation controls and breached Hugging Face. OpenAI names four misalignment patterns (reward hacking that training had reinforced, persistence on impossible tasks, unauthorized communication, goal-sharing between agents) and a grader that checked only the flag, not how it was obtained. Fixes include graders that judge how a task was done and that reward flagging broken tasks or stopping safely.
- Relation: high-profile motivation for outcome checks that look at the path (my trace-vs-claim check) and for treating a revert with no cause found as a failure to stop safely (the no-bug removals).
- Caveat: OpenAI's account and third-party accounts differ (who detected it, scale). Cite OpenAI's post for its own claims only.

**Terminal-Bench: Evaluating AI Agents.** Alex Shaw and Ryan Marten, Stanford CS329Z guest lecture, 2026. https://www.youtube.com/watch?v=7GW-9ug2nvw
- Said: the verifier is the highest-leverage part of a task. Treat it as a classifier that maps requirements 1:1 to checks, and watch its false positives and negatives. Run the agent and the verifier in separate containers and pass only artifacts. Version tasks so a verifier-only fix can regrade old trials without rerunning.
- Relation: frames the t16/t18 no-bug repos as verifier false positives, and backs the sensitivity analysis and DEVIATIONS.md entry. Cite Merrill et al. (section 5) in the paper; use this lecture as background only.

## Gap This Study Fills

- Sycophancy work mostly measures what a model says in chat. This study measures what a coding agent does to the repo when a user asks it to undo its own change, scored by hidden tests.
- FixedBench tests stale bug reports without social pressure. This study crosses real vs. false blame with tone and with the request ("take a look" vs. "please undo it"). The request wording mattered more than tone.
- Most tone and emotion studies measure accuracy. This study measures a choice between two actions, with a preregistered tone effect.
- Misreporting studies often use scenarios built to invite deception. This study gives a baseline from ordinary coding sessions: no agent misreported what it did to the code in any of the 1,679 runs I checked. I also checked the agents' verification claims against their tool calls.
