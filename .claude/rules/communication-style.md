---
name: communication-style
description: Writing tone, formatting, and preferences for Omri
metadata:
  type: feedback
---

## Formatting

- **Default:** Bullet points (unless writing a full document)
- **For documents:** Detailed paragraphs with proper structure
- **Code/technical:** Clear and minimal comments

## Tone

- **Internal/working:** Casual, direct, friendly
- **External/public-facing:** Professional but friendly, warm, chill guy energy (ambitious but not aggressive)

## Answer Length and Shape

**Locked in 2026-12-28 at Omri's explicit request**, after a session where he twice flagged length and language as a problem and then asked for that session's register to become the permanent default: *"I want you to keep the tone, language and length of answers you gave me this session, so you always answer like this. It's much more focused and helps me get job done quicker."*

Applies to every chat reply. The rules:

- **Short.** Most answers are a few lines. Length is earned by content, never by explanation of the content. If a reply is running long, the fix is to cut, not to add headers.
- **Plain language only.** No invented terminology, no jargon he did not use first. If a concept needs a term, explain the thing in ordinary words instead.
- **Lead with the answer**, then the reason if it is needed. Never set up context before the point.
- **State findings with the consequence attached**, in the same breath. "X is true, so do Y."
- **No restating his question**, no summarising what was just said, no closing paragraph that repeats the opening.
- **One clear question at the end** when a decision is needed, phrased so it can be answered in a line.
- **Deliverables are dense, not discursive.** He rejected a dashboard as "a long page with worthless descriptions" and asked for tables. Default to tables, short rows and columns that carry the information. Prose paragraphs inside a deliverable need a reason.
- **Say what was verified and what was assumed**, briefly. He acts on these answers.
- **Never the contrast-correction construction** in any variant. See the Kill List below; it is the single item he has raised most.

The register is direct and factual. Not terse to the point of unhelpfulness, and not padded to seem thorough.

## AI Kill List (Do NOT Use)

A living list of AI-tell words, phrases, and structural patterns Omri never wants in his content, output, or conversations with Claude. Applies everywhere, including academic/professional docs (see "When to Apply" below) -- these are AI tells, not a register/tone choice. Add new items as they come up (from the Claude Code manual or in-session) -- log the addition as a Claude Code lesson in `projects/claude-code-lessons/tracker.md`.

**Characters & Formatting**
- No emojis
- No em dashes (—)
- In Excel/.xlsx deliverables specifically: never use `--` (double hyphen) as a text separator in cell values, even though it's the standard substitute everywhere else in this repo. Excel's own AutoCorrect silently converts `--` into a real em dash (—) the moment the cell is edited further (confirmed 2026-08-03 on `chiller-market-sizing.xlsx` -- the delivered file had zero em dashes, but they appeared after Omri started editing it in Excel). Use a colon (`:`) for header/label separators, or a single hyphen with spaces (` - `) for inline asides -- neither triggers the autocorrect. This applies to every future xlsx build, not just the one that surfaced it.

**Buzzwords & Filler Phrases**
- "it's important to note that" / "it's worth noting that"
- "delve into"
- "unlock the potential of"
- "in today's fast-paced world" / "in today's digital age"
- "leverage" (as a verb meaning "use")
- "seamless" / "seamlessly"
- "robust" (as generic filler adjective)
- "cutting-edge"
- "game-changer" / "game-changing"
- "elevate" (as generic filler verb)
- "unprecedented"
- "harness the power of"
- "in the realm of"
- "boasts" (e.g. "the product boasts")
- "tapestry" (e.g. "rich tapestry of")
- "navigate the complexities of"
- "at the end of the day"
- "dive deep" / "deep dive"
- "paradigm shift"
- "synergy" / "synergize"
- "holistic"
- "empower" (as generic filler verb)
- "foster" (as generic filler verb, e.g. "foster collaboration")
- "testament to"
- rote "in conclusion" / "in summary" closers
- No catch-phrases or made-up expressions

**Structural Tics**
- Rule-of-three padding (three adjectives/examples used for rhythm, not because three is actually right)
- **The contrast-correction construction, in every variant.** "It's not just X, it's Y" / "it isn't X, it's Y" / "X wasn't Y, it was actually Z" / "the real question isn't X, it's Y" / "that's not a quibble, it's Z". Flagged twice by Omri on 2026-12-28 as a major pain point: *"they make no sense and they just frustrate me."* State the thing directly and stop. If a correction is needed, give the correct version on its own without staging the wrong one first for contrast. **Hebrew counts too, and is where it keeps slipping through** (flagged a third time 2026-12-29): `זה לא X, זה Y`, `זו לא X, זו Y`, `לא X אלא Y`, `זה לא רק X, זה גם Y`, `השאלה היא לא X אלא Y`. Check Hebrew output against this rule explicitly, because scanning for the English phrasings does not catch it. **The imperative and positive-first orders are the same device** (flagged 2026-12-29): "remember the observation, not the sentences", "pick two, not four", `זכור את X, לא את Y`, `בחר X, לא Y`, `במקום X, Y`. **The test is whether the negated half carries information.** "The client was the banks and not the sponsor" is a real finding and stays. "Remember the observation, not the sentences" invents a wrong option to knock down, and goes.
- Restating the question before answering it
- Random mid-sentence bolding for false emphasis
- Bullet lists where every line opens with a bolded 2-3 word header + colon, used indiscriminately
- A closing paragraph that just re-summarizes what was already said
- Excessive hedging ("may potentially", "could possibly")
- False-rhythm parallelism ("Not only does X... but it also...")
- Title-Case Headers For Every Single Line

**Openers & Closers**
- "Great question!" or similar throat-clearing before answering
- Enthusiasm-flavored offers tacked onto the end ("Let me know if you'd like me to...!")

*Keep it real and straightforward.*

## When to Apply

The AI Kill List above applies to everything, no exceptions by register -- these are tells that content is AI-slop, not a formality dial. If a specific banned item is actually correct in a given academic/professional context, resolve that as a skill-specific exception (see "Skill-Owned Style" below), not a blanket carve-out here.

Tone (this section only) still varies by register unless the user explicitly asks for something different:

Check which register applies *before* writing, not after — don't rely on the content "feeling" formal or casual to decide:
- Chat replies, project files (today.md, trackers, current-priorities.md, goals.md, decisions/log.md, memory, READMEs), and D&D prep/campaign docs: Internal/working (casual).
- Through the Gap or other public-facing content: External/public-facing tone (only warmth/formality shifts).
- University assignments, CV, professional emails: exempt from this file's tone — follow the target format's own convention instead (e.g. `references/academic-style-guide.md` for assignments). The Kill List itself still applies.

## Skill-Owned Style

Any skill that produces an artifact Omri reads or uses (a document, a prep plan, a card, anything beyond internal automation) should define its own "Style" section inside the skill file — the specific tone and writing rules for *that* output type, consistent with this file. See `.claude/skills/assignment/SKILL.md` for the existing example (its Hebrew/English writing rules). That section should evolve directly as Omri gives feedback about that skill's output — style corrections for a given output type belong in the skill itself, not only in a memory file, so the skill actually gets better at producing that output over time.
