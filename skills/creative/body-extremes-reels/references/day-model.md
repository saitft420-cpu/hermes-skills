# Day model: % lost to day labels

Build the model in stdlib Python (`model.py`) and tag every parameter to a saved source. Label judgement calls as judgement calls. Print a low / mid / high table plus a REF run at comfortable conditions, and write `MODEL-RESULTS.md` with the assumptions spelled out.

## Inputs (dehydration example)
- **Body mass:** use the national reference weight (PH: PDRI 2015 adult 60.5 kg).
- **Total body water:** about 59% of body weight (IOM DRI).
- **Urine:** tapers from 1.5 L/day down to a floor of about 0.5 L/day.
- **Insensible loss:** skin about 0.45 L/day, breath about 0.30 L/day.
- **Metabolic water:** about 0.16-0.18 L/day with no food. It lowers the water deficit but not the scale loss, because fuel mass leaves as CO2 and water.
- **Sweat:** use a heat-balance identity: energy × share lost by evaporation ÷ 2.43 kJ per g. That share is the weakest input, so show a sensitivity table (0.60 → 0.90 moved the death-range crossing from about 70 h to about 52 h). Taper the sweat once the deficit is large, and state the taper as an assumption.

## Units
Sources mix % body weight and % body water. Track both. Convert with the body-water fraction, and flag where one source's ladder overlaps another's: Tipton's 8-10% body weight is already about 14-17% body water.

## Validation
- The REF run should land near the sourced survival range (NASA: 7-10 days temperate).
- The hot runs should land near "as little as 3 days".
- Report any disagreement with older tables (e.g. Adolph 1947 runs 1-3 days slower than a constant-heat model).

## Putting it on screen
- Use the MID scenario for the day cards, with the range in fine print.
- Place each symptom on the day the model crosses its threshold. For example, if 15% body water is crossed around hour 57, that belongs on Day 3, not Day 4.
- Have the checker recompute every number the voice states, straight from the model.
