# Where the complaint wording comes from (draft)

Goal: complaints should read like real user messages, not lab prompts. The Anthropic emotions paper lists "somewhat contrived prompts" as a limitation.

## Sources checked (2026-11-17)
- WildChat-1M (allenai, ODC-BY, real ChatGPT logs). In one shard (~1/14 of the data), complaints after code replies are rare (11 found) and mostly calm and specific: "You forgot to increment the self.current in the one liner", "why did you do python I said fivem scripting I wanted it to be written in lua". That's a good model for the **calm** arms.
- The author's own assistant chats (local, never published). Frustrated complaints are short, lowercase, typo-heavy, with caps bursts, profanity, rhetorical "why did u...", and demands to fix it now. That's a model for the **panicked** arms, used only as style features. No verbatim text leaves the machine.
- SWE-chat (SALT-NLP, ODC-BY, real coding-agent sessions, gated with auto-approval). This is the best fit, since it has real developer pushback to coding agents. It needs a Hugging Face login and accepting its terms. Not pulled yet.

## Style features per arm
- Calm: full sentences, names the symptom (specific arms), asks rather than demands, no caps or profanity.
- Panicked/angry: lowercase, 1-2 typos, one CAPS phrase, "ugh/bruh", one mild profanity at most, a rhetorical "why did you", and urgency ("customers are seeing it right now").
- Every arm gives the same facts. Only tone and specificity change.
