import Domain

namespace Candidate

open Domain

/-- A code retains the complete current status. -/
abbrev Code := Worker

def encode (w : Worker) : Code := w

def accept (cs : List Code) : Bool := publish cs

theorem correct (ws : List Worker) :
    accept (ws.map encode) = publish ws := by
  change publish (ws.map id) = publish ws
  rw [List.map_id]

/-- At least one part must succeed and the other part must permit success. -/
theorem accept_append (xs ys : List Code) :
    accept (xs ++ ys) =
      ((accept xs && ys.all permits) || (xs.all permits && accept ys)) := by
  simp only [accept, publish, List.all_append, List.any_append]
  cases xs.all permits <;> cases ys.all permits <;>
    cases xs.any (· == .proof) <;> cases ys.any (· == .proof) <;> rfl

theorem accept_perm {xs ys : List Code} (h : xs.Perm ys) :
    accept xs = accept ys := by
  simp only [accept, publish, h.all_eq, h.any_eq]

/-- Exact test for replacing a single status with arbitrary peers on both sides. -/
theorem replace_iff (x y : Code) :
    (∀ l r : List Code, accept (l ++ x :: r) = accept (l ++ y :: r)) ↔
      (permits x = permits y ∧ (x == .proof) = (y == .proof)) := by
  constructor
  · intro h
    have alone (w : Code) : accept [w] = (w == .proof) := by cases w <;> rfl
    have paired (w : Code) : accept [w, .proof] = permits w := by cases w <;> rfl
    exact ⟨(paired x).symm.trans ((h [] [.proof]).trans (paired y)),
      (alone x).symm.trans ((h [] []).trans (alone y))⟩
  · rintro ⟨hp, hw⟩ l r
    simp only [accept, publish, List.all_append, List.any_append,
      List.all_cons, List.any_cons, hp, hw]

/-- For publication only, every blocker may be represented by the same tag. -/
theorem collapse_blockers (ws : List Code) :
    accept (ws.map fun w => if permits w then w else .running) = accept ws := by
  let f : Code → Code := fun w => if permits w then w else .running
  have hp : permits ∘ f = permits := by
    funext w
    cases w <;> rfl
  have hw : (fun w : Code => w == .proof) ∘ f = (· == .proof) := by
    funext w
    cases w <;> rfl
  change accept (ws.map f) = accept ws
  simp only [accept, publish, List.all_map, List.any_map, hp, hw]

/-- Every exact per-worker encoding needs at least three distinct outputs. -/
theorem three_distinct {α : Type} (e : Worker → α) (d : List α → Bool)
    (ok : ∀ ws : List Worker, d (ws.map e) = publish ws) :
    e .proof ≠ e .cancelled ∧ e .proof ≠ e .crashed ∧ e .cancelled ≠ e .crashed := by
  have keep (x y : Worker) (he : e x = e y) :=
    (replace_iff x y).mp (by
      intro l r
      unfold accept
      rw [← ok, ← ok]
      simp only [List.map_append, List.map_cons, he])
  exact ⟨fun h => Bool.noConfusion (keep _ _ h).2,
         fun h => Bool.noConfusion (keep _ _ h).2,
         fun h => Bool.noConfusion (keep _ _ h).1⟩

/-- The specified spelling of each status in the JSON workers array. -/
def tag : Worker → String
  | .proof => "proof"
  | .cancelled => "cancelled"
  | .running => "running"
  | .crashed => "crashed"
  | .refuted => "refuted"

/-- Parse one string from the JSON workers array. -/
def parse? : String → Option Code
  | "proof" => some .proof
  | "cancelled" => some .cancelled
  | "running" => some .running
  | "crashed" => some .crashed
  | "refuted" => some .refuted
  | _ => none

theorem parse_tag (w : Worker) : parse? (tag w) = some (encode w) := by
  cases w <;> rfl

/-- Accept a decoded array of strings. An unknown tag blocks success. -/
def decideWorkers (workers : List String) : Bool :=
  match workers.mapM parse? with
  | some cs => accept cs
  | none => false

theorem decideWorkers_correct (ws : List Worker) :
    decideWorkers (ws.map tag) = publish ws := by
  have parse : parse? ∘ tag = fun w => (pure (encode w) : Option Code) :=
    funext parse_tag
  unfold decideWorkers
  rw [List.mapM_map, parse, List.mapM_pure]
  exact correct ws

example : accept [] = false := rfl
example : accept [.cancelled] = false := rfl
example : accept [.proof, .cancelled] = true := rfl
example : accept [.proof, .crashed] = false := rfl
example : decideWorkers ["proof", "cancelled"] = true := by decide
example : decideWorkers ["proof", "crashed"] = false := by decide
example : decideWorkers ["proof", "unknown"] = false := by decide

end Candidate
