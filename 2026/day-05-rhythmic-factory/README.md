# 2026 · Day 5: Rhythmic Factory

**[Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-05-rhythmic-factory/rhythmic-factory.xlsx)** · [PSOSF file](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-05-rhythmic-factory/rhythmic-factory.psosf) · [LinkedIn carousel](rhythmic-factory-carousel.pdf) · [LinkedIn post](linkedin-post.md) · [The puzzle](https://adventofcode.com/2026/day/5)

![How to install Zen and run this puzzle](how-to-install-zen.png)

A fancy microwave with strange buttons: type digits, multiply, divide, swap digits, convert to octal, backspace. Which numbers can you reach in at most three presses? Press every button on every number at once, three times over, and let grouping keep each number once.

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
| Button Count | How many buttons: one per [. |
| Button List | generate-rows: one row per button, split and read by formulas, with a fail check. |
| Start | The screen's starting 0, kept as data. |
| Press 1 | cartesian-product: every button on 0. |
| Reached 1 | group: each new value once. |
| Press 2 | cartesian-product: every button on every value. |
| Reached 2 | group: each value once. |
| Press 3 | cartesian-product: the third press. |
| Reached 3 | group: each value once. |
| All Values | from four sheets at once, then group: every value counted once. |
| Answer | The sum. |

**Checks and tests**

- fail stops the run when a button isn't one of the six kinds, or divides by 0.
- not-blank makes sure the line of buttons was pasted.
- Two tests travel inside the file: a made-up microwave, and a button that can't be read.

**What the specs taught us:** from can stack several worksheets, so collecting the values from every press takes one directive.

- The reference shows from with two worksheets but doesn't say it stacks their rows, or what happens when their columns differ. This model relies on stacking.
- VALUE isn't on the supported function list, so text becomes a number with NUMBERVALUE. A worksheet holding only =0 counts as input, so Start holds a typed 0.

## The directives

Each directive is written in the header comment of its column, exactly as below.

**Buttons**, column `buttons`

| Directive | What it does |
| --- | --- |
| `pebblestream:not-blank` | Every row must have a value here, or the run stops. |

**Button List**, column `n`

| Directive | What it does |
| --- | --- |
| `pebblestream:generate-rows("'Button Count'!$A$2")` | Makes one row for each button on the microwave. |

**Button List**, column `not a button`

| Directive | What it does |
| --- | --- |
| `pebblestream:fail` | If this column is TRUE on any row, the run stops with an error. |

**Press 1**, column `value`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Start")` | Takes every row of “Start” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Button List")` | Pairs every row with every row of “Button List”. |

**Reached 1**, column `value`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Press 1")` | Takes every row of “Press 1” as this worksheet's starting rows. |
| `pebblestream:group("next")` | Collapses the rows into one row for each distinct “next”. |
| `pebblestream:header-map("next", "value")` | Renames “next” to “value”. |

**Press 2**, column `value`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Reached 1")` | Takes every row of “Reached 1” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Button List")` | Pairs every row with every row of “Button List”. |

**Reached 2**, column `value`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Press 2")` | Takes every row of “Press 2” as this worksheet's starting rows. |
| `pebblestream:group("next")` | Collapses the rows into one row for each distinct “next”. |
| `pebblestream:header-map("next", "value")` | Renames “next” to “value”. |

**Press 3**, column `value`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Reached 2")` | Takes every row of “Reached 2” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Button List")` | Pairs every row with every row of “Button List”. |

**Reached 3**, column `value`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Press 3")` | Takes every row of “Press 3” as this worksheet's starting rows. |
| `pebblestream:group("next")` | Collapses the rows into one row for each distinct “next”. |
| `pebblestream:header-map("next", "value")` | Renames “next” to “value”. |

**All Values**, column `value`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Start", "Reached 1", "Reached 2", "Reached 3")` | Stacks the rows of all four worksheets as this worksheet's starting rows. |
| `pebblestream:group("value")` | Collapses the rows into one row for each distinct “value”. |

Learn more about PebbleScript at [docs.pebblestream.com](https://docs.pebblestream.com). Claude wrote these directives in PebbleScript JSON Notation (`source/pebblescript.json`), and `tools/build.clj` turned them into this text with the official converter in the [PSOSF libraries](https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf).
