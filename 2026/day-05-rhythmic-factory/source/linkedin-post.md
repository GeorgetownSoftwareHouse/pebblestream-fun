Ever tried to model every possible outcome of a few decisions in Excel? Today's puzzle is exactly that, with a microwave.

Day 5 of Advent of Code 2026, Rhythmic Factory: a fancy microwave has strange buttons. Some type digits, others multiply, divide, swap one digit for another, convert to octal or backspace. Which numbers can the screen show after at most three presses?

That's a decision tree, the same shape as scenario analysis: three rounds of choices, and every path counts. Claude built it with no loops and no lookups. Each press is a cartesian product, every value reached so far under every button, and one formula works out what the screen shows next. A group after each press keeps every value once, so the tree never blows up. Slides 4 and 5 show how.

The input is a single line of buttons. One worksheet splits it into rows with generate-rows and a few text formulas, and a fail check stops the run if a button can't be read.

The twist: Claude writes every solution, as a public test of our PebbleScript and PSOSF specifications. Today's lesson: one from directive can stack four worksheets, which made collecting every press's results a single line. The checker also caught Claude using VALUE, which Pebble Stream doesn't support. NUMBERVALUE did the job.

Save this for the next time you need every outcome of a few choices, not just one.

The spreadsheet, how to install Zen, and the earlier puzzles are in the first comment.

#Excel #FinancialModeling #AdventOfCode #PebbleStream #fun #programming
