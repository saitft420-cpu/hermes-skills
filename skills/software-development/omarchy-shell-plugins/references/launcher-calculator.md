# Raycast-style calculator for a launcher or command bar

Raycast is closed source and runs on macOS only. Reconstruct its behaviour
from its manual (`manual.raycast.com/calculator`), which lists example
queries. When you report back, say that the result is a behavioural
reconstruction, and that caption wording is an approximation.

## Engine (no eval)

Use a tokenizer and a recursive-descent parser. Every value is a quantity
`{ v, u, pct }`, where `u` is a unit or null.

The tokenizer handles:

- `0x`, `0b` and `0o` literals. A literal alone counts as an operation, so
  `0xff` answers 255.
- `10k`, `2.5K`, `3M` and `1bn` written right after the digits. Lowercase
  `m` stays meters, so Kelvin has to be spelled `kelvin`.
- Functions win over unit aliases only when `(` follows or the alias is
  shorter. For example `min(1,2)` is a function, but `5 min` is minutes.
- A unit token followed by `^2`, `²` or `³` becomes an area or volume
  unit. Do this in the tokenizer, otherwise `2 m^2` parses as (2 m)².
- A lone `x` between operands means multiply.

The parser applies these unit rules:

- `+` and `-`: the last unit wins (`5 feet + 1m` → 2.524 m). A plain
  number takes the other side's unit. A percentage on the right is
  relative (`10kg + 20%` → 12 kg).
- Compound amounts of the same dimension add up, in the first unit
  (`1h 30min`, `2 hours and 30 mins`, `2h30m`, `6'2"`). Absorb them in
  `primary` right after the number+unit (an optional `and` token between
  parts), so they bind tighter than operators: `2h 30min / 3` is
  (2h 30min) / 3. After a time unit, a bare `m` is minutes. Time aliases
  may be followed directly by a digit (`2h30m`); other aliases may not.
  `H:MM[:SS]` tokenizes as a duration in hours, which is trivial alone so
  clock queries (`15:30 in london`) stay with the time provider. Any other
  adjacency multiplies (`2pi`, `3(4+1)`).
- A time answer that isn't whole in its unit shows as parts (`50 min`,
  `22 min 30 s`), with the decimal in the caption.
- `*`: length × length is an area, area × length is a volume, and speed ×
  time is a length.
- `/`: same dimension gives a plain ratio. Length / time is a speed: km →
  km/h, mi → mph, everything else m/s. Length / speed is a time. Area /
  length is a length.
- `sqrt` of an area is a length. Trig functions accept angle units, and a
  config `angle: deg` makes bare numbers degrees.
- Temperature conversions are affine: `base = v * factor + offset`.

Before parsing:

- Strip `what is`, `calculate`, `convert` and a trailing `?` or `=`.
- Rewrite word operators to symbols with case-insensitive `\b` regexes:
  plus, minus, times, multiplied by, divided by, over, to the power of,
  power, squared, cubed, square root of, percent, per (per becomes `/`, so
  `60 miles per hour` gives a speed).

Phrase forms are checked before the expression grammar:

- `X% off Y`, `X% on Y`
- `A is what % of B`, `A as a % of B`, `what % of B is A`
- `A is B% of what`
- `A to B is what %`
- `how many U in (a) Q`

Conversion targets come at the end, after `in`, `to`, `as`, `into` or
`->`. Try the separators from the last one backwards, and accept the first
split where both the left side and the target parse. Targets:

- a unit
- hex, binary, octal, decimal
- sci
- words
- timespan
- %
- `N dp`
- `N sf`

A bare number, or a bare quantity with no operation, is trivial and
returns nothing, so other providers keep those queries.

## Answer card

The row carries `calc: { question, spans, questionCaption, answer,
caption }`.

- The question is shown syntax-highlighted: numbers plain, operators and
  keywords in the accent colour, units dimmed.
- The question caption names the units involved (or Percentage / Discount
  / Question).
- The answer caption is the number in words plus the unit name, or the
  unit name alone when that would be too long.
- Under both sides is a hint line listing the three Enter actions below.

Actions:

- Enter copies the answer.
- Shift+Enter copies `question = answer`.
- Ctrl+Enter puts the answer back in the bar so the user can keep
  calculating.

Copying records `{q, a, copy, t}` to a cache JSON file, newest first,
deduplicated by question and capped at about 50. A `calc history` query
lists those entries.
