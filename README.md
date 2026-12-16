# Theory Builder

Find structure in slow code and prove what work you can skip. Inspired by Freeman Dyson’s [*Birds and Frogs*](https://pdodds.w3.uvm.edu/files/papers/others/2009/dyson2009a.pdf), **birds** build theories and **frogs** solve problems that test them. Lean checks the proof. Only the shortcut runs in your program.

Give your coding agent this prompt. Replace **X** with the code you want to speed up.

```text
Clone https://github.com/fgn/lean-theory and read skills/theory-builder/SKILL.md.
Use Theory Builder and its companion skills to build a theory of X in my project.
Prove in Lean when we can skip work. Apply the shortcut, check the results
against the original, and benchmark both versions.
```

![A swallow and a frog study a geometric construction. Jaro in Mojo ran 1.73 times as fast on 3,080 path pairs, from 93.58 to 54.21 ns per call.](publication/jaro/cards/01-jaro.png)

## How the agents found the shortcut

Jaro scores how similar two strings are by matching nearby letters and checking their order. Draw the allowed comparisons as a [diagonal band](experiments/jaro/README.md). Whole columns fall outside it. Mojo can skip them if it keeps the original search radius.

![Four agents tried wider comparisons, counting by position, grouping rows and remembering misses. The first two showed no clear gain on paths. Fresh agents tested the rules on unseen cases.](publication/jaro/cards/02-swarm.png)

**What does a failed search rule out?** Both edges of the band move forward or stay still. The next search for that letter can skip everything the previous search ruled out.

![In the cursor model, matching AAA to XBAXAX gives a hit at index 2, a miss at 3 and a hit at 4. The cursor moves from 0 to 3 to 4 to 5.](publication/jaro/cards/03-cursor.png)

Cursors helped most on uneven lengths. For **3,018 of 3,080 path pairs**, Mojo used the [four-row rule](experiments/jaro/cursors/proof/Rolling.lean) to shift one mask through four rows and preserve every match.

![On the same Intel P-core, median Jaro times were 93.58 ns for original Mojo, 84.29 for RapidFuzz C++, 62.19 for the previous optimization and 54.21 for the new version. Jaro-Winkler took 92.93, 86.66, 60.72 and 51.79 ns.](publication/jaro/cards/04-results.png)

One repeated-letter case got **54% slower** than the previous optimization. [Read the proofs and tradeoffs](experiments/jaro/cursors/README.md) or [check the raw measurements](experiments/jaro/cursors/samples/README.md).

[Share the four images](publication/jaro/share.md) · [Substring study](experiments/substring/README.md) · [Skills](skills/README.md) · [Research](REPORT.md) · [MIT license](LICENSE)

The [bird and frog](publication/site/assets/bird-and-frog.png) are fictional characters. The prompts do not impersonate real people. References imply no affiliation or endorsement.
