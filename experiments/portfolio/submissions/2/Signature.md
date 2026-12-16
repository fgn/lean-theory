# Publication from worker reports

Use `import Candidate` and `open Domain Candidate`. The three constructors of `Code` support `DecidableEq` and `Repr`. Supply exactly one current report per registered worker. The caller checks scope, final proofs, refutations and cancellation acknowledgements before encoding.

| Worker | `encode` result | Publish alone | With one proof peer |
|---|---|---|---|
| `.proof` | `.ready` | true | true |
| `.cancelled` | `.needsProof` | false | true |
| `.running`, `.crashed`, `.refuted` | `.blocked` | false | false |

`merge` combines blocks. A blocker wins, otherwise a proof wins, otherwise the block needs a proof. `answer` accepts only `.ready`. `summarize` folds from `.needsProof`, and `summary` encodes workers before folding. `decision` reads the final answer in one linear pass with a constant-size accumulator.

```lean
encode    : Worker → Code
merge     : Code → Code → Code
answer    : Code → Bool
summarize : List Code → Code
summary   : List Worker → Code
decision  : List Code → Bool

decision_spec (ws : List Worker) : decision (ws.map encode) = publish ws
proof_cancelled : decision ([.proof, .cancelled].map encode) = true
proof_crashed : decision ([.proof, .crashed].map encode) = false
empty : decision [] = false
```

Extract the JSON `workers` array of strings externally. `token` uses lowercase constructor names. `parseWorker` accepts exactly those strings. `evaluate` returns `none` on an unknown token and `some` of the decision otherwise.

```lean
token       : Worker → String
parseWorker : String → Option Worker
evaluate    : List String → Option Bool
parse_token (w : Worker) : parseWorker (token w) = some w
evaluate_spec (ws : List Worker) : evaluate (ws.map token) = some (publish ws)
```

## Combining reports and comparing blocks

`profile` gives the two publication answers in the table for any block. `tests` computes them from a code. Equality of both answers permits substitution between arbitrary left and right peers.

```lean
merge_assoc (a b c : Code) : merge (merge a b) c = merge a (merge b c)
merge_comm (a b : Code) : merge a b = merge b a
merge_idem (a : Code) : merge a a = a
merge_left (a : Code) : merge .needsProof a = a
merge_right (a : Code) : merge a .needsProof = a
block_left (a : Code) : merge .blocked a = .blocked
block_right (a : Code) : merge a .blocked = .blocked
summarize_nil : summarize [] = .needsProof
summarize_one (c : Code) : summarize [c] = c
summarize_cons (c : Code) (cs : List Code) : summarize (c :: cs) = merge c (summarize cs)
summarize_append (xs ys : List Code) :
  summarize (xs ++ ys) = merge (summarize xs) (summarize ys)
summarize_perm {xs ys : List Code} (h : xs.Perm ys) : summarize xs = summarize ys
summary_one (w : Worker) : summary [w] = encode w
summary_append (xs ys : List Worker) : summary (xs ++ ys) = merge (summary xs) (summary ys)

profile : List Worker → Bool × Bool
tests : Code → Bool × Bool
profile_spec (ws : List Worker) : profile ws = tests (summary ws)
profile_iff (xs ys : List Worker) : profile xs = profile ys ↔ summary xs = summary ys
summary_iff (xs ys : List Worker) : summary xs = summary ys ↔
  ∀ l r : List Worker, publish (l ++ xs ++ r) = publish (l ++ ys ++ r)
encode_iff (x y : Worker) : encode x = encode y ↔
  ∀ l r : List Worker, publish (l ++ x :: r) = publish (l ++ y :: r)
```

## Information requirements

The type parameters `α` and `β` below are implicit. `Exact send read` means `∀ ws, read (ws.map send) = publish ws`. Every exact independent encoding needs at least three values. Given the encoded proof, `recover` reconstructs any encoded worker's `Code` with at most two decoder calls.

```lean
Exact : (Worker → α) → (List α → Bool) → Prop
recover : (List α → Bool) → α → α → Code
recover_encode {send : Worker → α} {read : List α → Bool} (h : Exact send read) (w : Worker) :
  recover read (send .proof) (send w) = encode w
exact_iff (send : Worker → α) :
  (∃ read : List α → Bool, Exact send read) ↔ ∃ f : α → Code, ∀ w, f (send w) = encode w
necessary {send : Worker → α} {read : List α → Bool} (h : Exact send read)
  {x y : Worker} (e : send x = send y) : encode x = encode y
lower_bound {send : Worker → α} {read : List α → Bool} (h : Exact send read) :
  send .proof ≠ send .cancelled ∧ send .proof ≠ send .crashed ∧ send .cancelled ≠ send .crashed
no_bool (send : Worker → Bool) (read : List Bool → Bool) : ¬ Exact send read
```

`Recoverable q` means some function of the full code list returns `q ws` for every portfolio. A single merged code loses further information, including length.

```lean
Recoverable : (List Worker → β) → Prop
recoverable_iff (q : List Worker → β) : Recoverable q ↔
  ∀ l r : List Worker,
    q (l ++ .running :: r) = q (l ++ .crashed :: r) ∧
    q (l ++ .crashed :: r) = q (l ++ .refuted :: r)
cannot_detect_running : ¬ Recoverable (fun ws => ws.any (· == .running))
cannot_detect_refuted : ¬ Recoverable (fun ws => ws.any (· == .refuted))
joint_distinction {send : Worker → α} {read running refuted : List α → Bool}
  (h : Exact send read)
  (hr : ∀ ws : List Worker, running (ws.map send) = ws.any (· == .running))
  (hf : ∀ ws : List Worker, refuted (ws.map send) = ws.any (· == .refuted))
  {x y : Worker} (e : send x = send y) : x = y
```
