# 2026 · Day 3: Foggy Forest

**[Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-03-foggy-forest/foggy-forest.xlsx)** · [PSOSF file](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-03-foggy-forest/foggy-forest.psosf) · [LinkedIn carousel](foggy-forest-carousel.pdf) · [LinkedIn post](linkedin-post.md) · [The puzzle](https://adventofcode.com/2026/day/3)

![How to install Zen and run this puzzle](how-to-install-zen.png)

A map of trees: count every square, of any size, whose four corners are all trees. Part 2: count the squares at any angle too. Part 1 takes two joins. Part 2 tries every pair of trees as a side, and two more joins find the corners.

Claude, Anthropic's AI, wrote this solution: the PebbleScript directives in JSON Notation (`source/pebblescript.json`), the worksheets (`source/model/`), and the tests. The spreadsheet holds made-up sample data, never a real puzzle input or answer.

## Run it

1. [Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-03-foggy-forest/foggy-forest.xlsx) and open it in Excel, desktop or web.
2. Add the free [Pebble Stream Zen add-in](https://appsource.microsoft.com/product/office/WA200006982) and sign up with your email.
3. Paste your own puzzle input into **Map**, replacing the sample data.
4. In Zen, click **Validate**, then **Execute**. The answers appear in **Answer**.

## How it works

| Worksheet | What it does |
| --- | --- |
| Map | Your puzzle input: one map row per worksheet row. Data only. |
| Map Width | How wide the map is. |
| Map Rows | Numbers each map row. |
| Columns | generate-rows: one row per map column. |
| Cells | cartesian-product: every position on the map. |
| Trees | filter: just the positions with a tree. |
| Right Trees | header-map: the same trees, renamed to pair with themselves. |
| Pairs | join and filter: every pair of trees in one row, the top of a possible square. |
| Pair Keys | header-map: each pair's key, renamed for lookup. |
| Squares | join: the pairs whose partner, a side's length further down, exists. |
| Corner Keys | header-map: every tree's position, renamed for lookup. |
| Turns | cartesian-product and filter: each pair of trees as a side, with its other two corners. |
| Third Corners | join: the sides whose third corner is a tree. |
| Rotated Squares | join: the sides whose fourth corner is a tree too. |
| Answer | Counts the squares for both parts. |

**Checks and tests**

- fail stops the run when map rows have different widths, or the map holds anything but # and .
- Part 2's rule counts each square once; it matches the puzzle's examples and a brute-force count on 300 random maps.
- Three tests travel inside the file: a 140-by-140 sample map with both answers, uneven rows, and a stray character.

**What the specs taught us:** A worksheet can only hold one join. Checking two corners takes two worksheets, one join each, and that is the shape the reference asks for.

- filter's column predicates (">"&"x", ">="&"y") keep each pair of trees once, with no formulas.
- Part 2's cartesian product is large: about 1.6 million pairs on a real map before the filter keeps about 400,000. A good test of Zen at scale.

## The directives

Each directive is written in the header comment of its column, exactly as below.

**Map**, column `row`

| Directive | What it does |
| --- | --- |
| `pebblestream:not-blank` | Every row must have a value here, or the run stops. |

**Map Rows**, column `row`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Map")` | Takes every row of “Map” as this worksheet's starting rows. |

**Map Rows**, column `uneven row`

| Directive | What it does |
| --- | --- |
| `pebblestream:fail` | If this column is TRUE on any row, the run stops with an error. |

**Columns**, column `x`

| Directive | What it does |
| --- | --- |
| `pebblestream:generate-rows("'Map Width'!$A$2")` | Makes one row per map column: as many rows as Map Width counts. |

**Cells**, column `row`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Map Rows")` | Takes every row of “Map Rows” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Columns")` | Pairs every row with every row of “Columns”. |

**Cells**, column `not a tree or ground`

| Directive | What it does |
| --- | --- |
| `pebblestream:fail` | If this column is TRUE on any row, the run stops with an error. |

**Trees**, column `y`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Cells")` | Takes every row of “Cells” as this worksheet's starting rows. |
| `pebblestream:filter("cell", "#")` | Keeps only the rows where “cell” is “#”. |

**Right Trees**, column `right y`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Trees")` | Takes every row of “Trees” as this worksheet's starting rows. |
| `pebblestream:header-map("y", "right y", "x", "right x")` | Renames “y” to “right y”, “x” to “right x”. |

**Pairs**, column `y`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Trees")` | Takes every row of “Trees” as this worksheet's starting rows. |
| `pebblestream:join("Right Trees", "y", "right y")` | Pairs each row with every row of “Right Trees” where “y” equals its “right y”. Rows with no match are dropped. |
| `pebblestream:filter("right x", ">"&"x")` | Keeps only the rows where “right x” is greater than “x”. |

**Pair Keys**, column `matched key`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Pairs")` | Takes every row of “Pairs” as this worksheet's starting rows. |
| `pebblestream:header-map("key", "matched key")` | Renames “key” to “matched key”. |

**Squares**, column `y`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Pairs")` | Takes every row of “Pairs” as this worksheet's starting rows. |
| `pebblestream:join("Pair Keys", "partner", "matched key")` | Pairs each row with every row of “Pair Keys” where “partner” equals its “matched key”. Rows with no match are dropped. |

**Corner Keys**, column `corner key`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Trees")` | Takes every row of “Trees” as this worksheet's starting rows. |
| `pebblestream:header-map("position", "corner key")` | Renames “position” to “corner key”. |

**Turns**, column `y`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Trees")` | Takes every row of “Trees” as this worksheet's starting rows. |
| `pebblestream:cartesian-product("Right Trees")` | Pairs every row with every row of “Right Trees”. |
| `pebblestream:filter("right x", ">"&"x", "right y", ">="&"y")` | Keeps only the rows where “right x” is greater than “x” and “right y” is at least “y”. |

**Third Corners**, column `d key`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Turns")` | Takes every row of “Turns” as this worksheet's starting rows. |
| `pebblestream:join("Corner Keys", "c key", "corner key")` | Pairs each row with every row of “Corner Keys” where “c key” equals its “corner key”. Rows with no match are dropped. |

**Rotated Squares**, column `d key`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Third Corners")` | Takes every row of “Third Corners” as this worksheet's starting rows. |
| `pebblestream:join("Corner Keys", "d key", "corner key")` | Pairs each row with every row of “Corner Keys” where “d key” equals its “corner key”. Rows with no match are dropped. |

Learn more about PebbleScript at [docs.pebblestream.com](https://docs.pebblestream.com). Claude wrote these directives in PebbleScript JSON Notation (`source/pebblescript.json`), and `tools/build.clj` turned them into this text with the official converter in the [PSOSF libraries](https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf).
