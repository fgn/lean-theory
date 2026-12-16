# Publication from worker reports

Use `import Candidate` and `open Domain Candidate`. Supply exactly one current status per registered worker. The caller verifies scope, final proofs, refutations and cancellation acknowledgements, and checks that the snapshot is complete. These tags carry no certificates, identities or history.

- `Code` abbreviates `Domain.Worker`. `encode : Worker → Code` returns the input unchanged. The five constructors are `.proof`, `.cancelled`, `.running`, `.crashed` and `.refuted`.
- `accept : List Code → Bool` requires at least one proof and permits only proofs or cancellations. It uses at most two linear scans. A proof with a cancellation passes. A crash blocks the proof. Empty and all-cancelled lists fail.
- After extracting the JSON field `workers`, pass its string array to `decideWorkers : List String → Bool`. `tag : Worker → String` emits the constructor spelling without the dot. `parse? : String → Option Code` rejects unknown names, causing a false decision. Parsing allocates a linear list of codes.

```lean
#eval decideWorkers ["proof", "cancelled"]  -- true
#eval decideWorkers ["proof", "crashed"]    -- false
```

## Laws

```lean
correct (ws : List Worker) :
  accept (ws.map encode) = publish ws
parse_tag (w : Worker) : parse? (tag w) = some (encode w)
decideWorkers_correct (ws : List Worker) :
  decideWorkers (ws.map tag) = publish ws

accept_perm {xs ys : List Code} (h : xs.Perm ys) : accept xs = accept ys
accept_append (xs ys : List Code) :
  accept (xs ++ ys) =
    ((accept xs && ys.all permits) || (xs.all permits && accept ys))

replace_iff (x y : Code) :
  (∀ l r : List Code, accept (l ++ x :: r) = accept (l ++ y :: r)) ↔
    (permits x = permits y ∧ (x == .proof) = (y == .proof))
collapse_blockers (ws : List Code) :
  accept (ws.map fun w => if permits w then w else .running) = accept ws
three_distinct {α : Type} (e : Worker → α) (d : List α → Bool)
  (ok : ∀ ws : List Worker, d (ws.map e) = publish ws) :
  e .proof ≠ e .cancelled ∧ e .proof ≠ e .crashed ∧ e .cancelled ≠ e .crashed
```

Publication needs three distinguishable values. A singleton separates proof from the rest. Adding one proof separates cancellation from any blocker. Collapsing all blockers loses their causes. Keep the original codes for diagnosis.
