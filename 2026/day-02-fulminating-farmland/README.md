# 2026 · Day 2: Fulminating Farmland

**[Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-02-fulminating-farmland/fulminating-farmland.xlsx)** · [PSOSF file](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-02-fulminating-farmland/fulminating-farmland.psosf) · [LinkedIn carousel](fulminating-farmland-carousel.pdf) · [LinkedIn post](linkedin-post.md) · [The puzzle](https://adventofcode.com/2026/day/2)

![How to install Zen and run this puzzle](how-to-install-zen.png)

A robot follows a program of colors along waypoints that repeat red, orange, yellow, green, blue, violet. How far does it travel? Part 2: rearrange the program so every move goes as far as possible. Part 1 turns a string into rows. Part 2 turns out to be a sort.

Claude, Anthropic's AI, wrote this solution: the PebbleScript directives in JSON Notation (`source/pebblescript.json`), the worksheets (`source/model/`), and the tests. The spreadsheet holds made-up sample data, never a real puzzle input or answer.

## Run it

1. [Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-02-fulminating-farmland/fulminating-farmland.xlsx) and open it in Excel, desktop or web.
2. Add the free [Pebble Stream Zen add-in](https://appsource.microsoft.com/product/office/WA200006982) and sign up with your email.
3. Paste your own puzzle input into **Program**, replacing the sample data.
4. In Zen, click **Validate**, then **Execute**. The answers appear in **Answer**.

## How it works

| Worksheet | What it does |
| --- | --- |
| Program | Your puzzle input: the robot's whole program in one cell. Data only. |
| Program Length | How many instructions the program holds. |
| Steps | generate-rows: one row per instruction, with the distance each move travels. |
| Rearranged | sort: the program reordered red, violet, blue, green, yellow, orange, walked again. |
| Answer | Adds up the distances for both parts. |

**Checks and tests**

- fail stops the run when an instruction isn't one of the six colors.
- The sort matches the puzzle's own greedy rule on all its examples and on 20,000 random programs.
- Two tests travel inside the file: a 1,000-instruction sample with both answers, and a bad color.

**What the specs taught us:** Rearranging is sorting: the greedy rule means using up the same color, then stepping back one color at a time. And a two-row template lets each row read the row above.

- generate-rows takes a cell reference inside quotes; the reference and library showed it unquoted. A fix is proposed.
- A two-row drag-down template (first row different, second repeated) carries state from row to row without lookups.
- A pasted program must fit in one Excel cell: 32,767 characters at most.

## The directives

Each directive is written in the header comment of its column, exactly as below.

**Program**, column `program`

| Directive | What it does |
| --- | --- |
| `pebblestream:not-blank` | Every row must have a value here, or the run stops. |

**Steps**, column `step`

| Directive | What it does |
| --- | --- |
| `pebblestream:generate-rows("'Program Length'!$A$2")` | Makes one row per instruction: as many rows as Program Length counts. |

**Steps**, column `not a color`

| Directive | What it does |
| --- | --- |
| `pebblestream:fail` | If this column is TRUE on any row, the run stops with an error. |

**Rearranged**, column `step`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Steps")` | Takes every instruction from Steps. |
| `pebblestream:sort("order", "step")` | Reorders the instructions red, violet, blue, green, yellow, orange, keeping each color's original order. |

Learn more about PebbleScript at [docs.pebblestream.com](https://docs.pebblestream.com). Claude wrote these directives in PebbleScript JSON Notation (`source/pebblescript.json`), and `tools/build.clj` turned them into this text with the official converter in the [PSOSF libraries](https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf).
