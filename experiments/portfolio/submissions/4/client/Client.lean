import Candidate

open Candidate Domain

namespace Cedar

private theorem before (l r : List Worker) :
    publish (l ++ .cancelled :: r) = true ↔
      Code.proof ∈ (l ++ r).map encode ∧ Code.blocked ∉ (l ++ r).map encode := by
  rw [← run_correct, run_iff]
  simp [show encode .cancelled = Code.cancelled from rfl]

private theorem after (l r : List Worker) :
    publish (l ++ .proof :: r) = true ↔ Code.blocked ∉ (l ++ r).map encode := by
  rw [← run_correct, run_iff]
  simp [show encode .proof = Code.proof from rfl]

private theorem allCancelled (ws : List Worker) :
    Code.proof ∉ ws.map encode ∧ Code.blocked ∉ ws.map encode ↔
      ∀ w ∈ ws, w = .cancelled := by
  simp only [List.mem_map, not_exists, not_and, ← forall_and]
  exact forall_congr' fun w => forall_congr' fun _ => by cases w <;> decide

theorem preserves (l r : List Worker) :
    publish (l ++ .cancelled :: r) = true → publish (l ++ .proof :: r) = true := by
  rw [before, after]
  exact And.right

theorem gain_iff (l r : List Worker) :
    (publish (l ++ .cancelled :: r) = false ∧ publish (l ++ .proof :: r) = true) ↔
      ∀ w ∈ l ++ r, w = .cancelled := by
  rw [Bool.eq_false_iff, ne_eq, before, after, ← allCancelled]
  exact ⟨fun ⟨h, b⟩ => ⟨fun p => h ⟨p, b⟩, b⟩, fun ⟨h, b⟩ => ⟨fun t => h t.1, b⟩⟩

theorem strict_gain : publish [.cancelled] = false ∧ publish [.proof] = true := by decide
theorem unchanged_refusal :
    publish [.cancelled, .crashed] = false ∧ publish [.proof, .crashed] = false := by decide
example : publish [.proof, .cancelled] = true := by decide

#check preserves
#check gain_iff
#print axioms preserves
#print axioms gain_iff
#print axioms strict_gain
#print axioms unchanged_refusal
end Cedar
