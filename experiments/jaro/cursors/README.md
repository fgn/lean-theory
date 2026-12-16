# How much of a Jaro search can we forget?

Jaro scores two strings by matching nearby equal letters, then comparing the matched letters in their original order. The [first study](../README.md) shortened the strings we had to search. This time we changed the search itself.

On **3,080 pairs of repository paths**, Jaro went from **93.58 to 54.21 ns** per call. The previous optimization took **62.19 ns**. Most paths fit in a single mask. Longer strings need a different idea.

![Four native builds on the same core, including RapidFuzz C++ at 84.29 ns for Jaro. On 64 by 2048 bytes the new search took 335.85 ns versus 2228.77 ns previously.](../figures/deep-04-results.svg)

[Inspect all measurements and revisions](samples/README.md) · [Download the interactive cost map](cost-map.html)

## Why the first match matters

Take `ab` and `baba`. Both choices for the second letter give two matches. Only the earlier choice leaves the matched letters in the right order for Jaro. Choosing the other one changes the score.

![Picking the first b gives streams ab and ba, one transposition and score 2/3. Picking the last gives ab and ab and the wrong score 5/6.](../figures/deep-01-order.svg)

**What can we forget without changing the next choice?** Keep one position for each byte value. Each search starts at the later of that position and the left edge of the current window.

- After a hit at position **j**, continue at **j + 1** next time.
- After a miss, continue at the exclusive end of the window. A vector load may see a match beyond that end. Leave it available for the next row.

![A small model trace for aaa and xbaxax. The cursor for a moves from 0 to 3 to 4 to 5.](../figures/deep-02-cursor.svg)

Both edges of a Jaro window move forward or stay still. If the right edge could retreat, a miss could reset the cursor and let us reuse a match. [Lean checks this counterexample](proof/Cursor.lean) with one occurrence at position 9 and three windows `[0,10)`, `[0,1)`, `[0,10)`.

## How the proof changes the code

| Lean result | What Mojo can do |
| --- | --- |
| [reference_exact_cursor](proof/Cursor.lean) and [raw_greedy_eq_cursors](proof/Interleaving.lean) | Search the original bytes with a cursor per value. Other letters can interleave without changing a choice. |
| [decisions and counts_exact](proof/Raw.lean) | Preserve the exact hits and misses. Save matched A bytes in order, mark selected B positions, then compare in B order and halve the mismatch count with integer division. |
| [symbol_load_bound and alphabet_load_bound](proof/ProbeCost.lean) | Charge each continuing 32-byte probe to positions the same byte value can skip forever. |
| [four_rows](proof/Rolling.lean) | Advance one window mask through four rows. Update availability after each choice and pack the four hit flags together. |

The raw-string theorem takes any fixed radius and a first string no longer than the second. It derives the window conditions from the inputs. The proof covers the matching model. Tests cover the Mojo vector loads, storage bounds and floating-point scores.

![Probe bound of m plus d times floor of n over 32. A failed 100-byte window needs four probes and repeating it needs none.](../figures/deep-03-cost.svg)

The bound depends on **how many different bytes occur**, as well as both lengths. Repeated misses for the same byte share work. A new byte starts with no search history. Even a small probe count can leave substantial work to record and compare the matches.

## Why the paths got faster

After trimming and clipping, **3,018 of 3,080 pairs** used the rolling mask routine. Only 56 used cursors. Six fit the tiny matcher. The mask for the next row is the current one shifted one place, with position zero inserted while the row index is below the radius.

![Four successive windows for abab and baba. The match positions are 1, 0, 3 and 2.](../figures/deep-06-rolling.svg)

## Where it loses

![Of 100 Jaro length pairs, 67 had faster times, 10 had slower times and 23 had overlapping sample ranges compared with the previous version.](../figures/deep-05-geometry.svg)

The 100-cell Jaro grid gives a **1.54× geometric mean** over the previous version. The narrower queue-boundary sweep gives **0.99×**. In the repeated-run stress test at 64 × 191 bytes, time rose from **380 to 586 ns**. The first byte misses and the other 63 all match the same value. The cursor still has to process every hit.

[Run the independent model](model.py) · [Replay the Lean checks](check.sh) · [See the search decisions and full results](samples/README.md)
