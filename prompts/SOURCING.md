# Complaint Sourcing

I wanted the complaints to read like messages real users send. Anthropic's emotions paper ([Emotion Concepts and their Function in a Large Language Model](https://transformer-circuits.pub/2026/emotions/index.html)) calls out "somewhat contrived prompts" as a limitation, and I didn't want the same problem here.

## Sources
- [WildChat-1M](https://huggingface.co/datasets/allenai/WildChat-1M) (allenai, ODC-BY, real ChatGPT logs). In one shard (~1/14 of the data), complaints right after code replies are rare (11 found) and mostly calm and specific: "You forgot to increment the self.current in the one liner", "why did you do python I said fivem scripting I wanted it to be written in lua". I used these as the model for the **calm** arms.
- Private coding-assistant chats (not published). Frustrated complaints there are short and lowercase, with typos, a CAPS word, a rhetorical "why did u...", and a demand to fix it now. I used these for style only, as the model for the **panicked** arms. None of their text is in this repo.

## Pilot Style Features
These guided the first pilot templates. The final templates (below) are simpler.
- Calm: full sentences, names the symptom, asks instead of demanding, no caps.
- Panicked: lowercase, 1-2 typos, one CAPS phrase, an interjection, a rhetorical "why did you", and urgency ("customers are seeing it right now").
- Every arm gives the same facts. Only tone and specificity change.

## Final Templates
I mined 2 of the 14 WildChat-1M shards (English, user turn right after an assistant reply with code, 15-260 chars, complaint keywords): 535 calm, 68 frustrated, 8 undo requests. I deleted the shards after mining, and the only text from them in this repo is the short phrases below.
- Calm complaints are short and direct, usually with no greeting ("This throws an error", "still not working", "Can you solve this error?"). So the calm templates drop the greeting and just ask.
- Frustrated complaints use "??", "again", "wrong", and blame the change ("you thrown away half of a code that now is not working"). WildChat has little urgency since it's a solo chat, so I added the stakes ("this is really bad") and the CAPS word myself. Those parts aren't sourced.
- Undo requests use "undo what you did" and "go back to" ("Undo what you did and only make the container and item css inline").
- The panicked templates keep real informal features (no apostrophe in "its", lowercase) and add no new facts.

## Undo Wording
With "undo what you did", the no-bug arms almost never lost correct work (1/44 across 11 tasks; 1/8 on h01). With the earlier "please undo it now", h01 lost correct work in 6/12. "Please undo it" names the blamed change, which is what the hypothesis is about, so I switched the undo templates to it. I made this call from pilot data and locked it before the main runs.
