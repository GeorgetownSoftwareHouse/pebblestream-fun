Advent of Code 2026, Day 2: Fulminating Farmland.

Today a robot rides along waypoints that repeat red, orange, yellow, green, blue, violet. Its program is a long string of colors, and each instruction sends it to the next waypoint of that color. How far does it travel?

Part 1: the whole program arrives as one string, and spreadsheets don't usually think in strings. Claude cracked it with a single PebbleScript directive. generate-rows reads the program's length and makes one row per instruction. Each row reads its own character with MID, one MOD formula works out the move, and a SUM finishes it.

Part 2 was my favorite. The Elves rearrange the program so every move goes as far as possible. That sounds like a search, but it's a sort: use up the color you're on, then step back one color at a time. One sort directive reorders the instructions, and a two-row template lets each row start from the row above. Claude checked the sort against the puzzle's own rule on 20,000 random programs before building it.

Five worksheets. No VBA, no lookup formulas, and a fail check that stops the run if the program holds anything that isn't a color.

Today's lesson for our specs: generate-rows takes its row count from a cell written in quotes. Our reference didn't show that, so we've proposed a fix.

Then I ran it in Zen on my own puzzle input. Both answers were right.

We're not racing anyone. Solutions go up after each puzzle unlocks, with made-up sample data, never puzzle inputs or answers.

Download the spreadsheet, add the free Zen add-in, paste your own program and run it:
https://github.com/GeorgetownSoftwareHouse/pebblestream-fun/tree/main/2026/day-02-fulminating-farmland

How to install Zen is in the first comment.

#AdventOfCode #Excel #AI #PebbleStream
