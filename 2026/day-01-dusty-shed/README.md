# 2026 · Day 1: Dusty Shed

**[Download the spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-01-dusty-shed/dusty-shed.xlsx)** · [PSOSF file](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-01-dusty-shed/dusty-shed.psosf) · [LinkedIn carousel](linkedin-carousel.pdf) · [LinkedIn post](linkedin-post.md) · [The puzzle](https://adventofcode.com/2026/day/1)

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

## The directives, in PebbleScript JSON Notation

**Container IDs**, column `container id`

```json
[
  {"directive": "not-blank"},
  {"directive": "allowed-values", "values": [">=0"]}
]
```
**Tallied IDs**, column `container id`

```json
[
  {"directive": "from", "sheets": ["Container IDs"]}
]
```
**ID Counts**, column `container id`

```json
[
  {"directive": "from", "sheets": ["Tallied IDs"]},
  {"directive": "group", "columns": ["container id"]},
  {"directive": "sum", "column": "sightings", "new-column": "count"}
]
```
**Most Common**, column `container id`

```json
[
  {"directive": "from", "sheets": ["ID Counts"]},
  {"directive": "sort", "columns": [{"column": "count", "order": "desc"}, {"column": "container id", "order": "desc"}]}
]
```
**Least Common**, column `container id`

```json
[
  {"directive": "from", "sheets": ["ID Counts"]},
  {"directive": "sort", "columns": [{"column": "count"}, {"column": "container id"}]}
]
```
**Answers**, column `too few distinct ids`

```json
[
  {"directive": "fail"}
]
```
**Answers**, column `part 1 tie at cutoff`

```json
[
  {"directive": "warn"}
]
```
**Answers**, column `part 2 tie at cutoff`

```json
[
  {"directive": "warn"}
]
```

Learn more about PebbleScript at [docs.pebblestream.com](https://docs.pebblestream.com). `tools/build.clj` turns these into the textual PebbleScript stored in the workbook, with the official converter in the [PSOSF libraries](https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf).
