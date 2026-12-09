A spreadsheet just counted every square hidden in a forest, including the tilted ones. No VBA, no macros, no lookup formulas.

Day 3 of Advent of Code 2026, Foggy Forest: the Elves hand you a map of trees and ask how many squares, of any size, have a tree at all four corners. Then part 2 says the squares can be rotated.

The obvious approach is nested loops. Claude reached for joins instead. Part 1 pairs every two trees in a row, the top of a possible square, and keeps the pairs whose partner sits exactly one side's length further down.

Part 2 is the fun one. Every pair of trees is a possible side, so a cartesian product lines them all up, and a filter keeps each side once. A quarter-turn of that side gives the other two corners, and two joins check that trees stand there. Every row that survives is a square, at any angle. Slides 5 and 6 show the trick.

Fifteen worksheets, each doing one thing, and fail checks for uneven rows or stray characters.

The twist: Claude writes every solution, as a public test of our PebbleScript and PSOSF specifications. Today's lesson: a worksheet holds only one join, so checking two corners takes two worksheets, and that keeps each step readable.

Then I ran it in Zen on my own map: about 1.6 million pairs of trees, and both answers were right.

Save this for the next time someone tells you Excel can't do real logic.

The spreadsheet, how to install Zen, and the earlier puzzles are in the first comment.

#Excel #FinancialModeling #AdventOfCode #PebbleStream #fun #programming
