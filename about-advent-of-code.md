# Advent of Code, Solved in a Spreadsheet

By Bediako George, Georgetown Software House · December 2026

This December, Pebble Stream is solving the Advent of Code puzzles in spreadsheets, with PebbleScript doing the work that people usually write programs for. The twist: Claude, Anthropic's AI, writes every solution, as a public test of PebbleScript JSON Notation and the PSOSF file format.

## What Advent of Code is

[Advent of Code](https://adventofcode.com/about) is an Advent calendar of small programming puzzles, made by Eric Wastl. A new puzzle unlocks each day from December 1. Anyone can take part, in any language, at any skill level.

Each puzzle has two parts, wrapped in a light holiday story. Solve part one and you earn a star and unlock part two, which usually twists the problem. Every participant gets their own puzzle input, so answers differ from person to person and can't be copied.

The puzzles lean on a handful of classic skills: parsing text, counting and grouping, walking grids, and repeating a step until something settles. Those are exactly the skills analysts use every day in spreadsheets.

## A short history

Advent of Code grew from a side project expecting about 70 players into a holiday tradition with over a million registered users. Wastl still writes, tests and runs it himself, with a small team of beta testers and community managers.

| When | What happened |
| --- | --- |
| December 2026 | The twelfth event is under way; Day 1 is about a dusty shed and an old Christmas train. |
| December 2025 | The tenth anniversary event ran 12 puzzles, December 1–12, with private leaderboards only. |
| October 22, 2025 | Wastl announced 12 puzzles instead of 25 and the end of the global leaderboard. Building puzzles took most of his free time, and the leaderboard had become, in his words, "an ever-growing problem." |
| 2023–2024 | AI-generated solutions began topping the global leaderboard, and Wastl asked people not to use AI to compete for it. |
| December 4, 2022 | Registered users passed 1,000,000. |
| December 1, 2015 | The first event launched with 25 puzzles; 81 people signed up by midnight, against capacity planned for 70. |

The event now runs 12 days instead of 25, with no global race to be first. That shift suits what we are doing: the point is solving the puzzles well, not fast.

## Why we're solving it with Pebble Stream

Mostly because it's fun. But each puzzle is also a small public test of a claim we make every day: a spreadsheet, written with PebbleScript, is a real programming language that can be compiled, tested and run as an API.

- **Spreadsheets are already the world's most common programming tool.** Millions of analysts, accountants and actuaries write logic in Excel every day without calling it code. Advent of Code shows what that logic can do when it is given proper structure.
- **The puzzles match the work.** Counting, grouping, sorting, joining and iterating are what PebbleScript directives do. Day 1 needed no lookup formulas at all: `group` and `sum` counted every container ID, `sort` ranked them, and one formula multiplied the top three.
- **The result is more than an answer.** Each solution is a workbook with its inputs separated from its logic, `fail` and `warn` checks that catch bad data, and tests that travel with the model in the PSOSF file. The same workbook runs in Zen in the browser or compiles into an API on Flow.
- **It's readable.** Anyone who opens the workbook can follow the logic sheet by sheet, and Zen draws the dependency map. That is the point of Pebble Stream in finance, where auditors and reviewers need to see how a number was made.
- **Agents can join in too.** Claude writes every directive in PebbleScript JSON Notation, the structured form AI agents read and write, and builds the PSOSF file with our open-source libraries. Each puzzle's folder publishes the directives in both forms. Where a specification falls short, we say so and fix it.

We expect some puzzles to fight back. Where PebbleScript needs a workaround, we'll say so; those are the lessons that make the product better.

## How to join in

1. Sign up at [adventofcode.com](https://adventofcode.com) and solve the puzzle your own way first, if you like.
2. The day after each puzzle unlocks, its folder appears in this repository, named for the puzzle, with the solution spreadsheet and made-up sample data. The [README](README.md) lists every puzzle.
3. Open the spreadsheet in Excel, add the free [Pebble Stream Zen add-in](https://appsource.microsoft.com/product/office/WA200006982), paste your own puzzle input into the input worksheet, then click Validate and Execute. Each folder's `how-to-install-zen.png` walks through it, and [docs.pebblestream.com](https://docs.pebblestream.com) explains PebbleScript.
4. Share your own approach. Different directives, fewer worksheets and clever checks are all welcome.

Two house rules, out of respect for the event. Advent of Code is free to use but not free to copy, so never post puzzle text, your input or your answer; link to the puzzle instead. And this is Advent of Code's event, not ours: we're fans taking part, with no affiliation.

## Sources

- [Advent of Code — About](https://adventofcode.com/about)
- [Advent of Code — Wikipedia](https://en.wikipedia.org/wiki/Advent_of_Code)
- [MIT Technology Review, December 2021](https://www.technologyreview.com/2021/12/17/1042483/puzzle-challenge-coding-christmas/amp/)
- [The New Stack: 2025's Advent of Code event chooses tradition over AI](https://thenewstack.io/2025s-advent-of-code-event-chooses-tradition-over-ai/)
