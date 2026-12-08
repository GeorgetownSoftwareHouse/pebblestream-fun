# 2026 · Day 1: Dusty Shed

**[Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-01-dusty-shed/dusty-shed.xlsx)** · [PSOSF file](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-01-dusty-shed/dusty-shed.psosf) · [LinkedIn carousel](dusty-shed-carousel.pdf) · [LinkedIn post](linkedin-post.md) · [The puzzle](https://adventofcode.com/2026/day/1)

![How to install Zen and run this puzzle](how-to-install-zen.png)

Count how often each container ID appears, then multiply the three most common IDs. Part 2 multiplies the three least common. No VBA. No lookup formulas. Not one COUNTIF.

Claude, Anthropic's AI, wrote this solution: the PebbleScript directives in JSON Notation (`source/pebblescript.json`), the worksheets (`source/model/`), and the tests. The spreadsheet holds made-up sample data, never a real puzzle input or answer.

## Run it

1. [Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-01-dusty-shed/dusty-shed.xlsx) and open it in Excel, desktop or web.
2. Add the free [Pebble Stream Zen add-in](https://appsource.microsoft.com/product/office/WA200006982) and sign up with your email.
3. Paste your own puzzle input into **Container IDs**, replacing the sample data.
4. In Zen, click **Validate**, then **Execute**. The answers appear in **Answers**.

## How it works

| Worksheet | What it does |
| --- | --- |
| Container IDs | Your puzzle input, one ID per row. Data only. |
| Tallied IDs | One row per container, each counted once. |
| ID Counts | group and sum: one row per ID with its count. |
| Most Common | sort: largest count first, ties to the larger ID. |
| Least Common | sort: smallest count first, ties to the smaller ID. |
| Answers | Multiplies the top three, with fail and warn checks. |

**Checks and tests**

- fail stops the run when there are fewer than three distinct IDs.
- warn flags a tie at the top-three cutoff that decided an answer.
- Three tests travel inside the file: sample answers, a tie, too few IDs.

**What the specs taught us:** PebbleScript is declarative: on any one worksheet, sort always runs before group. So ranking the counts takes its own worksheet.

- One-column worksheets need an empty formatting line, not a comma.
- manifest.json must be in canonical JSON form.
- JSON Notation needed a text converter; the PSOSF library now has one.

## The directives

Each directive is written in the header comment of its column, exactly as below.

**Container IDs**, column `container id`

| Directive | What it does |
| --- | --- |
| `pebblestream:not-blank` | Every row must have a value here, or the run stops. |
| `pebblestream:allowed-values(">=0")` | Every value must be at least 0, or the run stops. |

**Tallied IDs**, column `container id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Container IDs")` | Takes every row of “Container IDs” as this worksheet's starting rows. |

**ID Counts**, column `container id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("Tallied IDs")` | Takes every row of “Tallied IDs” as this worksheet's starting rows. |
| `pebblestream:group("container id")` | Collapses the rows into one row for each distinct “container id”. |
| `pebblestream:sum("sightings", "count")` | Adds up “sightings” within each group into “count”. |

**Most Common**, column `container id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("ID Counts")` | Takes every row of “ID Counts” as this worksheet's starting rows. |
| `pebblestream:sort("count":desc, "container id":desc)` | Orders the rows by “count”, largest first, then by “container id”, largest first. |

**Least Common**, column `container id`

| Directive | What it does |
| --- | --- |
| `pebblestream:from("ID Counts")` | Takes every row of “ID Counts” as this worksheet's starting rows. |
| `pebblestream:sort("count", "container id")` | Orders the rows by “count”, smallest first, then by “container id”, smallest first. |

**Answers**, column `too few distinct ids`

| Directive | What it does |
| --- | --- |
| `pebblestream:fail` | If this column is TRUE on any row, the run stops with an error. |

**Answers**, column `part 1 tie at cutoff`

| Directive | What it does |
| --- | --- |
| `pebblestream:warn` | If this column is TRUE on any row, the run finishes but raises a warning. |

**Answers**, column `part 2 tie at cutoff`

| Directive | What it does |
| --- | --- |
| `pebblestream:warn` | If this column is TRUE on any row, the run finishes but raises a warning. |

Learn more about PebbleScript at [docs.pebblestream.com](https://docs.pebblestream.com). Claude wrote these directives in PebbleScript JSON Notation (`source/pebblescript.json`), and `tools/build.clj` turned them into this text with the official converter in the [PSOSF libraries](https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf).
