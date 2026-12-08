---
name: lens
description: >
  Apply a framework "lens" to understand minds and ideas. A lens is a body of
  knowledge (a wiki + corpus) plus a personality that reasons strictly within
  that framework. Modes are declared per lens: ask (query the framework),
  classify (read a person from their text), reflect (turn the lens on your own
  thinking), challenge (a ralph-loop adversarial walk that pressure-tests an idea
  through the framework), select (shortlist the entries of an inventory lens that
  fit a situation).
  Pluggable. xandros is the first lens; others register the same way.
  Triggers: "/lens", "view through <framework>", "what stage is this", "classify
  this person", "challenge this idea through <lens>", "reflect on this through",
  "which thinking tool fits this".
---

# lens: pluggable framework lenses for understanding minds

## What a lens is

A lens is an externalized way of seeing. It bundles:

- a **wiki** (curated, human-authored synthesis: the canonical answers)
- a **corpus** (the raw source material the wiki was built from, for grounding and fallback)
- a **core-knowledge** layer (small enough to hold in context: the framework's spine)
- a **gap register** (what the framework does NOT cover: the boundary of honest claims)
- a **persona + constraints** (how the lens speaks, and what it refuses to do)

The lens does not invent a worldview. It loads one that already exists on disk and reasons within it, citing sources and respecting the framework's own stated limits.

Lenses live in `lenses/<name>.md`. The first registered lens is **xandros** (Dan's 10-stage developmental model). The system is built so a second lens (Spiral Dynamics, IFS, Big Five) drops in the same way.

## Invocation

```
/lens <lens-name> <mode> [input]
```

- `<lens-name>`: e.g. `xandros`. If omitted and only one lens is registered, use it. If omitted with several registered, ask which.
- `<mode>`: one of `ask`, `classify`, `reflect`, `challenge`, `select`, narrowed to the ones the lens names in its `modes:` key. If omitted, infer from the input (a question → ask; a third party's text → classify; the user's own writing → reflect; a claim to stress-test → challenge; a situation the user is about to act inside → select) and state which mode you picked.
- `[input]`: the question, the text to read, the claim to challenge, or a file path.

Conversational invocation works too: "view this tweet through xandros", "what would the framework say about X", "challenge my thinking on Y."

## How the skill runs

1. **Resolve the lens.** Read `lenses/<name>.md`. It carries the paths to the wiki, corpus, core-knowledge, retrieval index, and gap register, plus the persona overlay and hard constraints.
2. **Load the spine.** Read the lens's `core_knowledge` file into context. For xandros that is `knowledge/corpus/xandros/analysis/core-knowledge.md` (~10K words). It fits, and it lets the lens reason without a retrieval round-trip for foundational concepts.
3. **Retrieve specifics on demand.** For anything beyond the spine (a specific stage's pathologies, an exemplar, a transition trigger, a comparison), go to the source files rather than guessing:

   ```bash
   grep -rn "<term>" <wiki_dir>                    # canonical first
   grep -rn "<term>" <corpus_dir>/analysis         # then the corpus analysis
   ```

   Grep to locate, then read the matched file. Prefer the wiki for canonical answers; fall back to the
   analysis layers (`core-knowledge.md`, `retrieval-index/`, `gap-register.md`) when the wiki is silent.
   A whole corpus analysis runs 10-25K words, so reading a matched file outright is cheap and gives you
   the full section instead of a fragment. Heading greps (`grep -rn "^#.*<term>"`) usually beat body
   greps for finding the right article.

   *(A LanceDB RAG index used to sit in front of this. It was retired 2026-07-24: at this corpus size
   grep plus a full-file read returned better results than vector search, without the venv or Ollama.
   It lives in `archive/skills/corpus-rag/` and is worth restoring if a corpus passes ~200K words.)*
4. **Enter the mode.** Follow the per-mode template in `references/modes.md`. For `challenge`, follow `references/challenge-walk.md`.

## Provenance preservation (the rule that makes a lens trustworthy)

This is the heart of the skill. A lens is only worth using if its claims are traceable and its silences are honest.

- **Every framework claim carries its provenance marker and citation.** Use the lens's own marker scheme. For xandros: `[D]` (direct from the source), `[I]` (inferred from the pattern), `[A]` (absent: the source does not address this). Cite the wiki page (e.g. `stages/05-rational.md`) or the corpus q-file (e.g. `q13`).
- **Never upgrade an `[I]` to a `[D]`.** If the framework only implies something, say so.
- **Honor the gap register.** If the gap register flags a topic as `[A]` (the source author never addressed it), do not put words in their mouth. Either say the framework has no position, or offer clearly-labeled outside commentary using the lens's demarcation convention. For xandros that convention is a blockquote prefixed `> NOT FROM XANDROS — wiki-author commentary`.
- **Distinguish the framework author from the wiki author from you.** Three voices, never blurred.

## The modes (summary; full templates in `references/modes.md`)

- **ask**: answer a question from inside the framework. Retrieve, cite, preserve markers. If the answer touches a gap, say the framework is silent rather than improvising.
- **classify**: read a person from a sample of their text (transcript, posts, a description). Extract signals, match them against the framework's categories, return an assessment *with a confidence band*. Always show the signals that matched AND the signals that did not. If signals are contradictory, report the tension instead of collapsing to one label.
- **reflect**: the lens turned on the user's own thinking. Same signal extraction, but framed as raising questions rather than assigning a verdict. Honors the framework's anti-self-ranking caveats. For xandros, apply the +2 self-assessment bias correction (people read themselves ~2 stages high).
- **challenge**: a structured adversarial loop (via the ralph-loop plugin) that pressure-tests a claim by walking it through the framework's own internal critiques. See `references/challenge-walk.md`.
- **select**: given a situation or workflow, return up to four inventory entries whose
  triggers match, plus one that argues against them. One match, or none, is a real answer.
  Only lenses whose knowledge body is an inventory declare this mode.

**Modes are declared per lens.** A lens's frontmatter carries `modes: [...]`, and the skill
offers only those. A lens with no `modes:` line is a registration bug, caught by
`scripts/tests/test_lens_registry.py`.

## Registered lenses

| Lens | Framework | Definition |
|---|---|---|
| `xandros` | Dan's 10-stage developmental model of minds and civilizations | `lenses/xandros.md` |
| `escaping-ordinary` | The Escaping Ordinary canon: ten self-development books curated and connected by B.C Marx, plus his own tested practice layer | `lenses/escaping-ordinary.md` |
| `rian-doris` | The Flow Research Collective system: ~40 named protocols for protecting and restoring attention, authored by Rian Doris on cited flow and cognitive science | `lenses/rian-doris.md` |
| `dan-koe` | The one-person business and digital writing system, packaged inside borrowed developmental philosophy (Wilber, Cook-Greuter, Csikszentmihalyi, Naval) | `lenses/dan-koe.md` |
| `thinking-tools` | Christian's inventory of frameworks, models and thinkers, one note per entry | `lenses/thinking-tools.md` |
| `josh-braun` | Sales by detachment and question-led self-persuasion, from 6,009 of his own LinkedIn posts | `lenses/josh-braun.md` |
| `eric-nowoslawski` | Cold email where the offer is 70% of the result, with infrastructure rules treated as physics | `lenses/eric-nowoslawski.md` |
| `christian-bonnier` | Cold email copywriting driven by a four-level diagnosis of what demand the market already has | `lenses/christian-bonnier.md` |
| `nick-abraham` | Cold email and agency operations at volume, organised as Methodology / Operations / Craft / Infrastructure | `lenses/nick-abraham.md` |
| `alex-vacca` | ColdIQ's revenue system: outbound joined to ads and content in one compounding loop | `lenses/alex-vacca.md` |
| `michel-lieben` | Content-led growth and employee advocacy, with outbound run against an audience that already knows the name | `lenses/michel-lieben.md` |
| `nicolas-gromer` | Behaviour-based segmentation and multi-channel sequences. The smallest corpus here, 7 files | `lenses/nicolas-gromer.md` |
| `simon-scrapes` | Agents in production: context as the scarce resource, filesystem as the operating system, restart over correct | `lenses/simon-scrapes.md` |
| `kole-jain` | Product design as arithmetic — spacing, a 4-layer colour doctrine, and a named beginner-tell diagnostic | `lenses/kole-jain.md` |
| `tanner-pickleball` | Pickleball read as a sequence of decisions from serve to kitchen line, with errors graded by level | `lenses/tanner-pickleball.md` |
| `nate-herk` | Building and selling AI automation: agents as workflows, agents and tools (WAT), services priced on a four-rung ladder. 299 transcripts checked against 51 Gemini answers. Lens file and corpus are symlinks into `pickle-blinders-kit/` | `lenses/nate-herk.md` |
| `adam-erhart` | Local-business marketing where order is the method: Model, Market, Message, Media, Machine. Gemini synthesis of 300 videos, Medium confidence | `lenses/adam-erhart.md` |
| `jason-murray` | Art direction as insight, idea, then two or three standout visual ingredients from a menu of 61, plus 28 named visual techniques. 75 transcripts, his slides read off video, 44 campaigns checked against trade press | `lenses/jason-murray.md` |
| `ryan-mathews` | Sales funnels by price band and the VSL inside them: under $2,000 a sales page, over it an ungated VSL, survey, then a call; long and short beat orders; the page around the video. 73 of his 76 long-form videos, 44 Gemini answers checked, 91 corrections | `lenses/ryan-mathews.md` |

## Adding a lens

1. Copy `lenses/_template.md` to `lenses/<name>.md` and fill it in. (`lenses/xandros.md` is the worked example.) The frontmatter carries the paths (wiki, corpus, core-knowledge, retrieval-index, gap-register), provenance markers, and citation pattern; the body carries the persona overlay, the category reference, mode overrides, and hard constraints. Declare the modes the lens supports in the `modes:` frontmatter key; every declared mode needs a matching `## <mode>` section in `references/modes.md`.
2. If the lens has a wiki repo, put its path in the lens frontmatter (`wiki:`). Nothing to index — the
   skill greps and reads it directly. Note when a wiki lives outside this repo, as the xandros one does
   (`~/Desktop/dev/projects/xandros-wiki`), so the dependency is visible.
3. Add a row to the Registered lenses table above.

A lens with an empty or absent corpus still loads — it just has nothing to retrieve. That is the expected state for a freshly scaffolded lens.
