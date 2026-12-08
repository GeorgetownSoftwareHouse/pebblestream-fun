Every year, on December 1st the Advent of Code kicks off.

Since 2015, Eric Wastl has written and run every one of its puzzles. What began as a side project with 81 sign-ups on the first night has grown to more than a million registered players. Thank you, Eric. For a lot of us, December isn't December without it.

This year we're having a bit of fun with it. We're solving the puzzles in spreadsheets with Pebble Stream, and the twist is that Claude, Anthropic's AI, writes every solution. It's a real test of our PSOSF architecture: Claude writes the PebbleScript directives in JSON Notation, builds the workbook as a PSOSF file, and checks it with our open-source PSOSF libraries. If one of our specs is unclear, the solutions will show it.

Day 1, Dusty Shed: count how often each container ID appears and multiply the three most common. Part 2 multiplies the three least common.

No VBA. No lookup formulas. Not one COUNTIF. Six worksheets, each doing one thing. The lesson from day one: PebbleScript is declarative, so on any one worksheet sort always runs before group. Ranking the counts needed its own worksheet.

Then I ran the spreadsheet in Zen on my own puzzle input. Both answers were right.

We're not racing anyone. Solutions go up after each puzzle unlocks, with made-up sample data, never puzzle inputs or answers.

Download the spreadsheet, add the free Zen add-in, paste your own input and run it:
https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/tree/main/2026/day-01-dusty-shed

How to install Zen is in the first comment.

#AdventOfCode #Excel #AI #PebbleStream
