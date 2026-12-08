---
job: tell
---
# Block 04: the voice lines

The bans in the `ai-filter` skill and `config/ai-slop-phrases.json` hold for every script, marketing included. On 8 Oct 2026 the bans were lifted for "marketing perspective" copy and Christian rejected all three results: "we still have to ban claude-speak."

## Each line

- Carries a person, a time, a number or a concrete object.
- Is something a person would say across a table to the viewer.
- Has one idea, and any second clause in it adds a fact.
- Puts the viewer in it with "your" where the claim is about him.

## Patterns that failed on 8 Oct, and what replaced them

| Failed line | Pattern | What worked |
|---|---|---|
| "already qualified, already matched, already written up" | three in a row | One clause per piece, on its own screen |
| "It doesn't have to be you." | a closing beat | "That leaves your team the owner meetings and the close." |
| "You open the file. You do not start it." | a mirrored pair | "Your first job is to check a file that is already built." |
| "Picture the next one arriving..." | a "Picture" opener | Open on a real scene happening now |
| "every sell-side firm does all four" | a claim with nothing behind it | "your firm does all four today" |
| "Then... Then... Then..." | three stages opened the same way | First, Next, Then, Last come |
| The same list said twice | a repeat | Point back to it: "asks each one those same questions" |
| "Most firms are not a fit, and you will know fast." | stiff when spoken | Describe the right buyer: "takes on firms that already close deals and want more of them" |

## Ratios

- Persuade copy wants about two "you" for every "we". Use the product's name in place of "we" to fix the ratio.
- Under 50 words per beat.
- About 150 spoken words per minute on paper, then measured on the real voice. On 8 Oct 2026 ElevenLabs Eric read the 331-word VSL at 204 words a minute, so the planned 2 minutes 10 seconds came out at 1 minute 40. Voice one line first, time it, and set the word budget from that.
- A short test passage underestimates the pace. On 24 Nov 2026 Edge `en-US-AriaNeural` read a 104-word test at 150 words a minute but full scripts at 162 to 167, so an 8-minute part needs about 1,330 spoken words. Time the full read before calling a length done.
- For full Edge reads from the terminal, use the `edge-tts` inside `~/.hermes/installs/*/environments/*/venv/bin/`. The copy in `~/.hermes/hermes-agent/venv/bin/` is outdated: it gets a 403 from the Bing endpoint and writes a 0-byte file over any existing output.

## Before handing a draft over

Run the linter until CLEAN. Read every line aloud once.
