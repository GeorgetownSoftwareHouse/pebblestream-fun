A spreadsheet just counted every square hidden in a forest. No VBA, no macros, no lookup formulas.

Day 3 of Advent of Code 2026, Foggy Forest: the Elves hand you a map of trees and ask how many squares, of any size, have a tree at all four corners.

The obvious approach is nested loops. Claude reached for two joins instead. The first pairs every two trees that share a row: the top corners of a possible square. The second keeps only the pairs whose partner exists, the same two columns exactly one side's length further down. Every row that survives is a square. Slide 4 shows the trick.

Eleven worksheets, each doing one thing, and a fail check that stops the run if the map has uneven rows or a stray character.

The twist: Claude writes every solution, as a public test of our PebbleScript and PSOSF specifications. Today's lesson: a worksheet that joins with itself needs two names for the same columns, and header-map gives it a renamed copy.

Then I ran it in Zen on my own map. The answer was right.

Save this for the next time someone tells you Excel can't do real logic.

The spreadsheet, how to install Zen, and the earlier puzzles are in the first comment.

#Excel #FinancialModeling #AdventOfCode #PebbleStream #fun #programming
