# The best booking value by deadline

For a finite list of offers `[s,e,v]` with integer `0 ≤ s < e` and `v ≥ 0`, choose any subset of input positions. Each chosen offer earns its value once and occupies one room throughout `[s,e)`. Two may touch at an endpoint. The empty schedule earns zero. Input positions distinguish repeated offers.

Run `python3.12 solution.py` with a JSON object on standard input. For example, `{"jobs":[[1,3,2],[0,2,2],[0,1,1]]}` prints `3`. In Python, from the directory containing `solution.py`,

```python
from solution import Frontier, profile, schedule, solve

jobs = [[1, 3, 2], [0, 2, 2], [0, 1, 1]]
assert solve({"jobs": jobs}) == 3
assert schedule(jobs) == (3, [2, 0])  # original indices in chronological order
state = profile(jobs)
assert state.value_at(1) == 1
assert state.best == 3
state.append(2, 4, 5)
assert state.best == 7
```

## State and update law

A partial schedule finishing at time `r` with total `a` can replace another finishing at `r' ≥ r` with total `a' ≤ a` for every subsequent booking that fits after the latter. The replacement ends early enough and earns at least as much.

For offers processed so far, let **F(t)** be the maximum attainable total using only offers ending by the nonnegative integer deadline **t**. Keep the point (0,0) and just the times when F strictly increases, paired with the new totals. Both coordinates increase strictly. The last point at or before t gives F(t), and the last total gives the unrestricted optimum.

`Frontier()` starts empty. `value_at(t)` and `best` read these two quantities. `append(s,e,v)` requires e at least every previously processed finish, even if a previous offer made no improvement. It raises `ValueError` on decreasing finish. `profile(jobs)`, `schedule(jobs)` and `solve(case)` sort a copy so callers may supply any order.

**Update theorem.** Write F for the old function and G for the new one. Then

```text
G(t) = F(t)                         if t < e
G(t) = max(F(t), F(s) + v)          if t ≥ e
```

Before e the new offer is ineligible. For later deadlines, a schedule omitting it earns at most F(t). If it uses the offer, every other chosen interval must end by s. An interval starting at or after e would finish strictly later than e, contrary to processing order. Conversely, an optimizer at s can be extended by this offer, including when a previous booking ends exactly at s. Both bounds are attained by the respective choices. Induction from the empty list proves correctness. Equal finishes may arrive in either order.

Since F is constant from e onward, the update only changes the last point at e or adds one there, and only on a strict gain. In the example the sorted offers raise the best value to 1, 2, then 3. Keeping only the current winner [0,2,2] after the first two would lose [0,1,1], which combines with [1,3,2]. The same winner without that earlier alternative yields just 2.

## Exactly which differences can future bookings reveal?

Fix T and compare histories whose offers end by T. Allow any common continuation ordered by finish with all finishes at least T. Two histories have the same final optimum for **every** such continuation if and only if their F functions agree. Equality persists by the update theorem. Conversely, if they differ at s, append a single offer starting at s and ending at `max(s,T)+1` with value M larger than both current optima. The resulting totals are M plus the respective F(s). Thus any exact summary for these continuations must distinguish different functions. This concerns information, without a claim about minimum bytes.

The order restriction matters. The single offers [0,2,1] and [1,2,1] have identical F. Adding [0,1,1] out of order gives optima 1 and 2. Rebuild from the offers if the ordering assumption fails.

## Recovering a schedule

F alone loses identity. For `[[0,2,1],[0,2,0]]` and `[[0,2,0],[1,2,1]]`, F is zero until 2 and one thereafter. The sole optimal index is 0 in the first case and 1 in the second. A decoder given just F cannot return a correct list for both.

On a strict gain, `append` returns the updated point's slot and the slot used at s. Slots are numbered from zero for the empty schedule. Otherwise it returns `None`. To retain one witness, `schedule` records the input index and predecessor in the updated slot, overwriting any earlier link there. Each predecessor finishes strictly earlier. Only the last slot can be overwritten, so no existing link refers to it. Following links from the final slot to zero and reversing therefore yields compatible occurrences whose values sum to the optimum. Ties need no extra link.

With n offers and k strict increases in the final function, sorting takes O(n log(n+1)) time and O(n) space. A sorted stream needs O(k+1) space, O(log(k+2)) amortized time per update, the same time per deadline query, and O(1) time for the optimum. Witness links cost O(k+1) additional space and reconstruction takes time linear in the returned list plus one. These counts treat integer comparison and addition as unit operations.
