# Worker publication

```lean
import Candidate
open Candidate Domain

example (ws : List Worker) : run (ws.map encode) = Domain.publish ws := run_correct ws
example : run ([Worker.proof, .cancelled].map encode) = true := by decide
example : issue ([Worker.proof, .crashed].map encode) = .blocked 1 := by decide
```

Use one current status per registered worker in the same scope. Decode the five JSON strings in `workers` as the identically named `Domain.Worker` constructors, preserving order. The Boolean result is `run (ws.map encode)`. For `{"workers":["proof","cancelled"]}` it is `true`. Replacing `"cancelled"` with `"crashed"` gives `false`. Empty input also gives `false`.

## Decision

`encode : Worker → Code` keeps `.proof` and `.cancelled`, mapping running, crashed and refuted to `.blocked`. The same three values summarize groups. `merge : Code → Code → Code` takes the higher priority value, with blocked above proof above cancelled. `summary : List Code → Code` folds from cancelled. `clear c` is `c != .blocked`. `run : List Code → Bool` tests whether the summary is proof.

Here `ws` and `peers` are worker lists, `x y` are workers, and `xs ys cs` are code lists. Arguments are explicit unless shown in braces.

```lean
run_correct (ws) : run (ws.map encode) = Domain.publish ws
run_iff (cs) : run cs = true ↔ Code.proof ∈ cs ∧ Code.blocked ∉ cs
run_spec (cs) : run cs = (cs.all clear && cs.any (· == .proof))
add_proof (cs) : run (.proof :: cs) = cs.all clear
summary_spec (cs) : summary cs = if cs.all clear then
  (if cs.any (· == .proof) then .proof else .cancelled) else .blocked
summary_append (xs ys) : summary (xs ++ ys) = merge (summary xs) (summary ys)
summary_perm {xs ys} (h : xs.Perm ys) : summary xs = summary ys
encode_eq_iff (x y) : encode x = encode y ↔
  ∀ peers, Domain.publish (x :: peers) = Domain.publish (y :: peers)
```

Use `merge_assoc a b c` to associate right and `merge_comm a b` to swap. The simplifier knows `summary_nil`, `summary_cons`, `merge_self`, `merge_cancelled`, `cancelled_merge`, `merge_blocked` and `blocked_merge`.

For any `e : Worker → α`, `d : List α → Bool` and `h : ∀ ws, d (ws.map e) = Domain.publish ws`, `refines e d h {x y}` takes `e x = e y` to `encode x = encode y`. The theorem `three_required e d h` gives `e .proof ≠ e .cancelled ∧ e .proof ≠ e .crashed ∧ e .cancelled ≠ e .crashed`. Thus three values suffice and are necessary, or two bits in a fixed-width field.

## Optional receipts

`issue : List Code → Receipt` cites the first blocker, else the first proof, else returns `.cancelled`. `Receipt.code` drops the position. `check : List Code → Receipt → Bool` accepts any valid position, indexed from zero. By `check_workers ws r`, `check (ws.map encode) r = true` holds exactly under the corresponding condition.

| Receipt | Condition |
|---|---|
| `.proof i` | `ws[i]? = some .proof ∧ ∀ w ∈ ws, Domain.permits w = true` |
| `.blocked i` | `∃ w, ws[i]? = some w ∧ Domain.permits w = false` |
| `.cancelled` | `∀ w ∈ ws, w = .cancelled` |

`join : Nat → Receipt → Receipt → Receipt` takes the **left list length** and the two receipts, shifting a right position by that length. For receipts `r s` and natural number `n` the laws are

```lean
check_sound {cs r} : check cs r = true → summary cs = r.code
checked_publish {ws r} : check (ws.map encode) r = true → (r.code == .proof) = Domain.publish ws
check_issue (cs) : check cs (issue cs) = true
issue_code (cs) : (issue cs).code = summary cs
join_code (n r s) : (join n r s).code = merge r.code s.code
check_join {xs ys r s} : check xs r = true → check ys s = true →
  check (xs ++ ys) (join xs.length r s) = true
issue_append (xs ys) : issue (xs ++ ys) = join xs.length (issue xs) (issue ys)
```

Encoding and merging take constant time. A decision, receipt generation or check takes linear time at worst. A receipt adds at most one position. Recheck positions after reordering. The checker trusts the supplied snapshot, including scope, coverage, proof validation and cancellation acknowledgments. Codes cannot distinguish the three blocking causes. Keep the original records for diagnosis.
