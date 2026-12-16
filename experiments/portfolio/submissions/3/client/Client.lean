import Candidate
open Domain Candidate

namespace Ash

theorem block_cons (w : Worker) (ws : List Worker) :
    block (w :: ws) = merge (encode w) (block ws) := by
  have one : block [w] = encode w := by cases w <;> rfl
  exact (block_append [w] ws).trans (by rw [one])

theorem at_position (xs ys : List Worker) (w : Worker) :
    publish (xs ++ w :: ys) = accept (merge (encode w) (block (xs ++ ys))) := by
  rw [← accept_block, block_perm List.perm_middle, block_cons]

theorem neutral_iff (ws : List Worker) :
    block ws = .neutral ↔ ∀ w ∈ ws, w = Worker.cancelled := by
  induction ws with
  | nil => simp [show block [] = .neutral from rfl]
  | cons w ws ih =>
    rw [block_cons, List.forall_mem_cons, ← ih]
    cases w <;> cases block ws <;> decide

theorem preserves (xs ys : List Worker) :
    publish (xs ++ .cancelled :: ys) = true →
    publish (xs ++ .proof :: ys) = true := by
  rw [at_position, at_position]
  cases block (xs ++ ys) <;> decide

theorem strict_gain (xs ys : List Worker) :
    (publish (xs ++ .cancelled :: ys) = false ∧
     publish (xs ++ .proof :: ys) = true) ↔
      ∀ w ∈ xs ++ ys, w = Worker.cancelled := by
  rw [at_position, at_position, ← neutral_iff]
  cases block (xs ++ ys) <;> decide

theorem gain_example :
    publish [.cancelled] = false ∧ publish [.proof] = true := by decide

theorem unchanged_refusal :
    publish [.cancelled, .crashed] = false ∧
    publish [.proof, .crashed] = false := by decide

theorem unchanged_permission :
    publish [.proof, .cancelled] = true ∧
    publish [.proof, .proof] = true := by decide

#check preserves
#check strict_gain
#print axioms preserves
#print axioms strict_gain
#print axioms gain_example
#print axioms unchanged_refusal
#print axioms unchanged_permission

end Ash
