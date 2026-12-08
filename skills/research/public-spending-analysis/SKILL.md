---
name: public-spending-analysis
description: Use when checking if a gov project's cost makes sense.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [research, government, budget, DPWH, Philippines, benchmarking]
    related_skills: [grounded-citations]
---

# Public spending analysis (Philippines-first)

## When to Use
For questions like "is ₱X for this flyover/road/flood-control project justified?" or "where does the ₱51B figure come from?". The procedure traces budget and contract records, then benchmarks unit costs. Sai wants data, not opinion: trace the money, benchmark it, and name what's still unknown.

## Procedure

1. **Pin the figure's origin.** Separate proposal (NEP) from enacted (GAA) from contract amounts from releases (SARO/NCA). Most politically cited totals are GAA sums, not studies. Say plainly when no needs-based study exists.
2. **Pull project records** (do these in parallel):
   - `web_search` the project name plus "DPWH", "contract", "length", "lanes".
   - Contract records: lovethephilippines.com (DPWH Transparency Portal mirror with contract ID, amount, contractor, start/target dates, % progress). Barangay pages (`/lgu/<psgc>-<name>`) list every DPWH contract located there. Use these to find **all** contracts for one structure (substructure and superstructure are often separate years/contracts).
   - Specs and total project cost: DPWH regional office presentations, RDC/NEDA regional pages (rdc11.neda.gov.ph etc.), PIA, PNA, local news (SunStar, Edge Davao, MindaNews).
3. **Benchmark** against 3–5 comparable DPWH projects, using the same type, lane count, and era, ideally from the same region. Compute ₱/linear meter on **both** bases: elevated/structure length and total length with approaches. Comparing a total cost ÷ a partial length inflates the number.
4. **Adjust for legitimate drivers before calling anything high:**
   - Materials inflation from the PSA CMWPI/CMRPI year-on-year figures.
   - Right-of-way and utility relocation (water mains, power poles).
   - Keeping traffic lanes open underneath, foundation conditions, span design.
5. **List the discrepancies** as questions, not accusations. Examples:
   - Conflicting lengths across sources.
   - The contractor named in the portal differs from the one named publicly.
   - Estimate minus contracts found leaves an unaccounted gap.
   - No COA finding or PhilGEPS record.
6. **Name the documents that would settle it**, and offer to draft the eFOI request: Program of Work, DUPA (Detailed Unit Price Analysis), ABC, bid abstract, variation orders, and the total-project-cost breakdown. Get them via eFOI at foi.gov.ph from the District Engineering Office.

## Output shape
- Lead with a one-paragraph verdict.
- Then give tables: the project's facts with sources, then the benchmark with ₱M/m on both bases.
- Then three short sections: what could explain the gap, what doesn't add up, and what would settle it.
- Cite every number with a link.
- Never claim overpricing from benchmarks alone. Say what the benchmark can and can't distinguish.

## Pitfalls
- **Materials-level costing needs the POW/DUPA.** Without it, don't invent quantity takeoffs or ₱/m² rules from memory. Benchmark instead and request the documents, because unsourced unit costs read as findings.
- **When an extractor returns 403 or an empty JS shell, `curl -sL -A "Mozilla/5.0"` the page into $TMPDIR, then strip tags in Python.** lovethephilippines.com serves full server-rendered HTML this way. transparency.bettergov.ph renders client-side, so extraction returns nothing.
- **Don't treat a cheap outlier as the target.** A project built too cheaply can fail; Iloilo's Ungka flyover sank and its repair costs ballooned.
- **Allocation ≠ project cost.** A spokesperson's "₱2B for the flyover" may be the multi-year allocation; reconcile it against contract totals.

Reference data: `references/ph-flyover-benchmarks.md`. It holds comparable flyover costs and inflation figures already gathered; extend it when you benchmark new projects.
