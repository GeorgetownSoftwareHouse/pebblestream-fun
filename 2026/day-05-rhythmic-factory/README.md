# 2026 · Day 5: Rhythmic Factory

**[Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-05-rhythmic-factory/rhythmic-factory.xlsx)** · [PSOSF file](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-05-rhythmic-factory/rhythmic-factory.psosf) · [LinkedIn carousel](rhythmic-factory-carousel.pdf) · [LinkedIn post](linkedin-post.md) · [The puzzle](https://adventofcode.com/2026/day/5)

![How to install Zen and run this puzzle](how-to-install-zen.png)

A fancy microwave with strange buttons: type digits, multiply, divide, swap digits, convert to octal, backspace. Part 1: every number within three presses. Part 2: every number at all, on a four-digit screen. Press every button on every number at once, round after round, with a stay button for fewer presses, and let grouping keep each number once.

Claude, Anthropic's AI, wrote this solution: the PebbleScript directives in JSON Notation (`source/pebblescript.json`), the worksheets (`source/model/`), and the tests. The spreadsheet holds made-up sample data, never a real puzzle input or answer.

## Run it

1. [Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-05-rhythmic-factory/rhythmic-factory.xlsx) and open it in Excel, desktop or web.
2. Add the free [Pebble Stream Zen add-in](https://appsource.microsoft.com/product/office/WA200006982) and sign up with your email.
3. Paste your own puzzle input into **Buttons**, replacing the sample data.
4. In Zen, click **Validate**, then **Execute**. The answers appear in **Answer**.

## How it works

| Worksheet | What it does |
| --- | --- |
| Buttons | Input: the line of buttons, pasted into one cell. |
| Button Count | How many buttons, plus one for stay. |
| Button List | generate-rows: row 0 is a stay button, then one row per button, read by formulas, with a fail check. |
| Start | The screen's starting 0, kept as data. |
| Press 1 | cartesian-product: every button on 0. |
| Reached 1 | group: each new value once. |
| Press 2 | cartesian-product: every button on every value. |
| Reached 2 | group: each value once. |
| Press 3 | cartesian-product: the third press. |
| Reached 3 | group: every value within three presses, once. |
| Step 1 | Part 2: every button on 0, with the four-digit limit. |
| Seen 1 | group: each value once. |
| Steps 2 to 20 | The same pair of worksheets, 19 more times: Step k presses, Seen k groups. |
| Answer | Both sums, and a warn if round 20 still found new values. |

**Checks and tests**

- fail stops the run when a button isn't one of the six kinds, or divides by 0.
- warn flags part 2 if round 20 still found new values, so the answer would need more rounds.
- Two tests travel inside the file: a made-up microwave, and a button that can't be read.

**What the specs taught us:** A spreadsheet can't loop until nothing changes, so part 2 unrolls 20 rounds and checks that the last one found nothing new.

- Zen rejected renaming a grouped column to value when value was already taken. The checker passed it and should catch it.
- VALUE isn't supported, so NUMBERVALUE turns text into numbers. A sheet holding only =0 counts as input, so Start holds a typed 0.
- Part 2 is a loop until nothing changes. Zen unrolls it into 40 worksheets; Flow's iterative workflows could run one round per pass instead.

## The directives

Each directive is written in the header comment of its column, exactly as below.

**Buttons**, column `buttons`

| Directive | What it does |
| --- | --- |
| `pebblestream:not-blank` | Every row must have a value here, or the run stops. |

**Button List**, column `n`

| Directive | What it does |
| --- | --- |
| `pebblestream:generate-rows("'Button Count'!$B$2")` | Makes one row for each button, plus one for the stay button. |

**Button List**, column `not a button`

| Directive | What it does |
| --- | --- |
| `pebblestream:fail` | If this column is TRUE on any row, the run stops with an error. |

**Press 1**, column `v0`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Start")` | Takes every row of “Start” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Button List")` | Pairs every row with every row of “Button List”. |

**Reached 1**, column `v1`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Press 1")` | Takes every row of “Press 1” as this worksheet's starting rows. |
| `pebblestream:group("v1")` | Collapses the rows into one row for each distinct “v1”. |

**Press 2**, column `v1`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Reached 1")` | Takes every row of “Reached 1” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Button List")` | Pairs every row with every row of “Button List”. |

**Reached 2**, column `v2`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Press 2")` | Takes every row of “Press 2” as this worksheet's starting rows. |
| `pebblestream:group("v2")` | Collapses the rows into one row for each distinct “v2”. |

**Press 3**, column `v2`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Reached 2")` | Takes every row of “Reached 2” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Button List")` | Pairs every row with every row of “Button List”. |

**Reached 3**, column `v3`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Press 3")` | Takes every row of “Press 3” as this worksheet's starting rows. |
| `pebblestream:group("v3")` | Collapses the rows into one row for each distinct “v3”. |

**Step 1**, column `v0`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Start")` | Takes every row of “Start” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Button List")` | Pairs every row with every row of “Button List”. |

**Seen 1**, column `u1`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Step 1")` | Takes every row of “Step 1” as this worksheet's starting rows. |
| `pebblestream:group("u1")` | Collapses the rows into one row for each distinct “u1”. |

**Answer**, column `still growing`

| Directive | What it does |
| --- | --- |
| `pebblestream:warn` | If this column is TRUE on any row, the run finishes but raises a warning. |

Learn more about PebbleScript at [docs.pebblestream.com](https://docs.pebblestream.com). Claude wrote these directives in PebbleScript JSON Notation (`source/pebblescript.json`), and `tools/build.clj` turned them into this text with the official converter in the [PSOSF libraries](https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf).
