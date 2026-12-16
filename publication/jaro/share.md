# Jaro in Mojo

The four PNGs in `publication/jaro/cards` are 1920 × 1080. Each works on its own. For one post, attach all four in numbered order.

## Suggested post

> What does a failed search prove? We gave four agents a shot at speeding up Jaro. Two ideas showed no clear gain. Two stuck. On 3,080 path pairs, Mojo went from 93.58 to 54.21 ns per call. RapidFuzz C++ took 84.29 ns on the same core.

## Image descriptions

| Image | Alt text |
| --- | --- |
| [01-jaro.png](cards/01-jaro.png) | A swallow and a frog study the same diagram. Optimized Jaro ran 1.73 times as fast as original Mojo across 3,080 path pairs. |
| [02-swarm.png](cards/02-swarm.png) | Four approaches branch from one question. Wider comparisons and counting by position show no clear path gain. Four-row masks help short strings. Cursors help uneven lengths. |
| [03-cursor.png](cards/03-cursor.png) | Model of AAA against XBAXAX. The first A matches at position 2. A miss at 3 lets the last A start at 4, where it finds a match. |
| [04-results.png](cards/04-results.png) | Median Jaro times on the same P-core were 93.58 ns for original Mojo, 84.29 for RapidFuzz C++, 62.19 for previous Mojo and 54.21 for new Mojo. Jaro-Winkler took 92.93, 86.66, 60.72 and 51.79 ns. |

The comparison covers native calls on prepared inputs. Results depend on the input. [The full study](../../experiments/jaro/cursors/README.md) includes the slower cases, [commit IDs and samples](../../experiments/jaro/cursors/samples/README.md).
