# Day-by-day model (turn % loss into DAY labels)

Worked example: `outputs/content/body-extremes/ep01-no-water/model.py`, `MODEL-RESULTS.md`, `check_quotes_dayx.py`.

1. Write the model in stdlib Python and tag every parameter to a saved source. Label judgement calls as such.
   - Body mass: the national reference weight (PH: PDRI 60.5 kg) when survey tables can't be fetched.
   - Body-water fraction: IOM ~59%.
   - Obligatory losses: the urine floor of ~0.5 L/day, skin and breath losses, and metabolic water (small with no food).
2. Derive sweat from a heat-balance identity: resting energy x share lost by evaporation / 2.43 kJ per g. The evaporation share is the weakest input, so show a sensitivity table instead of claiming precision.
3. Run low / mid / high scenarios plus a reference run at comfortable conditions. Sanity-check the results against the sources' survival ranges (e.g. NASA 7-10 days temperate; "as little as 3 days" in heat), and say where the model disagrees (it ran 1-3 days faster than Adolph's 1947 shade table).
4. Track % body weight and % body water separately. The ladders overlap: 8-10% of body weight is already ~14-17% of body water.
5. Metabolic water lowers the water deficit but not the weight lost on the scale, because fuel mass leaves as CO2 and water.
6. Map each DAY to the thresholds crossed by the end of it, in the mid scenario. Put the range in on-screen fine print, and make sure the day that carries "death range" matches the crossing hour. A crossing at hour ~57 belongs to Day 3, not Day 4.
7. Have the checker re-compute every number the voice or the fine print states from the model output.
