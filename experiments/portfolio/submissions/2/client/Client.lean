import Candidate

open Domain Candidate

namespace Lime

theorem atWorker (l r : List Worker) (w : Worker) :
    publish (l ++ w :: r) = answer (merge (encode w) (summary (l ++ r))) := by
  rw [← decision_spec]
  change answer (summary (l ++ ([w] ++ r))) = _
  rw [summary_append, summary_append, summary_one, summary_append,
      ← merge_assoc, merge_comm (summary l) (encode w), merge_assoc]

theorem replace_preserves (l r : List Worker) :
    publish (l ++ .cancelled :: r) = true →
    publish (l ++ .proof :: r) = true := by
  rw [atWorker, atWorker]
  cases summary (l ++ r) <;> decide

theorem gain_code (l r : List Worker) :
    (publish (l ++ .cancelled :: r) = false ∧ publish (l ++ .proof :: r) = true) ↔
      summary (l ++ r) = .needsProof := by
  rw [atWorker, atWorker]
  cases summary (l ++ r) <;> decide

theorem needs_cons (w : Worker) (c : Code) :
    merge (encode w) c = .needsProof ↔ w = .cancelled ∧ c = .needsProof := by
  cases w <;> cases c <;> decide

theorem needs_iff (ws : List Worker) :
    summary ws = .needsProof ↔ ∀ w ∈ ws, w = Worker.cancelled := by
  induction ws with
  | nil => simp [show summary [] = .needsProof from summarize_nil]
  | cons w ws ih =>
    change summary ([w] ++ ws) = _ ↔ _
    rw [summary_append, summary_one, needs_cons, ih]
    simp

theorem gain_iff (l r : List Worker) :
    (publish (l ++ .cancelled :: r) = false ∧ publish (l ++ .proof :: r) = true) ↔
      ∀ w ∈ l ++ r, w = Worker.cancelled := by
  rw [gain_code, needs_iff]

theorem strict_gain :
    publish [.cancelled] = false ∧ publish [.proof] = true :=
  (gain_iff [] []).mpr (by simp)

theorem unchanged_refusal :
    publish [.cancelled, .crashed] = false ∧ publish [.proof, .crashed] = false := by
  decide

theorem proof_with_cancel :
    publish [.proof, .cancelled] = true := by
  rw [← decision_spec]
  exact proof_cancelled

-- A proof by itself cannot override a crashed peer.
theorem wrong_any_proof :
    let ws : List Worker := [.proof, .crashed]
    ws.any (· == .proof) = true ∧ publish ws = false := by
  decide

#eval evaluate ["proof", "cancelled"]
#eval evaluate ["proof", "crashed"]
#eval evaluate []
#check replace_preserves
#check gain_iff
#print axioms replace_preserves
#print axioms gain_iff
#print axioms strict_gain
#print axioms unchanged_refusal
#print axioms proof_with_cancel
#print axioms wrong_any_proof

end Lime
