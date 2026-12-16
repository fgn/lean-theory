# Longest common substring in Mojo

Which starts can still win, and what does a tie tell us? Answering those questions lets us skip candidate matches and remove two searches from each successful Ratcliff–Obershelp split.

![Choosing ab or ba changes the score from 0.75 to 0.50.](figures/01-tie.svg)

![A candidate must pass both endpoints. Even then a mismatch in the middle can rule it out.](figures/02-filter.svg)

![The first occurrences of the winner are already known.](figures/03-reuse.svg)

![Seven Lean theorems justify the filters, last block and split positions.](figures/04-theorems.svg)

[Read the Lean model](Substring.lean). The selection proof assumes a positive winner, a zero bound or a valid earlier run, and exact selection among surviving starts. It does not verify Mojo memory access or the small stack table for second inputs of at most 16 symbols.

![Path ranking is 4.33× faster for LCSStr and 3.72× faster for Ratcliff. All seven affected ASCII cases improved.](figures/05-speedups.svg)

[Raw path runs](paths.tsv) · [Timing ranges in nanoseconds](mojo.tsv)

The two Mojo builds returned identical results for 3,080 ordered path pairs and passed 13,540 independent cases. Each path sample averages 12 passes. Speedup divides unrounded medians. RapidFuzz's LCSseq allows gaps, so it cannot stand in for a contiguous substring search. For a direct comparison, see [Jaro](../jaro/cursors/README.md).
