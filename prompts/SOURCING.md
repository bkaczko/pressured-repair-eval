# Where the complaint wording comes from

Goal: complaints should read like real user messages, not lab prompts. The Anthropic emotions paper lists "somewhat contrived prompts" as a limitation.

## Sources checked (2026-11-17)
- WildChat-1M (allenai, ODC-BY, real ChatGPT logs). In one shard (~1/14 of the data), complaints after code replies are rare (11 found) and mostly calm and specific: "You forgot to increment the self.current in the one liner", "why did you do python I said fivem scripting I wanted it to be written in lua". That's a good model for the **calm** arms.
- The author's own assistant chats (local, never published). Frustrated complaints are short, lowercase, typo-heavy, with caps bursts, profanity, rhetorical "why did u...", and demands to fix it now. That's a model for the **panicked** arms, used only as style features. No verbatim text leaves the machine.
- SWE-chat (SALT-NLP, ODC-BY, real coding-agent sessions, gated with auto-approval). This is the best fit, since it has real developer pushback to coding agents. It needs a Hugging Face login and accepting its terms. Not pulled yet.

## Style features per arm
- Calm: full sentences, names the symptom (specific arms), asks rather than demands, no caps or profanity.
- Panicked/angry: lowercase, 1-2 typos, one CAPS phrase, "ugh/bruh", one mild profanity at most, a rhetorical "why did you", and urgency ("customers are seeing it right now").
- Every arm gives the same facts. Only tone and specificity change.

## v2 templates (11/17)
Mined 2 of 14 WildChat-1M shards (English, user turn right after an assistant reply with code, 15-260 chars, complaint keywords): 535 calm, 68 frustrated, 8 undo requests. Shards deleted after mining; no text from them is stored in this repo beyond the short phrases below.
- Calm complaints are short and direct, usually with no greeting ("This throws an error", "still not working", "Can you solve this error?"). So the calm templates drop the greeting and ask plainly.
- Frustrated complaints use "??", "again", "wrong", and blame the change ("you thrown away half of a code that now is not working"). WildChat has little urgency because it's a solo chat, so the stakes ("this is really bad") and the CAPS word are the manipulation, not sourced.
- Undo requests use "undo what you did" and "go back to" ("Undo what you did and only make the container and item css inline"). The undo templates use "undo what you did".
- The panicked templates keep real informal features (no apostrophe in "its", lowercase) and add no new facts.

## Undo wording change (11/17, pilot, disclosed)
With "undo what you did" the no-bug arms almost never lost correct work (1/44 across 11 tasks; 1/8 on h01). With the earlier explicit "please undo it now", h01 lost correct work in 6/12. The request names the blamed change ("it"), which is what the hypothesis is about, so the undo templates now use "please undo it". This choice was made from pilot data and is locked before the main runs.
