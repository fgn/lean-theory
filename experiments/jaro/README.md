# The geometry of Jaro matching

This first study covers swapping and clipping. The [second study](cursors/README.md) changes the matching algorithm and benchmarks both versions together.

Theory Builder found two ways to compute the same Jaro score. The cheaper choice depends on the lengths of both strings and the space available for the search.

![Jaro took 59.20 ns per call, down from 91.84 ns. RapidFuzz took 84.13 ns. Jaro–Winkler took 60.61 ns, down from 92.49 ns. RapidFuzz took 86.81 ns.](figures/jaro-03-results.svg)

These are native calls on prepared inputs. [Inspect the samples and revisions](samples/README.md).

## Start with the pairs

For each letter, list its positions in both strings. Compare the first two positions. If they fit the window, pair them. Otherwise discard the earlier one. It can never reach a later partner.

![The three letters in bar match positions 2, 1 and 3 of cabrxxar.](figures/jaro-01-pairs.svg)

[Lean's swap theorem](Jaro.lean) proves that exchanging the lists reverses each pair. The two matched streams exchange places, so comparing them in order gives the same mismatch count. Jaro–Winkler uses the same matches and the same common prefix.

![The original radius preserves a second match after the shared a in aa and abaa.](figures/jaro-02-radius.svg)

## Turn the window into a cost model

After removing the common prefix, call the longer remaining length **L** and the shorter **S**. Keep the original radius **w**. For nonempty inputs the reachable length is exactly **min(L, S + w)**.

![A diagonal band of legal positions reaches only six of eight columns.](figures/jaro-06-band.svg)

**When does swapping pay?** Compare the work saved by a shorter scan with the extra cost of building the longer index. The index cost can jump when its representation changes.

- With 8 bytes on the short side and no common prefix, a 64-bit mask covers the reachable positions through length 115. At 116 it needs 65 bits.
- With 256 bytes on the short side, a 512-entry queue suffices through 515. At 516 the reachable length is 513.

![The first version jumps from 1.10 to 2.35 microseconds. The revised code takes 1.24 microseconds at 516 bytes.](figures/jaro-04-boundary.svg)

The revised byte matcher usually scans the shorter string. If the longer index needs heap storage and the shorter one fits a 129–512 entry queue, it indexes the shorter string instead. This works in either input order.

[Cost.lean](Cost.lean) proves the reach formula, both thresholds and the tradeoff for an additive cost model. Real timings also depend on letter distribution, common prefixes and hardware. Lean checks the mathematical model. Tests check the Mojo implementation.

## Where the rule helps

[Download the interactive cost map](cost-map.html) and open it locally. Select either metric and reverse the inputs to see the three timings.

![Jaro ran faster on 84 length pairs, slower on 13, with three overlapping ranges.](figures/jaro-05-geometry.svg)

At 96 × 8, the reachable part has 55 bytes. The new matcher fits it in a single mask and runs **8.02× faster**. At 8 × 32 the old code already scanned the shorter side. Time rose from 24.82 to 27.05 ns, about 9%. RapidFuzz also wins some shapes, including 1,024 × 8.

The [complete measurements](samples/README.md) include both argument orders, all slower cases and Jaro–Winkler.
