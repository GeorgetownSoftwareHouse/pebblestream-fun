A spreadsheet just repaired a pile of damaged barcodes. No VBA, no macros, no lookup formulas.

Day 4 of Advent of Code 2026, Perilous Pier: barcodes are strings of colors, some unreadable. A printer repeats a short pattern, and every instruction costs money. What's the shortest pattern that reprints each barcode? Then part 2 reveals the list was one very long barcode all along.

Claude skipped the obvious loop and tried every length at once: a cartesian product puts each readable color under every pattern length, grouping finds instructions asked to print two colors, and the smallest clean length wins.

Part 2 got interesting. Claude's first draft needed 13.2 million rows. Flow handles that without blinking, because it isn't bound by Excel's grid, a big part of why Pebble Stream exists. But Zen is where you build and test models inside Excel, with Excel's million-row ceiling, and nobody should be crunching 13 million rows there anyway.

So Claude got smarter. A quick screen of 30 sample colors rules out almost every length in 600,000 rows, and only the 20 smallest survivors get the full check. The answer stays exact. I'd want that design even without the ceiling: fewer cells means faster execution, wherever the model runs. Slides 6 and 7 show how.

I ran it in Zen on my own input, and both answers were right.

The twist: Claude writes every solution, as a public test of our PebbleScript and PSOSF specifications. Today's lessons: a filter value of "<>?" passed our checker but not Zen, and the checker should warn before a model outgrows Excel.

Save this for the next time someone tells you Excel can't do real logic.

The spreadsheet, how to install Zen, and the earlier puzzles are in the first comment.

#Excel #FinancialModeling #AdventOfCode #PebbleStream #fun #programming
