A spreadsheet just repaired a pile of damaged barcodes. No VBA, no macros, no lookup formulas.

Day 4 of Advent of Code 2026, Perilous Pier: barcodes are strings of colors, some unreadable. A printer repeats a short pattern until the barcode is long enough, and every instruction costs money. What's the shortest pattern that reprints each barcode? Then part 2 reveals the list was never a list: it's one very long barcode.

The obvious approach is a loop: try length 1, then 2, then 3, until one fits. Claude tried every length at once instead. A cartesian product puts each readable color under every possible pattern length, and grouping finds any instruction that would have to print two colors. A filter drops those lengths, and the smallest survivor wins.

Part 2 reuses the idea with one trick: colors become numbers 1 to 6, so one group with min and max catches every clash. Slides 4 to 6 show how.

Twenty-one worksheets, each doing one thing, a fail check for anything that isn't a color, and a warn if the search limit is too low.

The twist: Claude writes every solution, as a public test of our PebbleScript and PSOSF specifications. Today's lesson was a real one: a filter value of "<>?" passed our checker but not Zen. Claude rewrote it, and the spec gets a fix.

Save this for the next time someone tells you Excel can't do real logic.

The spreadsheet, how to install Zen, and the earlier puzzles are in the first comment.

#Excel #FinancialModeling #AdventOfCode #PebbleStream #fun #programming
