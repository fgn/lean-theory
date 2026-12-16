# Portfolio decisions

Use `import Candidate` and `open Domain Candidate`. Supply one current status per registered worker in the same scope. The caller checks roster coverage, proof validity, cancellation acknowledgment and refutations before encoding. The decision does not check this evidence.

| `Code` | `encode : Worker → Code` | Meaning of a block | Alone | With one proof |
|---|---|---|---|---|
| `.neutral` | `.cancelled` | Only cancellations, possibly empty | false | true |
| `.ready` | `.proof` | At least one proof, all others cancelled or proved | true | true |
| `.blocked` | `.running`, `.crashed`, `.refuted` | At least one blocker | false | false |

`merge : Code → Code → Code` takes the maximum in table order. `summarize : List Code → Code` folds it from `.neutral`. `block : List Worker → Code` summarizes the encoded workers. `accept : Code → Bool` recognizes `.ready`. `run : List Code → Bool` applies `accept` after summarizing. Send a block’s code to its parent, reserving `accept` for the final result.

After JSON decoding, pass the `workers` array to `runNames : List String → Bool`. It maps `encodeName : String → Code` over the names and calls `run`. `workerName : Worker → String` gives the five exact lowercase spellings. Unrecognized strings block release. JSON parsing is external.

```lean
#eval runNames ["proof", "cancelled"]  -- ready merged with neutral gives ready, true
#eval runNames ["proof", "crashed"]    -- ready merged with blocked gives blocked, false
#eval run []                          -- neutral, false
```

## Laws

Here `xs ys zs ws` are worker lists, `parts` is a list of worker lists, `cs ds` are code lists and `groups` is a list of code lists.

```text
correct ws            : run (ws.map encode) = publish ws
runNames_correct ws   : runNames (ws.map workerName) = publish ws
accept_block ws       : accept (block ws) = publish ws
block_append xs ys    : block (xs ++ ys) = merge (block xs) (block ys)
block_perm h          : block xs = block ys                    (h : xs.Perm ys)
block_stream ws       : block ws = ws.foldl (fun c w => merge c (encode w)) .neutral
grouped parts         : summarize (parts.map block) = block parts.flatten
grouped_correct parts : run (parts.map block) = publish parts.flatten
summarize_append cs ds : summarize (cs ++ ds) = merge (summarize cs) (summarize ds)
summarize_grouped groups : summarize (groups.map summarize) = summarize groups.flatten
summarize_perm h      : summarize cs = summarize ds            (h : cs.Perm ds)
resume cs c           : cs.foldl merge c = merge c (summarize cs)
encode_eq_iff u v     : encode u = encode v ↔ ∀ zs, publish (u :: zs) = publish (v :: zs)
block_eq_iff xs ys    : block xs = block ys ↔ ∀ zs, publish (xs ++ zs) = publish (ys ++ zs)
recover_block xs      : recover (publish xs) (publish (xs ++ [.proof])) = block xs
```

`merge_assoc`, `merge_comm` and `merge_self` permit regrouping, swapping and deduplicating equal codes. The identity and absorbing laws are simp lemmas. `recover : Bool → Bool → Code` reads the last two columns. `representative : Code → Worker` picks cancelled, proof or crashed, with `encode_representative c : encode (representative c) = c`.

For `tag : Worker → α`, `supports_iff tag` proves
`(∃ test : List α → Bool, ∀ ws, test (ws.map tag) = publish ws) ↔ (∃ read : α → Code, ∀ w, read (tag w) = encode w)`.
Given such a test and correctness proof, `three_required tag test h` proves `Function.Injective (fun c => tag (representative c))`. Three distinct reachable values suffice and are necessary.

`factor pack join finish cat ok` takes `cat : ∀ xs ys, pack (xs ++ ys) = join (pack xs) (pack ys)` and `ok : ∀ xs, finish (pack xs) = publish xs`. It yields a map to `Code` taking `pack xs` to `block xs` and preserving `join` as `merge` on all reachable summaries.

## Other observations

`observation_iff q` gives `(∃ read, ∀ w, read (encode w) = q w) ↔ q .running = q .crashed ∧ q .refuted = q .crashed`. By `refutation_lost`, even the full encoded list cannot detect a refutation. By `proof_seen ws`, `(ws.map encode).any (· == .ready) = ws.any (· == .proof)`. By `proof_lost`, no function of `block ws` alone always answers this last question.
