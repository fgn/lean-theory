import Candidate

open Domain Candidate

namespace Pine

-- Put the chosen worker at the front and split off its contribution.
theorem splitWorker (l r : List Worker) (w : Worker) :
    publish (l ++ w :: r) =
      ((publish [w] && (l ++ r).all permits) ||
       (permits w && publish (l ++ r))) := by
  rw [← correct, accept_perm (List.perm_middle.map encode)]
  change accept (([w].map encode) ++ ((l ++ r).map encode)) = _
  rw [accept_append, correct, correct]
  simp [List.all_map, show permits ∘ encode = permits from rfl,
    show permits (encode w) = permits w from rfl]

theorem cancelledCase (l r : List Worker) :
    publish (l ++ .cancelled :: r) = publish (l ++ r) := by
  rw [splitWorker]
  simp [show publish [.cancelled] = false from rfl,
    show permits .cancelled = true from rfl]

theorem proofCase (l r : List Worker) :
    publish (l ++ .proof :: r) = ((l ++ r).all permits || publish (l ++ r)) := by
  rw [splitWorker]
  simp [show publish [.proof] = true from rfl, show permits .proof = true from rfl]

theorem preserves (l r : List Worker) :
    publish (l ++ .cancelled :: r) = true →
    publish (l ++ .proof :: r) = true := by
  rw [cancelledCase, proofCase]
  intro old
  simp [old]

-- Translate the two observable facts about the peers to their individual tags.
theorem peers (ws : List Worker) :
    (publish ws = false ∧ ws.all permits = true) ↔
      ∀ w ∈ ws, w = Worker.cancelled := by
  constructor
  · rintro ⟨refusal, valid⟩ w hw
    rw [publish, valid, Bool.true_and, List.any_eq_false] at refusal
    have permitted := List.all_eq_true.mp valid w hw
    have noProof := refusal w hw
    cases w <;> simp_all [permits]
  · intro h
    have valid : ws.all permits = true := List.all_eq_true.mpr (by
      intro w hw
      rw [h w hw]
      rfl)
    refine ⟨?_, valid⟩
    rw [publish, valid, Bool.true_and, List.any_eq_false]
    intro w hw
    rw [h w hw]
    decide

theorem gainIff (l r : List Worker) :
    (publish (l ++ .cancelled :: r) = false ∧
     publish (l ++ .proof :: r) = true) ↔
      ∀ w ∈ l ++ r, w = Worker.cancelled := by
  rw [cancelledCase, proofCase, ← peers]
  cases publish (l ++ r) <;> simp

theorem strictGain :
    publish [.cancelled] = false ∧ publish [.proof] = true :=
  (gainIff [] []).mpr (by simp)

theorem unchangedRefusal :
    publish [.cancelled, .crashed] = false ∧ publish [.proof, .crashed] = false := by
  decide

theorem unchangedSuccess :
    publish [.proof, .cancelled] = true ∧ publish [.proof, .proof] = true := by
  decide

-- A proof by itself cannot override a crash.
theorem proofOnlyFails :
    [Worker.proof, .crashed].any (· == .proof) = true ∧
      publish [.proof, .crashed] = false := by
  decide

#check preserves
#check gainIff
#print axioms preserves
#print axioms gainIff
#print axioms strictGain
#print axioms unchangedRefusal
#print axioms unchangedSuccess
#print axioms proofOnlyFails
#eval decideWorkers ["cancelled"]
#eval decideWorkers ["proof"]
#eval decideWorkers ["proof", "cancelled"]
#eval decideWorkers ["proof", "crashed"]

end Pine
