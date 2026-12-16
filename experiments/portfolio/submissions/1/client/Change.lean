import Candidate

open Domain Candidate

namespace PineChange

/- The original representation. -/

def anyRunning (cs : List Code) : Bool :=
  cs.any (· == .running)

theorem running_correct (ws : List Worker) :
    anyRunning (ws.map encode) = true ↔ Worker.running ∈ ws := by
  change (ws.map id).any (· == Worker.running) = true ↔ _
  simp [List.any_eq_true]

theorem running_after_veto :
    accept ([Worker.crashed, .running].map encode) = false ∧
    anyRunning ([Worker.crashed, .running].map encode) = true ∧
    anyRunning ([Worker.crashed, .crashed].map encode) = false := by
  rw [correct, running_correct]
  decide

/- The optional three-value collapse documented by the signature. -/

def blockerCollapse (c : Code) : Code :=
  if permits c then c else .running

theorem collapsed_correct (ws : List Worker) :
    accept ((ws.map encode).map blockerCollapse) = publish ws :=
  (collapse_blockers (ws.map encode)).trans (correct ws)

theorem noCollapsedDecoder :
    ¬ ∃ d : List Code → Bool, ∀ ws : List Worker,
      d ((ws.map encode).map blockerCollapse) = true ↔ Worker.running ∈ ws := by
  rintro ⟨d, h⟩
  have yes := (h [.running]).mpr (by decide)
  have no : Worker.running ∈ [Worker.crashed] := (h [.crashed]).mp yes
  exact (by decide : Worker.running ∉ [Worker.crashed]) no

-- The code named .crashed represents either terminal blocker here.
-- It is only an internal representative, never a diagnosis.
def repair (c : Code) : Code :=
  if c == .refuted then .crashed else c

theorem repair_range (c : Code) :
    repair c = .proof ∨ repair c = .cancelled ∨
    repair c = .running ∨ repair c = .crashed := by
  cases c <;> decide

theorem repair_correct (ws : List Worker) :
    accept ((ws.map encode).map repair) = publish ws ∧
    (anyRunning ((ws.map encode).map repair) = true ↔ Worker.running ∈ ws) := by
  constructor
  · have same : blockerCollapse ∘ repair = blockerCollapse := by
      funext c
      cases c <;> rfl
    calc
      _ = accept (((ws.map encode).map repair).map blockerCollapse) :=
            (collapse_blockers _).symm
      _ = accept ((ws.map encode).map blockerCollapse) := by rw [List.map_map, same]
      _ = publish ws := collapsed_correct ws
  · have same : (fun c : Code => c == .running) ∘ repair = (· == .running) := by
      funext c
      cases c <;> rfl
    rw [← running_correct ws]
    unfold anyRunning
    rw [List.any_map, same]

-- Four witnesses must have pairwise distinct pointwise summaries.
theorem four_distinct {α : Type} (e : Worker → α) (pub run : List α → Bool)
    (ok : ∀ ws : List Worker, pub (ws.map e) = publish ws)
    (detect : ∀ ws : List Worker, run (ws.map e) = true ↔ Worker.running ∈ ws) :
    e .proof ≠ e .cancelled ∧ e .proof ≠ e .crashed ∧ e .cancelled ≠ e .crashed ∧
    e .running ≠ e .proof ∧ e .running ≠ e .cancelled ∧ e .running ≠ e .crashed := by
  obtain ⟨pc, pb, cb⟩ := three_distinct e pub ok
  have sep (w : Worker) (hw : Worker.running ≠ w) : e .running ≠ e w := by
    intro eq
    have yes := (detect [.running]).mpr (by decide)
    simp only [List.map_cons, List.map_nil, eq] at yes
    have mem : Worker.running ∈ [w] := (detect [w]).mp yes
    exact hw (by simpa using mem)
  exact ⟨pc, pb, cb, sep _ (by decide), sep _ (by decide), sep _ (by decide)⟩

#check running_correct
#check repair_correct
#check four_distinct
#print axioms running_correct
#print axioms running_after_veto
#print axioms collapsed_correct
#print axioms noCollapsedDecoder
#print axioms repair_range
#print axioms repair_correct
#print axioms four_distinct

/- Maintenance window. Withdrawing one report removes that occurrence. -/

def robust (cs : List Code) : Bool :=
  accept cs && decide (2 ≤ cs.count Worker.proof)

def stable (ws : List Worker) : Prop :=
  publish ws = true ∧
  ∀ (l : List Worker) (w : Worker) (r : List Worker),
    ws = l ++ w :: r → publish (l ++ r) = true

theorem allowed_iff (ws : List Worker) :
    publish ws = true ↔ ws.all permits = true ∧ 0 < ws.count Worker.proof := by
  simp [publish, List.count_pos_iff, List.any_eq_true]

theorem robust_correct (ws : List Worker) :
    robust (ws.map encode) = true ↔ stable ws := by
  rw [robust, Bool.and_eq_true, correct, decide_eq_true_eq]
  change (publish ws = true ∧ 2 ≤ (ws.map id).count Worker.proof) ↔ _
  rw [List.map_id]
  constructor
  · rintro ⟨allowed, twice⟩
    refine ⟨allowed, ?_⟩
    rintro l w r rfl
    rw [allowed_iff] at allowed ⊢
    simp only [List.all_append, List.all_cons, Bool.and_eq_true, List.count_append] at allowed ⊢
    rw [List.count_append, List.count_cons] at twice
    exact ⟨⟨allowed.1.1, allowed.1.2.2⟩, by split at twice <;> omega⟩
  · rintro ⟨allowed, survives⟩
    refine ⟨allowed, ?_⟩
    have mem := List.count_pos_iff.mp ((allowed_iff ws).mp allowed).2
    obtain ⟨l, r, eq⟩ := List.append_of_mem mem
    have rest := ((allowed_iff _).mp (survives l .proof r eq)).2
    rw [List.count_append] at rest
    rw [eq, List.count_append, List.count_cons_self]
    omega

def answers (cs : List Code) : Bool × Bool :=
  (accept cs, anyRunning cs)

theorem collision :
    answers [.proof] = answers [.proof, .proof] ∧
    robust [.proof] = false ∧ robust [.proof, .proof] = true ∧
    answers [.proof, .cancelled] = answers [.proof, .proof] ∧
    robust [.proof, .cancelled] = false := by
  decide

-- Orient a separating pair so that ys survives withdrawal.
-- Then even the shorter, non-robust side must contain at least one report.
theorem collision_lower_bound {xs ys : List Code}
    (same : answers xs = answers ys) (yes : robust ys = true) :
    1 ≤ xs.length ∧ 2 ≤ ys.length := by
  have allowed : accept xs = accept ys := congrArg Prod.fst same
  rw [robust, Bool.and_eq_true, decide_eq_true_eq] at yes
  constructor
  · have nonempty : xs ≠ [] := by
      intro empty
      have reject : accept [] = false := correct []
      rw [empty, reject, yes.1] at allowed
      contradiction
    exact List.length_pos_iff.mpr nonempty
  · exact Nat.le_trans yes.2 List.count_le_length

theorem noAnswerDecoder :
    ¬ ∃ d : Bool × Bool → Bool, ∀ cs : List Code, d (answers cs) = robust cs := by
  rintro ⟨d, ok⟩
  obtain ⟨same, no, yes, _⟩ := collision
  have impossible : false = true := by
    rw [← no, ← yes, ← ok, ← ok, same]
  contradiction

#check robust_correct
#check noAnswerDecoder
#print axioms robust_correct
#print axioms collision
#print axioms collision_lower_bound
#print axioms noAnswerDecoder

end PineChange
