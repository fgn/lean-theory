# A summary for the supervisor

Import `Candidate`, open `Domain Candidate`. Use a complete authenticated snapshot, with exactly one entry per registered worker. This API has no event order, protocol validation, worker identifiers, or authority to publish. A proof and a cancellation permit publication together. A proof and a crash do not. An outstanding worker always causes waiting.

`Code` has four constructors `.neutral .proof .veto .pending` in increasing order of precedence. `encode : Worker → Code` maps cancellation to neutral, proof to proof, running to pending and the two other statuses to veto. `join` takes the higher precedence. `total : List Code → Code` folds right with join from neutral. `block : List Worker → Code` applies total after encoding. The three Boolean tests are `clear` (neutral or proof), `allows` (proof), `pending` (pending). `waiting ws` is whether ws contains any running worker.

```lean
assoc (a b c : Code) : join (join a b) c = join a (join b c)
comm (a b : Code) : join a b = join b a
identity (a : Code) : join .neutral a = a
cons (w : Worker) (ws : List Worker) :
  block (w :: ws) = join (encode w) (block ws)
read_join (a b : Code) :
  clear (join a b) = (clear a && clear b) ∧
  allows (join a b) = ((allows a && clear b) || (allows b && clear a)) ∧
  pending (join a b) = (pending a || pending b)
correct (ws : List Worker) :
  clear (block ws) = ws.all permits ∧
  allows (block ws) = publish ws ∧
  pending (block ws) = waiting ws
```
