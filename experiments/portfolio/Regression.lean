import Candidate
import Entry1
import Entry2
import Entry3
import Entry4

/-! The four isolated author modules have only their enclosing namespace
renamed in this build. The original source and clients also build in isolation. -/
namespace Regression
open Domain Candidate

def p2 : Code → Entry2.Code
  | .neutral => .needsProof
  | .proof => .ready
  | .veto | .pending => .blocked

def p3 : Code → Entry3.Code
  | .neutral => .neutral
  | .proof => .ready
  | .veto | .pending => .blocked

def p4 : Code → Entry4.Code
  | .neutral => .cancelled
  | .proof => .proof
  | .veto | .pending => .blocked

theorem pointwise (w : Worker) :
    encode (Entry1.encode w) = encode w ∧
    p2 (encode w) = Entry2.encode w ∧ p3 (encode w) = Entry3.encode w ∧
    p4 (encode w) = Entry4.encode w := by cases w <;> exact ⟨rfl,rfl,rfl,rfl⟩

theorem quotients (x y : Code) :
    p2 (join x y) = Entry2.merge (p2 x) (p2 y) ∧
    p3 (join x y) = Entry3.merge (p3 x) (p3 y) ∧
    p4 (join x y) = Entry4.merge (p4 x) (p4 y) := by
  cases x <;> cases y <;> exact ⟨rfl,rfl,rfl⟩

theorem blocks (ws : List Worker) :
    p2 (block ws) = Entry2.summary ws ∧ p3 (block ws) = Entry3.block ws ∧
    p4 (block ws) = Entry4.summary (ws.map Entry4.encode) := by
  induction ws with
  | nil => exact ⟨rfl,rfl,rfl⟩
  | cons w ws ih =>
    rw [cons, (quotients _ _).1, (quotients _ _).2.1, (quotients _ _).2.2,
        ih.1, ih.2.1, ih.2.2, (pointwise w).2.1, (pointwise w).2.2.1, (pointwise w).2.2.2]
    rw [show w :: ws = [w] ++ ws from rfl, Entry2.summary_append, Entry3.block_append]
    cases w <;> exact ⟨rfl,rfl,rfl⟩

theorem same_answer (ws : List Worker) :
    allows (block ws) = Entry1.accept (ws.map Entry1.encode) ∧
    allows (block ws) = Entry2.decision (ws.map Entry2.encode) ∧
    allows (block ws) = Entry3.run (ws.map Entry3.encode) ∧
    allows (block ws) = Entry4.run (ws.map Entry4.encode) := by
  rw [(correct ws).2.1, Entry1.correct, Entry2.decision_spec, Entry3.correct, Entry4.run_correct]
  exact ⟨rfl,rfl,rfl,rfl⟩

theorem old_collision :
    p3 (block [.running]) = p3 (block [.crashed]) ∧
    pending (block [.running]) ≠ pending (block [.crashed]) := by decide

theorem witness_lost :
    block [.cancelled,.proof] = block [.proof,.cancelled] ∧
    Entry4.issue ([Worker.cancelled,.proof].map Entry4.encode) ≠
    Entry4.issue ([Worker.proof,.cancelled].map Entry4.encode) := by decide

theorem replacement (l r : List Worker) :
    (allows (block (l ++ .cancelled :: r)) = true →
      allows (block (l ++ .proof :: r)) = true) ∧
    ((allows (block (l ++ .cancelled :: r)) = false ∧
      allows (block (l ++ .proof :: r)) = true) ↔
      (l ++ r).all permits = true ∧ (l ++ r).any (· == .proof) = false) := by
  rw [(correct _).2.1, (correct _).2.1]
  simp only [publish, List.all_append, List.any_append, List.all_cons, List.any_cons]
  cases l.all permits <;> cases r.all permits <;> cases l.any (· == .proof) <;>
    cases r.any (· == .proof) <;> decide

theorem waiting_after_veto :
    allows (block [.crashed,.running]) = false ∧ pending (block [.crashed,.running]) = true ∧
    allows (block [.proof,.cancelled]) = true ∧ allows (block [.proof,.crashed]) = false :=
  ⟨rfl,rfl,rfl,rfl⟩

theorem no_withdrawal :
    block [.proof,.cancelled] = block [.proof,.proof] ∧
    allows (block [.cancelled]) ≠ allows (block [.proof]) := by decide

end Regression
