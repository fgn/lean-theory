import Std
namespace Domain

inductive Worker where
  | proof | cancelled | running | crashed | refuted
  deriving DecidableEq, Repr

def permits (w : Worker) : Bool := w == .proof || w == .cancelled

def publish (ws : List Worker) : Bool :=
  ws.all permits && ws.any (· == .proof)

end Domain
