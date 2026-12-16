# Jaro measurements

The three builds ran in one process on the same Intel Core i9-14900HX P-core. Each sample checked CPU 10 affinity before and after timing. Linux listed this CPU under `cpu_core`, and CPUID leaf 1A returned type 0x40. The host was shared.

| Build | Revision |
| --- | --- |
| Original Mojo | `3f22c1d4fa1588f41dfd4d82994e42bb8902687b` |
| First optimization | `ce003d4ad1a5a2e555e4e797bc1fcb7e583f18cf` |
| Revised Mojo | `7bbc341aadaed74c841a96364f2537cb0df6701e` |
| RapidFuzz C++ tested | [4f1b40c839e1b17475e862065e1c88af0f11e086](https://github.com/rapidfuzz/rapidfuzz-cpp/commit/4f1b40c839e1b17475e862065e1c88af0f11e086) |
| RapidFuzz upstream | [b560a3d6e2adf79017e805861c231e27bc938957](https://github.com/rapidfuzz/RapidFuzz/commit/b560a3d6e2adf79017e805861c231e27bc938957) |

Upstream pins [8c59571](https://github.com/rapidfuzz/rapidfuzz-cpp/commit/8c59571ce74f47ff04c1a6520cc85848cff0e7ae). Its header tree and compiled library were identical to the standalone C++ build. The Mojo source and lab (`b50f9f8`) are private. The measurements below are available without those checkouts.

| Samples | Inputs |
| --- | --- |
| [Paths](final-path.tsv) | All 3,080 ordered pairs of 56 repository paths. Each trial averages 128 passes. |
| [Length grid](grid.tsv) | 100 shapes, eight pairs per shape, reversed pairs for the opposite order. |
| [Queue boundary](edge.tsv) and [first version](initial-edge.tsv) | 256 bytes paired with 14 lengths in both orders. Each version had its own three-way run. |
| [Lab suite](final-corpus.tsv) | Equal, near and unrelated ASCII, plus unequal Unicode at four lengths. |
| [Length imbalance](final-skew.tsv) | Thirteen size pairs in both orders, 12 generated pairs per group. |

All rows report nanoseconds per prepared pair. Nine trials rotate which build runs first (0 RapidFuzz, 1 original, 2 optimized). Each trial uses the same number of calls for all three builds and consumes every score. In the grid and boundary files, `n` is the first length and `case` is the second. The grid colors use the full sample ranges, with overlap marked separately. Speedups divide the two medians. The grid uses generated lowercase ASCII with distinct first letters. Its scale is discrete.

The lab driver used the same C ABI, compiled timing loop and prepared byte or code-point arrays. It excluded decoding, allocation of inputs and Python overhead. GCC 13.3 used `-O3 -march=native -DNDEBUG`. Mojo 1.1.0.dev2026090305 used `-O3 -D ASSERT=none`. A separate profile put the largest concentrations of cycles in the Jaro matchers.

All three versions agreed on 8,040 reference scores and every timed pair within 1e-12. Mojo also passed the flag-array oracle on 16,129 ordered binary string pairs through length six and 100 uneven boundary cases. The external TextDistance suite passed all 6,000 Jaro and Jaro–Winkler rows.

The study compared a direct implementation, a vector-mask alternative and the shorter scan. The vector change alone did not improve the path workload. The queue correction followed a failed stress case. These runs measure the resulting code. They do not compare the skill against other discovery methods.
