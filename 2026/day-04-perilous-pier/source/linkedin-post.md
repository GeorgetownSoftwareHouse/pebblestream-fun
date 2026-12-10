A spreadsheet just repaired a pile of damaged barcodes. No VBA, no macros, no lookup formulas.

Day 4 of Advent of Code 2026, Perilous Pier: barcodes are strings of colors, some unreadable. A printer repeats a short pattern until the barcode is long enough, and every instruction costs money. What's the shortest pattern that reprints each barcode?

The obvious approach is a loop: try length 1, then 2, then 3, until one fits. Claude tried every length at once instead. A cartesian product puts each readable color under every possible pattern length. Two groups count the different colors each instruction would have to print, and any instruction asked for two colors rules its length out. One more worksheet filters out those lengths and takes the minimum, and an outer-join makes sure a fully unreadable barcode still costs one instruction. Slides 4 and 5 show how.

Fourteen worksheets, each doing one thing, and a fail check for anything that isn't a color.

The twist: Claude writes every solution, as a public test of our PebbleScript and PSOSF specifications. Today's lesson: on one worksheet, filter runs before group, so throwing out the bad lengths and picking the smallest one is a single step.

Save this for the next time someone tells you Excel can't do real logic.

The spreadsheet, how to install Zen, and the earlier puzzles are in the first comment.

#Excel #FinancialModeling #AdventOfCode #PebbleStream #fun #programming
