# Pebble Stream Puzzles

Puzzles solved in Excel spreadsheets with [Pebble Stream](https://www.pebblestream.com): no VBA, no lookup formulas, just worksheets and PebbleScript directives. Download any solution and run it in Excel with the free Zen add-in.

**The twist:** Claude, Anthropic's AI, writes every solution. Each one is a public test of two open specifications: PebbleScript JSON Notation, the structured form of our directives that AI agents read and write, and PSOSF, the Pebble Stream Open Spreadsheet Format.

New to Advent of Code, or wondering why we're doing this? Read [Advent of Code, Solved in a Spreadsheet](about-advent-of-code.md).

| Puzzle | Title | Download | LinkedIn | Original |
| --- | --- | --- | --- | --- |
| 2026 · Day 5 | [Rhythmic Factory](2026/day-05-rhythmic-factory) | [Spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-05-rhythmic-factory/rhythmic-factory.xlsx) | [Carousel](2026/day-05-rhythmic-factory/rhythmic-factory-carousel.pdf) | [Puzzle](https://adventofcode.com/2026/day/5) |
| 2026 · Day 4 | [Perilous Pier](2026/day-04-perilous-pier) | [Spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-04-perilous-pier/perilous-pier.xlsx) | [Carousel](2026/day-04-perilous-pier/perilous-pier-carousel.pdf) | [Puzzle](https://adventofcode.com/2026/day/4) |
| 2026 · Day 3 | [Foggy Forest](2026/day-03-foggy-forest) | [Spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-03-foggy-forest/foggy-forest.xlsx) | [Carousel](2026/day-03-foggy-forest/foggy-forest-carousel.pdf) | [Puzzle](https://adventofcode.com/2026/day/3) |
| 2026 · Day 2 | [Fulminating Farmland](2026/day-02-fulminating-farmland) | [Spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-02-fulminating-farmland/fulminating-farmland.xlsx) | [Carousel](2026/day-02-fulminating-farmland/fulminating-farmland-carousel.pdf) | [Puzzle](https://adventofcode.com/2026/day/2) |
| 2026 · Day 1 | [Dusty Shed](2026/day-01-dusty-shed) | [Spreadsheet](https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/raw/main/2026/day-01-dusty-shed/dusty-shed.xlsx) | [Carousel](2026/day-01-dusty-shed/dusty-shed-carousel.pdf) | [Puzzle](https://adventofcode.com/2026/day/1) |

## Run a solution in four steps

Each puzzle folder has its own how-to image, with these steps.

1. Download a puzzle's spreadsheet from the table above and open it in Excel, desktop or web.
2. Add the free [Pebble Stream Zen add-in](https://appsource.microsoft.com/product/office/WA200006982): **Home → Add-ins**, search for "Pebble Stream Zen", then **Add**.
3. Sign up in Zen with your email.
4. Paste your own puzzle input into the spreadsheet's first worksheet, then click **Validate** and **Execute** in Zen.

## What's in each puzzle folder

Every puzzle has its own folder, named for the puzzle: `YEAR/day-NN-puzzle-name/`.

- `puzzle-name.xlsx`: the solution spreadsheet to open in Excel.
- `puzzle-name.psosf`: the same spreadsheet as a PSOSF archive, plain text in a ZIP.
- `puzzle-name-carousel.pdf`, `linkedin-post.md` and `linkedin-comment.md`: the puzzle's LinkedIn carousel, post and first comment.
- `how-to-install-zen.png`: how to install Zen and run this puzzle.
- `source/`: how it was made. `model/` is the archive unpacked, readable on GitHub; `pebblescript.json` holds the directives in PebbleScript JSON Notation, as Claude wrote them; `story.json` feeds the carousel and post.

New to PebbleScript? Start at [docs.pebblestream.com](https://docs.pebblestream.com).

Every model is checked with the official PSOSF libraries on each push.

## House rules

Puzzle text and puzzle inputs belong to their authors, so this repository never contains them, and never contains anyone's answers. Each spreadsheet holds made-up sample data: bring your own input. Solutions are posted a day after each puzzle unlocks. [Advent of Code](https://adventofcode.com) is a registered trademark of its creator, Eric Wastl; this project is not affiliated with it.

Licensed under the [MIT License](LICENSE).
