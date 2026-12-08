# Question Design Principles

How to generate effective extraction questions for NotebookLM notebooks. Principles drawn from multiple extraction runs across different notebook sizes (40 questions against 50-250 source notebooks).

## Core Principles

**Ask for exhaustive enumeration, not summaries.** "What are ALL of {subject}'s sequence structures?" yields a complete inventory. "What does {subject} think about sequences?" yields a vague summary. The word "ALL" forces the model to cross-reference multiple sources.

**Target one framework per question.** Each question should map to a specific process, framework, or decision set. "What is {subject}'s complete campaign process from start to finish?" is one question. Don't bundle "campaign process and deliverability setup" into a single question — you'll get shallow coverage of both.

**Request specific elements.** Tell the model exactly what to include: numbers, tools, steps, rules, examples, exceptions. "Include: the exact line-by-line structure, what each line must accomplish, common mistakes they warn against, and at least 3 different examples from different industries" is better than "explain how it works."

**Calibrate to notebook size.** A 200+ source notebook supports 40 deep questions. A 20-source notebook might only support 15-20 meaningful questions. Running too many questions against thin content produces padded, repetitive answers. Recon (Step 1) tells you where the depth is.

## Question Structure

### Domain Lanes

Organize questions into 5-8 domain lanes of 4-8 questions each. Each lane covers one coherent area of expertise.

Example lanes (operations-focused subject):
- Campaign Execution (Q1-Q6)
- Market Selection & Lead Sourcing (Q7-Q14)
- Retention & Customer Success (Q15-Q19)
- Deliverability & Infrastructure (Q20-Q25)
- Agency Growth (Q26-Q31)
- AI & Automation (Q32-Q33)
- Content & Positioning (Q34-Q36)
- Collaborative Sessions (Q37-Q40)

Example lanes (craft-focused subject):
- Sequence Architecture (Q1-Q5)
- Copy Craft (Q6-Q12)
- Deliverability (Q13-Q16)
- Targeting & Lists (Q17-Q20)
- Analytics & Optimization (Q25-Q27)
- Advanced Tactics (Q33-Q36)

### Question Progression Within a Lane

Start broad, then drill into specifics:
1. **Framework question:** "What is the complete process for X?" (captures the overview)
2. **Component questions:** "What are the rules for [specific part of X]?" (captures details)
3. **Edge case question:** "What does the subject say about [uncommon scenario]?" (captures nuance)
4. **Anti-pattern question:** "What does the subject explicitly warn against?" (captures constraints)

### The Sweep Question

Always include a final question that catches orphaned knowledge:

> "Are there any frameworks, tools, or strategies [subject] mentions that have not been covered in any of the previous topics? Any one-off tips, tricks, or insights that do not fit neatly into [list your domain lanes]?"

This catches things your domain structure missed. Include one of these in every extraction run.

### Collaborative Sessions

If the notebook contains interviews, panels, or joint sessions with other practitioners, dedicate questions to those specifically:

> "What does [subject]'s collaboration with [other person] reveal about [topic]?"

These often contain the most candid, least polished insights because the subject is responding in real-time rather than teaching a prepared lesson.

## Anti-Patterns

**Too broad:** "What does {subject} think about cold email?" — produces a generic summary that duplicates what more specific questions capture better.

**Too narrow:** "What subject line did {subject} use for the SaaS campaign in the third video?" — NotebookLM won't have enough context to answer this from cross-referenced sources.

**Leading questions:** "Why is {subject}'s approach better than traditional cold email?" — biases the response. Ask "How does {subject}'s approach differ from conventional wisdom?" instead.

**Redundant questions:** If Q7 asks about "list building tools" and Q11 asks about "lead enrichment tools," the answers will overlap heavily. Consolidate or clearly delineate scope.

## Calibrating Question Count

| Notebook Sources | Recommended Questions | Rationale |
|------------------|----------------------|-----------|
| 10-20 | 15-20 | Limited content; more questions = thinner answers |
| 20-50 | 25-35 | Moderate depth; good coverage without padding |
| 50-100 | 35-40 | Deep content; full 40-question extraction |
| 100+ | 40 | Rich content; 40 questions is the practical ceiling for answer quality (no daily query cap — never pace or split a run around one) |

## NotebookLM Response Characteristics

Understanding how NotebookLM responds helps design better questions:

- **Citation numbers** like `[1]`, `[2]` reference specific sources in the notebook. These are useful provenance markers but don't map to anything outside NotebookLM.
- **Cross-referencing:** Questions that ask "across all videos" or "from different examples" force NotebookLM to synthesize rather than pull from one source.
- **Structured output:** Asking for step-by-step, bulleted, or numbered responses produces more extractable content than asking for narrative summaries.
- **Word count variance:** Answers range from 200 to 900+ words. Short answers (<200) may indicate thin coverage for that topic — worth noting but not necessarily a problem.
