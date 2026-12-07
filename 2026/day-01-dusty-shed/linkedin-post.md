Advent of Code 2026, Day 1: Dusty Shed, solved in a spreadsheet. The twist: Claude, Anthropic's AI, wrote the solution.

The puzzle: Count how often each container ID appears, then multiply the three most common IDs. Part 2 multiplies the three least common.

No VBA. No lookup formulas. Not one COUNTIF. Claude wrote the logic as PebbleScript directives in JSON Notation, built the workbook as a PSOSF file, and checked it with our open-source PSOSF libraries. It takes 6 worksheets, each doing one thing.

What the specs taught us today: PebbleScript is declarative: on any one worksheet, sort always runs before group. So ranking the counts takes its own worksheet.

We're not racing anyone. Solutions go up a day late, with made-up sample data, never puzzle inputs or answers.

Download the spreadsheet, add the free Zen add-in, paste your own input and run it: https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/tree/main/2026/day-01-dusty-shed

How to install Zen is in the first comment.

#AdventOfCode #Excel #AI #PebbleStream
