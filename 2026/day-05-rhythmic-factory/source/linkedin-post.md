Ever tried to model every possible outcome of a few decisions in Excel? Today's puzzle is exactly that, with a microwave.

Day 5 of Advent of Code 2026, Rhythmic Factory: a fancy microwave has strange buttons. Some type digits, others multiply, divide, swap one digit for another, convert to octal or backspace. Which numbers can the screen show after at most three presses? Then part 2: any number of presses, on a four-digit screen.

That's a decision tree, the same shape as scenario analysis. Claude built it with no loops and no lookups. Each press is a cartesian product, every value reached so far under every button, and one formula works out what the screen shows next. A group after each press keeps every value once, and a stay button that does nothing lets three presses cover one and two as well. Slides 4 and 5 show how.

Part 2 is a loop until nothing new appears, and a spreadsheet can't loop. So Claude unrolled it: 20 rounds of press and group, never more than 90,000 rows a round, and a warn if round 20 still finds something new. In Flow, an iterative workflow would run one round per pass and stop on its own.

The twist: Claude writes every solution, as a public test of our PebbleScript and PSOSF specifications. Today's lesson came from Zen: renaming a grouped column back to an existing name is ambiguous, and our checker didn't catch it.

I ran both parts in Zen on my own input, and both answers were right.

Save this for the next time you need every outcome of a few choices, not just one.

The spreadsheet, how to install Zen, and the earlier puzzles are in the first comment.

#Excel #FinancialModeling #AdventOfCode #PebbleStream #fun #programming
