A spreadsheet just repaired a pile of damaged barcodes. No VBA, no macros, no lookup formulas.

Day 4 of Advent of Code 2026, Perilous Pier: barcodes are strings of colors, some unreadable. A printer repeats a short pattern until the barcode is long enough, and every instruction costs money. What's the shortest pattern that reprints each barcode? Then part 2 reveals the list was never a list: it's one very long barcode.

The obvious approach is a loop. Claude tried every length at once instead: a cartesian product puts each readable color under every pattern length, grouping finds instructions asked to print two colors, and the smallest clean length wins.

Part 2 is where Excel pushed back. Trying every length against every color of the long barcode needs 13.2 million rows, and Excel stops at about one million. So Claude screens first: 30 sample colors, each compared with the color exactly that many places along, rule out almost every length in 600,000 rows. The 20 smallest survivors then get a full check against every color. The screen can't drop a length that works, so the answer stays exact. Slides 6 and 7 show how.

Twenty-eight worksheets, each doing one thing, with fail and warn checks.

The twist: Claude writes every solution, as a public test of our PebbleScript and PSOSF specifications. Two lessons today: a filter value of "<>?" passed our checker but not Zen, and the checker should warn before a model outgrows Excel's rows.

Then I ran it in Zen on my own input: both answers right, well within Excel's rows.

Save this for the next time someone tells you Excel can't do real logic.

The spreadsheet, how to install Zen, and the earlier puzzles are in the first comment.

#Excel #FinancialModeling #AdventOfCode #PebbleStream #fun #programming
