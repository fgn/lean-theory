# Jaro and Jaro–Winkler measurements

These are four-way measurements from the second study. Each trial timed each build on the **same Intel Core i9-14900HX P-core, logical CPU 10**. The harness required a singleton affinity mask, checked the running CPU before and after each sample and required CPUID leaf 1A type 0x40. The host was shared.

| Build | Revision |
| --- | --- |
| RapidFuzz C++ | [4f1b40c839e1b17475e862065e1c88af0f11e086](https://github.com/rapidfuzz/rapidfuzz-cpp/commit/4f1b40c839e1b17475e862065e1c88af0f11e086) |
| Original Mojo | `3f22c1d4fa1588f41dfd4d82994e42bb8902687b` |
| Previous Mojo, swapping and clipping | `7bbc341aadaed74c841a96364f2537cb0df6701e` |
| New Mojo, rolling masks and cursors | `b845ab97469a33bb355167c6b904c5a8ecec5214` |

RapidFuzz [b560a3d6e2adf79017e805861c231e27bc938957](https://github.com/rapidfuzz/RapidFuzz/commit/b560a3d6e2adf79017e805861c231e27bc938957) pinned [8c59571](https://github.com/rapidfuzz/rapidfuzz-cpp/commit/8c59571ce74f47ff04c1a6520cc85848cff0e7ae). Its headers and native binary matched the standalone C++ checkout. The Mojo source and benchmark lab (`b50f9f8`) are private. The [model](../model.py), proofs and raw results can be checked without them. Rebuilding the measured binaries requires those sources.

## All targeted workloads

Each ratio is the geometric mean of the per-group median speedups over **previous Mojo**. Each group has equal weight. Values below one mean slower. The three counts per metric show faster, slower and overlapping time ranges across all 12 trials. They are descriptive and do not establish statistical significance.

| Samples | Groups per metric | Jaro | Counts | Jaro–Winkler | Counts |
| --- | ---: | ---: | --- | ---: | --- |
| [Repository paths](paths.tsv) | 1 | 1.15× | 1 / 0 / 0 | 1.17× | 1 / 0 / 0 |
| [Length grid](grid.tsv) | 100 | 1.54× | 67 / 10 / 23 | 1.54× | 65 / 12 / 23 |
| [Unequal lengths](skew.tsv) | 26 | 1.42× | 20 / 2 / 4 | 1.43× | 20 / 1 / 5 |
| [Lab suite](corpus.tsv) | 16 | 1.01× | 3 / 4 / 9 | 1.00× | 5 / 3 / 8 |
| [Queue boundary](edge.tsv) | 28 | 0.99× | 8 / 10 / 10 | 0.99× | 8 / 11 / 9 |
| [Distribution stress](challenge.tsv) | 54 | 1.77× | 42 / 4 / 8 | 1.76× | 39 / 4 / 11 |

- Paths cover every ordered nonself pair of 56 paths, 128 passes per trial.
- Grid and boundary rows give first length in `n` and second in `case`. Eight generated lowercase pairs differ at byte zero. The opposite order uses the same pairs reversed.
- Unequal lengths use 12 lowercase pairs per group, with order and short length in `case` and long length in `n`.
- The lab suite includes equal, near and unrelated ASCII and unequal Unicode at four lengths.
- Stress groups put the short input first. Each group has eight pairs, some identical by design. Cases cover four symbols, disjoint alphabets, cyclic shifts, a wide alphabet, common prefixes and runs of one value.

The same compiled loop called four native functions via a common C ABI on prepared bytes or code points. Each score includes matcher setup. Input decoding and Python were outside the timed region. No cached scorer was used. GCC 13.3 used `-O3 -march=native -DNDEBUG`. Mojo 1.1.0.dev2026090305 used `-O3 -D ASSERT=none`.

Each group ran 12 trials with equal pass counts across builds. The first build rotated through RapidFuzz, original, previous and new (0–3). Times are ns per call. Divide unrounded medians for speedup. [Recompute the table](summarize.py) with the standard library.

## What Theory Builder tried

One standard generation, four candidate designs, no additional generations. The earlier optimization stayed as a control. Separate question and example investigators identified the need to preserve the ordered streams. Four independent readers applied the frozen interfaces to ordinary and unseen inputs before a change in requirements.

- Direct vector loads and a shortcut for equal masks showed no clear improvement on paths.
- Preparing two rows together helped slightly. Excluding only the most recent hit breaks three-row batches. We kept serial exclusion and compared groups of two, four, six and eight. Four was best in the path screen.
- Per-letter cursors helped uneven inputs. The final code uses them for bytes with 65 through 2,048 searchable columns when the scan has at most 64 rows or the column count exceeds 512. Other lengths retain the mask or queue routines. The UInt32 path is unchanged.

These cutoffs are empirical. The proof gives the conditions for correctness and a bound on search probes. It does not choose the fastest implementation. The study measures the chosen code, with no control for the value of the discovery method itself.

## Checks

All four builds agreed within 1e-12 on 8,040 parity scores, 60 held-out scores and 9,952 scores from the timed inputs. The Mojo flag-array oracle covered all 16,129 ordered binary pairs through length six and dispatch boundaries through 2,049 bytes. The external suite passed 6,000 targeted rows.

A separate reader implemented both new rules from their description. Its first version omitted advancing after misses and passed 24,000 comparisons anyway. At fixed radius 32, searching 64 copies of one byte against 128 copies of a different byte took 3,632 scalar comparisons. Advancing on misses reduced this to 96. This counts comparisons in the model. The corrected model passed the same 24,000 cases.

From the study directory, `sh check.sh` builds six modules with Lean 4.36.0, audits ten declarations for nonstandard axioms and runs a fresh kernel replay. `python3 model.py` runs the independent checks.
