# Jaro in Mojo

Jaro finds nearby matching letters and checks their order. A faster search has to preserve which letters match, even when a letter appears more than once.

![A swallow and a frog study a geometric construction. Jaro in Mojo ran 1.73 times as fast on 3,080 path pairs, from 93.58 to 54.21 ns per call.](cards/01-jaro.png)

![Four agents tried wider comparisons, counting by position, grouping rows and remembering misses. The first two showed no clear gain on paths. Fresh agents tested the rules on unseen cases.](cards/02-swarm.png)

**What does a failed search rule out?** Both edges of the search window move forward or stay still. For each letter, the next search can skip the part that already failed.

![In the cursor model, matching AAA to XBAXAX gives a hit at index 2, a miss at 3 and a hit at 4. The cursor moves from 0 to 3 to 4 to 5.](cards/03-cursor.png)

Cursors helped most on uneven lengths. For 3,018 of the 3,080 path pairs, Mojo used the [four-row rule](../../experiments/jaro/cursors/proof/Rolling.lean) to shift one mask through four rows and preserve every match.

![On the same Intel P-core, median Jaro times were 93.58 ns for original Mojo, 84.29 for RapidFuzz C++, 62.19 for the previous optimization and 54.21 for the new version. Jaro-Winkler took 92.93, 86.66, 60.72 and 51.79 ns.](cards/04-results.png)

One repeated-letter case took 54% longer than the previous optimization. [Read the study](../../experiments/jaro/cursors/README.md) or [check the measurements and commit IDs](../../experiments/jaro/cursors/samples/README.md).

## Share the images

The four PNGs are 1920 × 1080. Each works on its own. For one post, attach all four in numbered order.

> What does a failed search prove? We gave four agents a shot at speeding up Jaro. Two ideas showed no clear gain. Two stuck. On 3,080 path pairs, Mojo went from 93.58 to 54.21 ns per call. RapidFuzz C++ took 84.29 ns on the same core.

### Downloads and alt text

| Image | Alt text |
| --- | --- |
| [01-jaro.png](cards/01-jaro.png) | A swallow and a frog study the same diagram. Optimized Jaro ran 1.73 times as fast as original Mojo across 3,080 path pairs. |
| [02-swarm.png](cards/02-swarm.png) | Four approaches branch from one question. Wider comparisons and counting by position show no clear path gain. Four-row masks help short strings. Cursors help uneven lengths. |
| [03-cursor.png](cards/03-cursor.png) | Model of AAA against XBAXAX. The first A matches at position 2. A miss at 3 lets the last A start at 4, where it finds a match. |
| [04-results.png](cards/04-results.png) | Median Jaro times on the same P-core were 93.58 ns for original Mojo, 84.29 for RapidFuzz C++, 62.19 for previous Mojo and 54.21 for new Mojo. Jaro-Winkler took 92.93, 86.66, 60.72 and 51.79 ns. |
