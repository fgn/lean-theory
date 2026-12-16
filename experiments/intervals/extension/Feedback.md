# Room extension trial

## Before opening this packet's interface

For every finite list of indexed offers, return the highest feasible revenue and the exact number of subsets of positions achieving that revenue. No ordering of the same subset makes another solution. Sharing just an endpoint is allowed. The empty subset counts once if revenue zero is optimal. Two zero-value bookings [0,1) and [1,2) give [0,4]. Moving the first end to 2 invalidates their joint use and gives [0,3]. I will independently enumerate position subsets, check every selected pair directly and count the ties. I will separate the fallback oracle costs from the costs of computing the answers.

Exposure consists of the assignment, the theory-frogs skill and stress sheet, the completed and frozen room-use packet including its interface, and now this task, its receipt and the first ten inputs. No answer key, outside help or author discussion.

## Result and first obstruction

**Solved with a client extension.** Recovering the new answer solely from the old value summary and one witness is **obstructed**. My first probe used these two histories, in input order.

| History | Append results | Old schedule | Required result |
|---|---|---|---|
| A = [(0,1,1),(0,1,0)] | (1,0), None | (1,[0]) | [1,1] |
| B = [(0,1,1),(0,1,1)] | (1,0), None | (1,[0]) | [1,2] |

Both deadline functions rise from 0 to 1 at time 1 and never change again. Both have the same finish bound. The public update collapses a tie and a loss into `None`. Retaining one optimizer consequently undercounts B. No deterministic decoder of those old outputs, even given the number of offers, can handle both. One-offer lists have count 1 for a positive value and 2 for zero, so two offers per history are minimal at equal length. For F alone with no length or update information, even the empty list and a single zero-valued offer give different counts.

Keeping just the final count as well still fails. Append (0,2,2) to A and B. Both now give [2,1], with equal F and the same winning occurrence. Adding (1,2,2) yields [3,1] and [3,2], while adding (2,3,2) instead yields [4,1] for both. The distinction at deadline 1 can matter after an intervening improvement. The same example refutes retaining just the current winner for value, since that winner cannot combine with (1,2,2).

## What the client adds

The existing public `Frontier` is unchanged. Its `append` detects a strict gain, `value_at` and `best` distinguish ties on non-gains, and `best` supplies the returned value. The new state is a time-indexed list of multiplicities, with lookup by binary search. This is additional client data and an update rule. It needs no new operation on the library, access to private slots, second value solver or change in domain assumptions. No answer bypasses the interface. Raw subset enumeration is used only as a cross-check. The public README supplied the value invariant, sorted update proof, continuation test and witness strategy.

Let F(t) be the optimum by deadline t and C(t) the number of subsets obtaining F(t) by then. Initially (F,C) is (0,1) everywhere. Process each input position once in nondecreasing finish order. For row (s,e,v), earlier deadlines remain unchanged. At t ≥ e all old offers are eligible. Omission gives the old global pair (b,c). Inclusion gives (F(s)+v,C(s)), since deleting this occurrence is a bijection from feasible subsets containing it to feasible subsets ending by s. Positive length and sorted finishes exclude any other selected row starting at or after e. Touching at s is allowed. The two classes are disjoint by position even for duplicate rows. Keep the winning count on a strict inequality and add counts on a tie. Induction therefore proves both components.

A strict gain replaces the unrestricted count by C(s), even when this decreases the count. Otherwise a tie adds C(s) and a loss changes nothing. Reading F(s) after the public update is valid because s < e. The count list adds a point at e for a win or tie and overwrites the last point when e repeats. In B, the first update creates count 1 at time 1. The second leaves the value slot unchanged but replaces its count with 2. In A that replacement would be an error. Repeating an end never permits selecting both rows together. Zero-value rows at consecutive touching times instead double the count each time.

At a fixed finish bound T, equality of both functions suffices for every legal common continuation by induction. Conversely a difference in either component at s becomes observable after adding (s,max(s,T)+1,M), where M exceeds both old maxima. The resulting pair is (F(s)+M,C(s)). Thus losing a distinct count at any deadline can lose an answer. This is an information claim, without a lower bound on encoded bytes.

Even the pair of functions omits occurrence identity. Reversing A preserves both functions but changes the sole optimal index from 0 to 1. To retain one witness, use the public schedule routine or keep an occurrence and predecessor per improving value slot. A predecessor ends strictly earlier and only the last slot is overwritten. A tied inclusion can preserve the omission witness while still adding its multiplicity.

## Evidence and costs

Ran `python3.12 -B client.py` here under Python 3.12.3, exit 0. All 86 packet rows and all 111,151 ordered lists of length 0 through 4 with endpoints in 0 through 3 and values in 0 through 2 matched explicit enumeration, including checks before, at and after each finish. Saved answers round-tripped exactly. The initial examples gave [0,4] and [0,3]. For 1,000 touching zero-value rows the result was [0,2^1000]. For 1,000 identical intervals with value 0 or 1, results were [0,1001] and [1,1000] respectively. Finite tests cannot prove the general invariant or asymptotic costs.

Sorting n rows takes O(n log(n+1)) time and O(n) space under unit-cost integer operations. With d distinct finish times, the combined stream state uses O(d+1) integer entries. Each update or deadline query costs O(log(d+2)) amortized and final pair access is constant time. Exact additions can involve O(n+1) bits. With n touching zero rows the stored counts use Θ(n²) total bits and the final count takes n+1 bits, even though F is constant. The separate oracle uses O(2^n (n+1)^2) time and O(2^n+n) auxiliary entries. The file harness buffers packet data and outputs. A remaining cost question is how much exact count history can be compressed for particular workloads. No change to the value API was needed here.
