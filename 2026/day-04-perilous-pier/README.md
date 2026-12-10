# 2026 · Day 4: Perilous Pier

**[Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-04-perilous-pier/perilous-pier.xlsx)** · [PSOSF file](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-04-perilous-pier/perilous-pier.psosf) · [LinkedIn carousel](perilous-pier-carousel.pdf) · [LinkedIn post](linkedin-post.md) · [The puzzle](https://adventofcode.com/2026/day/4)

![How to install Zen and run this puzzle](how-to-install-zen.png)

Damaged barcodes, with ? where a color can't be read. A printer repeats a short pattern of colors. Part 1: the shortest pattern for each barcode. Part 2: the lines were one long barcode all along. Try every pattern length at once, and let grouping find the conflicts.

Claude, Anthropic's AI, wrote this solution: the PebbleScript directives in JSON Notation (`source/pebblescript.json`), the worksheets (`source/model/`), and the tests. The spreadsheet holds made-up sample data, never a real puzzle input or answer.

## Run it

1. [Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-04-perilous-pier/perilous-pier.xlsx) and open it in Excel, desktop or web.
2. Add the free [Pebble Stream Zen add-in](https://appsource.microsoft.com/product/office/WA200006982) and sign up with your email.
3. Paste your own puzzle input into **Barcodes**, replacing the sample data.
4. In Zen, click **Validate**, then **Execute**. The answers appear in **Answer**.

## How it works

| Worksheet | What it does |
| --- | --- |
| Barcodes | Your puzzle input: one barcode per row. Data only. |
| Search Limit | Part 2: the longest pattern to try. An input you can raise. |
| Numbered | Numbers each barcode, measures it, and finds where it starts in the long barcode. |
| Max Length | The longest barcode. |
| Total Length | Part 2: the long barcode's length, capped by the search limit. |
| Positions | generate-rows: one row per position. |
| Periods | generate-rows: one row per pattern length to try. |
| Lengths | Part 2, generate-rows: one row per pattern length to try. |
| Characters | cartesian-product: every position of every barcode. |
| Known Colors | filter: only the colors that can be read, each with a number from 1 to 6. |
| Known Slots | cartesian-product: each color under every pattern length. |
| Slot Colors | group: the different colors each instruction must print. |
| Slots | group and sum: instructions asked to print two colors. |
| Period Check | group and sum: conflicts per barcode and length. |
| Shortest | filter, group and min: the shortest length with no conflicts. |
| Printer | outer-join: every barcode with its instruction count. |
| Long Slots | Part 2, cartesian-product: each readable color under every length. |
| Long Slot Colors | Part 2, group with min and max: two colors on one instruction show up as low ≠ high. |
| Long Check | Part 2, group and sum: conflicts per length. |
| Fewest | Part 2, filter: the lengths with no conflicts. |
| Answer | Both answers, and a warn if the search limit was too low. |

**Checks and tests**

- fail stops the run when a barcode holds anything but r, o, y, g, b, v or ?.
- A barcode with nothing readable still needs one instruction: the outer-join keeps it, and its count is 1.
- warn flags a part 2 search limit too low to find any length that works.
- Three tests travel inside the file: 200 made-up barcodes, a stray character, and a limit that's too low.

**What the specs taught us:** min and max can read the same column in one group, so a single group spots every instruction asked for two colors.

- Zen doesn't support the filter value "<>?", though the checker passed it. Claude switched to a TRUE/FALSE readable column.
- The reference doesn't say what the equal group sub-directive does, so part 2 compares min and max instead.
- A spreadsheet can't loop until it finds an answer, so part 2 tries lengths up to a search limit and warns when that's too low.

## The directives

Each directive is written in the header comment of its column, exactly as below.

**Barcodes**, column `barcode`

| Directive | What it does |
| --- | --- |
| `pebblestream:not-blank` | Every row must have a value here, or the run stops. |

**Search Limit**, column `limit`

| Directive | What it does |
| --- | --- |
| `pebblestream:not-blank` | Every row must have a value here, or the run stops. |

**Numbered**, column `barcode`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Barcodes")` | Takes every row of “Barcodes” as this worksheet's starting rows. |

**Positions**, column `position`

| Directive | What it does |
| --- | --- |
| `pebblestream:generate-rows("'Max Length'!$A$2")` | Makes as many rows as the longest barcode has colors. |

**Periods**, column `p`

| Directive | What it does |
| --- | --- |
| `pebblestream:generate-rows("'Max Length'!$A$2")` | Makes as many rows as the longest barcode has colors. |

**Lengths**, column `q`

| Directive | What it does |
| --- | --- |
| `pebblestream:generate-rows("'Total Length'!$B$2")` | Makes one row per length to try: the long barcode's length or the search limit, whichever is smaller. |

**Characters**, column `id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Numbered")` | Takes every row of “Numbered” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Positions")` | Pairs every row with every row of “Positions”. |
| `pebblestream:filter("position", "<="&"length")` | Keeps only the rows where “position” is at most “length”. |

**Characters**, column `not a color`

| Directive | What it does |
| --- | --- |
| `pebblestream:fail` | If this column is TRUE on any row, the run stops with an error. |

**Known Colors**, column `id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Characters")` | Takes every row of “Characters” as this worksheet's starting rows. |
| `pebblestream:filter("readable")` | Keeps only the rows where “readable” is TRUE. |

**Known Slots**, column `id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Known Colors")` | Takes every row of “Known Colors” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Periods")` | Pairs every row with every row of “Periods”. |
| `pebblestream:filter("p", "<="&"length")` | Keeps only the rows where “p” is at most “length”. |

**Slot Colors**, column `id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Known Slots")` | Takes every row of “Known Slots” as this worksheet's starting rows. |
| `pebblestream:group("id", "p", "slot", "color")` | Collapses the rows into one row for each distinct “id”, “p”, “slot” and “color”. |

**Slots**, column `id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Slot Colors")` | Takes every row of “Slot Colors” as this worksheet's starting rows. |
| `pebblestream:group("id", "p", "slot")` | Collapses the rows into one row for each distinct “id”, “p” and “slot”. |
| `pebblestream:sum("colors")` | Adds up “colors” within each group. |

**Period Check**, column `id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Slots")` | Takes every row of “Slots” as this worksheet's starting rows. |
| `pebblestream:group("id", "p")` | Collapses the rows into one row for each distinct “id” and “p”. |
| `pebblestream:sum("conflict", "conflicts")` | Adds up “conflict” within each group into “conflicts”. |

**Shortest**, column `id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Period Check")` | Takes every row of “Period Check” as this worksheet's starting rows. |
| `pebblestream:filter("conflicts", "<1")` | Keeps only the rows where “conflicts” is less than 1. |
| `pebblestream:group("id")` | Collapses the rows into one row for each distinct “id”. |
| `pebblestream:min("p", "shortest")` | Takes the smallest “p” within each group into “shortest”. |

**Printer**, column `id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Numbered")` | Takes every row of “Numbered” as this worksheet's starting rows. |
| `pebblestream:outer-join("Shortest", "id", "id")` | Pairs each row with every row of “Shortest” where “id” equals its “id”. Rows with no match are kept too. |

**Long Slots**, column `spot`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Known Colors")` | Takes every row of “Known Colors” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Lengths")` | Pairs every row with every row of “Lengths”. |

**Long Slot Colors**, column `q`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Long Slots")` | Takes every row of “Long Slots” as this worksheet's starting rows. |
| `pebblestream:group("q", "slot")` | Collapses the rows into one row for each distinct “q” and “slot”. |
| `pebblestream:min("code", "low")` | Takes the smallest “code” within each group into “low”. |
| `pebblestream:max("code", "high")` | Takes the largest “code” within each group into “high”. |

**Long Check**, column `q`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Long Slot Colors")` | Takes every row of “Long Slot Colors” as this worksheet's starting rows. |
| `pebblestream:group("q")` | Collapses the rows into one row for each distinct “q”. |
| `pebblestream:sum("conflict", "conflicts")` | Adds up “conflict” within each group into “conflicts”. |

**Fewest**, column `q`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Long Check")` | Takes every row of “Long Check” as this worksheet's starting rows. |
| `pebblestream:filter("conflicts", "<1")` | Keeps only the rows where “conflicts” is less than 1. |

**Answer**, column `limit too low`

| Directive | What it does |
| --- | --- |
| `pebblestream:warn` | If this column is TRUE on any row, the run finishes but raises a warning. |

Learn more about PebbleScript at [docs.pebblestream.com](https://docs.pebblestream.com). Claude wrote these directives in PebbleScript JSON Notation (`source/pebblescript.json`), and `tools/build.clj` turned them into this text with the official converter in the [PSOSF libraries](https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf).
