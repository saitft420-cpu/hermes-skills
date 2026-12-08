---
name: tournament-scheduling
description: "Use when scheduling a round-robin or bracket tournament."
---

# Tournament scheduling (round robin + knockout)

For Sai's club tournaments (pickleball at OPC, usually doubles pairs, 2 courts, evening slots). Output = a match order that fits the time window, per-pair wait stats, and a printable xlsx.

## Procedure

1. **Pin down the format before computing.** Confirm: number of pairs, groups, courts, games per pair, time window, average game length, knockout stage (top N → semis → final), and **scoring system**.
   - Pickleball doubles default to **side-out scoring** for Sai's club, not rally. Ask if it isn't stated. Side-out games to 11 run about 15–20 min, not 12, and that changes whether the schedule fits.
2. **Check the time budget.** Total group games = groups × C(n,2). Rounds = games / courts. Slot = game length + about 3 min changeover. Add the semis (parallel on both courts) and the final, then report the buffer before the end time. If it doesn't fit, offer shorter games (to 9 or 7) or a cap rule.
3. **Cap rules must suit the scoring.** With side-out, "one more point" can take many rallies. Use "switch to rally scoring at the cap" or "next rally wins".
4. **Generate the match order.** Run `scripts/rr_order.py [n] [slot_min] [HH:MM]`. One group per court, with the same order on both courts. Hard constraint: no pair plays back-to-back. Optimise for the smallest maximum gap and even gaps. A circle-method order with byes (the kind users paste from spreadsheets) usually contains back-to-backs once flattened onto one court, so always check it.
5. **Report wait times per pair:** first game time, average and longest wait between games, any back-to-backs, and which pairs finish last and go straight into the semis (flag it as a fairness issue).
6. **Deliver an xlsx** in `sai-pms/outputs/`. Sheet 1 has #, time, Court 1 (Group A) match, score cells, Court 2 (Group B) match, score cells, then the SF/F rows. Sheet 2 has the per-pair schedule (6 game times with opponent #, avg/max wait). Use real team names from the user's sheet or screenshot. Build it with `uv run --with openpyxl python <script>`. Send it as MEDIA:.

## Conventions
- Semis: A1 vs B2 and B1 vs A2 in parallel. Final on Court 1.
- Tiebreakers: wins → head-to-head → point differential → points for.
- Times shown as 12-hour PM in the PH evening.
- Keep the chat answer to a table plus short notes. The xlsx carries the detail.
