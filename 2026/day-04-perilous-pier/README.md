# 2026 · Day 4: Perilous Pier

**[Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-04-perilous-pier/perilous-pier.xlsx)** · [PSOSF file](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-04-perilous-pier/perilous-pier.psosf) · [LinkedIn carousel](perilous-pier-carousel.pdf) · [LinkedIn post](linkedin-post.md) · [The puzzle](https://adventofcode.com/2026/day/4)

![How to install Zen and run this puzzle](how-to-install-zen.png)

Damaged barcodes, with ? where a color can't be read. A printer repeats a short pattern of colors. What's the shortest pattern for each barcode? Try every pattern length at once, and let grouping find the conflicts.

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
| Numbered | Numbers each barcode and measures it. |
| Max Length | The longest barcode. |
| Positions | generate-rows: one row per position. |
| Periods | generate-rows: one row per pattern length to try. |
| Characters | cartesian-product: every position of every barcode. |
| Known Colors | filter: only the colors that can be read (readable is TRUE). |
| Known Slots | cartesian-product: each color under every pattern length. |
| Slot Colors | group: the different colors each instruction must print. |
| Slots | group and sum: instructions asked to print two colors. |
| Period Check | group and sum: conflicts per barcode and length. |
| Shortest | filter, group and min: the shortest length with no conflicts. |
| Printer | outer-join: every barcode with its instruction count. |
| Answer | Adds up the instructions. |

**Checks and tests**

- fail stops the run when a barcode holds anything but r, o, y, g, b, v or ?.
- A barcode with nothing readable still needs one instruction: the outer-join keeps it, and its count is 1.
- Two tests travel inside the file: 200 made-up barcodes, and a stray character.

**What the specs taught us:** filter runs before group on the same worksheet, so Shortest drops the conflicting lengths and takes the minimum in one step.

- Zen doesn't support a filter value of "<>?": Known Colors came out empty and the next worksheet stopped. The checker passed it, and the reference doesn't say which literal values filter accepts. Claude switched to a TRUE/FALSE readable column.
- The reference names equal as a group sub-directive but doesn't say what it does, so counting distinct colors takes two groups.
- outer-join leaves a joined column empty when nothing matches; ISBLANK turns that into the one-instruction answer.

## The directives

Each directive is written in the header comment of its column, exactly as below.

**Barcodes**, column `barcode`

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

Learn more about PebbleScript at [docs.pebblestream.com](https://docs.pebblestream.com). Claude wrote these directives in PebbleScript JSON Notation (`source/pebblescript.json`), and `tools/build.clj` turned them into this text with the official converter in the [PSOSF libraries](https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf).
