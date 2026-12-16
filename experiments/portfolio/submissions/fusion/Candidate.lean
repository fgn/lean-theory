import Domain

namespace Candidate
open Domain

/-- A terminal veto and an outstanding worker both stop publication.
Only the latter causes waiting, even when both occur. -/
inductive Code where
  | neutral | proof | veto | pending
  deriving DecidableEq, Repr

def encode : Worker → Code
  | .proof => .proof
  | .cancelled => .neutral
  | .crashed | .refuted => .veto
  | .running => .pending

def join : Code → Code → Code
  | .pending, _ | _, .pending => .pending
  | .veto, _ | _, .veto => .veto
  | .proof, _ | _, .proof => .proof
  | _, _ => .neutral

def allows (c : Code) := c == .proof
def pending (c : Code) := c == .pending
def clear (c : Code) := c == .proof || c == .neutral

def total (cs : List Code) := cs.foldr join Code.neutral
def block (ws : List Worker) := total (ws.map encode)
def waiting (ws : List Worker) := ws.any (· == .running)

theorem assoc (a b c : Code) : join (join a b) c = join a (join b c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem comm (a b : Code) : join a b = join b a := by
  cases a <;> cases b <;> rfl

theorem identity (a : Code) : join .neutral a = a := by cases a <;> rfl

theorem cons (w : Worker) (ws : List Worker) :
    block (w :: ws) = join (encode w) (block ws) := rfl

theorem read_join (a b : Code) :
    clear (join a b) = (clear a && clear b) ∧
    allows (join a b) = ((allows a && clear b) || (allows b && clear a)) ∧
    pending (join a b) = (pending a || pending b) := by
  cases a <;> cases b <;> exact ⟨rfl,rfl,rfl⟩

theorem correct (ws : List Worker) :
    clear (block ws) = ws.all permits ∧
    allows (block ws) = publish ws ∧
    pending (block ws) = waiting ws := by
  induction ws with
  | nil => exact ⟨rfl,rfl,rfl⟩
  | cons w ws ih =>
    rw [cons, (read_join _ _).1, (read_join _ _).2.1, (read_join _ _).2.2, ih.1, ih.2.1, ih.2.2]
    simp only [publish, waiting, List.all_cons, List.any_cons]
    cases w <;> cases ws.all permits <;> cases ws.any (· == .proof) <;>
      cases ws.any (· == .running) <;> exact ⟨rfl,rfl,rfl⟩

end Candidate
