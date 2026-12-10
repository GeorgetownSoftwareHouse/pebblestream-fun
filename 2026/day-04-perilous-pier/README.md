# 2026 · Day 4: Perilous Pier

**[Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-04-perilous-pier/perilous-pier.xlsx)** · [PSOSF file](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-04-perilous-pier/perilous-pier.psosf) · [LinkedIn carousel](perilous-pier-carousel.pdf) · [LinkedIn post](linkedin-post.md) · [The puzzle](https://adventofcode.com/2026/day/4)

![How to install Zen and run this puzzle](how-to-install-zen.png)

Damaged barcodes, with ? where a color can't be read. A printer repeats a short pattern of colors. Part 1: the shortest pattern for each barcode. Part 2: the lines were one long barcode all along. Try every pattern length at once, and let grouping find the conflicts. For the long barcode, screen first, then check.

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
| Numbered | Numbers each barcode, measures it, and finds where it starts in the long barcode. |
| Max Length | The longest barcode. |
| Total Length | Part 2: the long barcode's length, and how many colors to sample. |
| Positions | generate-rows: one row per position. |
| Periods | generate-rows: one row per pattern length to try. |
| Lengths | Part 2, generate-rows: every length from 1 to the full barcode. |
| Characters | cartesian-product: every position of every barcode. |
| Known Colors | filter: only the colors that can be read, each numbered and coded 1 to 6. |
| Known Slots | cartesian-product: each color under every pattern length. |
| Slot Colors | group: the different colors each instruction must print. |
| Slots | group and sum: instructions asked to print two colors. |
| Period Check | group and sum: conflicts per barcode and length. |
| Shortest | filter, group and min: the shortest length with no conflicts. |
| Printer | outer-join: every barcode with its instruction count. |
| Sample | Part 2, filter: the first 30 readable colors. |
| Lookup | header-map: readable colors keyed by spot. |
| Reach | cartesian-product: each sampled color with every length. |
| Pairs | join: the color exactly q further along. |
| Sample Check | group and sum: clashes per length. |
| Candidates | outer-join: every length, clashes or not. |
| Shortlist | filter: lengths with no clash. |
| Finalists | filter: the 20 smallest. |
| Long Slots | cartesian-product: every color under each finalist. |
| Long Slot Colors | group with min and max: two colors on one instruction. |
| Long Check | group and sum: conflicts per finalist. |
| Fewest | filter: finalists with no conflicts. |
| Answer | Both answers, and a warn if no finalist works. |

**Checks and tests**

- fail stops the run when a barcode holds anything but r, o, y, g, b, v or ?.
- A barcode with nothing readable still needs one instruction: the outer-join keeps it, and its count is 1.
- Every worksheet stays under Excel's 1,048,576 rows: the screen samples at most 30 colors.
- warn flags the case where none of the 20 finalists works. Two tests travel inside the file.

**What the specs taught us:** Excel's row limit ruled out brute force: a quick screen shortlists lengths, and a full check confirms them.

- Zen doesn't support the filter value "<>?", though the checker passed it. Claude switched to a TRUE/FALSE readable column.
- The checker doesn't estimate row counts. A first draft needed 13.2 million rows; a warning when a cartesian product can pass 1,048,576 rows would catch that.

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

**Lengths**, column `q`

| Directive | What it does |
| --- | --- |
| `pebblestream:generate-rows("'Total Length'!$A$2")` | Makes one row for every length from 1 to the long barcode's full length. |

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

**Sample**, column `spot`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Known Colors")` | Takes every row of “Known Colors” as this worksheet's starting rows. |
| `pebblestream:filter("rank", "<="&"sample size")` | Keeps only the rows where “rank” is at most “sample size”. |

**Lookup**, column `target`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Known Colors")` | Takes every row of “Known Colors” as this worksheet's starting rows. |
| `pebblestream:header-map("spot", "target", "code", "other")` | Renames “spot” to “target”, “code” to “other”. |

**Reach**, column `spot`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Sample")` | Takes every row of “Sample” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Lengths")` | Pairs every row with every row of “Lengths”. |

**Pairs**, column `q`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Reach")` | Takes every row of “Reach” as this worksheet's starting rows. |
| `pebblestream:join("Lookup")` | Pairs each row with every row of “Lookup” where every column the two worksheets share. Rows with no match are dropped. |

**Sample Check**, column `q`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Pairs")` | Takes every row of “Pairs” as this worksheet's starting rows. |
| `pebblestream:group("q")` | Collapses the rows into one row for each distinct “q”. |
| `pebblestream:sum("clash", "clashes")` | Adds up “clash” within each group into “clashes”. |

**Candidates**, column `q`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Lengths")` | Takes every row of “Lengths” as this worksheet's starting rows. |
| `pebblestream:outer-join("Sample Check")` | Pairs each row with every row of “Sample Check” where every column the two worksheets share. Rows with no match are kept too. |

**Shortlist**, column `q`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Candidates")` | Takes every row of “Candidates” as this worksheet's starting rows. |
| `pebblestream:filter("passes")` | Keeps only the rows where “passes” is TRUE. |

**Finalists**, column `q`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Shortlist")` | Takes every row of “Shortlist” as this worksheet's starting rows. |
| `pebblestream:filter("rank", "<21")` | Keeps only the rows where “rank” is less than 21. |

**Long Slots**, column `spot`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Known Colors")` | Takes every row of “Known Colors” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Finalists")` | Pairs every row with every row of “Finalists”. |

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

**Answer**, column `not found`

| Directive | What it does |
| --- | --- |
| `pebblestream:warn` | If this column is TRUE on any row, the run finishes but raises a warning. |

Learn more about PebbleScript at [docs.pebblestream.com](https://docs.pebblestream.com). Claude wrote these directives in PebbleScript JSON Notation (`source/pebblescript.json`), and `tools/build.clj` turned them into this text with the official converter in the [PSOSF libraries](https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf).
