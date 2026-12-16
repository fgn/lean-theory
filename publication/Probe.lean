import TheoryLab

/- Replay the viewer's experiments against the same definitions used by the
   proof. The page consumes this table. It never needs a Lean runtime. -/
open TheoryLab.Publication Worker

def statuses : List Worker := [proof, cancelled, running, crashed, refuted]

def nameOf : Worker → String
  | proof => "proof"
  | cancelled => "cancelled"
  | running => "running"
  | crashed => "crashed"
  | refuted => "refuted"

def labelOf : Decision → String
  | .blocked => "blocked"
  | .cancelled => "cancelled"
  | .proof => "proof"

def viewOf : View → String
  | .waiting => "waiting"
  | .veto => "veto"
  | .cancelled => "cancelled"
  | .proof => "proof"

def main : IO Unit := do
  for x in statuses do
    for peers in ([] :: statuses.map (fun p => [p])) do
      let ws := x :: peers
      let peer := peers.head?.map nameOf |>.getD "none"
      IO.println s!"{nameOf x} {peer} {labelOf (decision x)} {viewOf (view x)} {publish ws} {waiting ws}"
