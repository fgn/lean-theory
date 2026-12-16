import TheoryLab.Delivery

/-!
The admission relation is a contract on a transcript. It must come from an
independent account of the writer, transport and supervisor. A local Boolean
called "sealed" cannot by itself enforce that contract.
-/
namespace TheoryLab.Commit
open Delivery Publication

variable {X E : Type}

def Durable (step : X → E → X) (allowed : X → List E → Prop)
    (ok : X → Prop) (x : X) : Prop :=
  ∀ es, allowed x es → ok (es.foldl step x)

/-- A permission with any possible irreversible effect is bounded above
    by the predicate obtained by testing all admissible continuations. -/
theorem greatest (step : X → E → X) (allowed : X → List E → Prop)
    (ok release : X → Prop) :
    (∀ x, release x → Durable step allowed ok x) ↔
      (∀ x es, release x → allowed x es → ok (es.foldl step x)) :=
  ⟨fun h x es hx he => h x hx es he, fun h x hx es he => h x es hx he⟩

theorem present (step : X → E → X) (allowed : X → List E → Prop)
    (ok : X → Prop) (x : X) (nil : allowed x []) (h : Durable step allowed ok x) :
    ok x := h [] nil

theorem stable (step : X → E → X) (allowed : X → List E → Prop)
    (ok : X → Prop) (x : X) (pre : List E)
    (h : Durable step allowed ok x)
    (law : ∀ tail, allowed (pre.foldl step x) tail → allowed x (pre ++ tail)) :
    Durable step allowed ok (pre.foldl step x) := by
  intro es he
  simpa only [List.foldl_append] using h (pre ++ es) (law es he)

def slotOK (s : Facts) : Prop := snapshot s = View.proof

theorem open_impossible (allowed : Facts → List Event → Prop) (x : Facts)
    (late : allowed x [.crashed]) : ¬ Durable ingest allowed slotOK x := by
  intro h
  have bad := h [.crashed] late
  simp [slotOK, snapshot, ingest] at bad

/-- A stronger policy forbidding *all* late events is unnecessary here. -/
def closedAgainstVeto (_ : Facts) (es : List Event) : Prop :=
  .crashed ∉ es ∧ .refuted ∉ es

theorem proof_kept (s : Facts) (e : Event) (hs : slotOK s)
    (hc : e ≠ .crashed) (hr : e ≠ .refuted) : slotOK (ingest s e) := by
  have eq : summarize s = .proof := by
    have readOK : Delivery.read (summarize s) = View.proof := (agrees s).trans hs
    cases h : summarize s <;> simp [h, Delivery.read] at readOK <;> rfl
  unfold slotOK
  rw [← agrees, step, eq]
  cases e <;> first | rfl | contradiction

theorem sealed_iff (s : Facts) : Durable ingest closedAgainstVeto slotOK s ↔ slotOK s := by
  constructor
  · exact present _ _ _ _ (by simp [closedAgainstVeto])
  · intro hs es
    induction es generalizing s with
    | nil => exact fun _ => hs
    | cons e es ih =>
      intro he
      simp only [closedAgainstVeto, List.mem_cons, not_or] at he
      exact ih _ (proof_kept s e hs (Ne.symm he.1.1) (Ne.symm he.2.1)) ⟨he.1.2,he.2.2⟩

/-- A different client can retain checked mathematical evidence forever. -/
theorem evidence_only (s : Facts) (proof : s.validated = true) :
    Durable ingest (fun _ _ => True) (fun u => u.validated = true) s := by
  intro es _
  induction es generalizing s with
  | nil => exact proof
  | cons e es ih =>
    apply ih
    cases e <;> first | exact proof | rfl

theorem separating : ∃ s : Facts, slotOK s ∧
    Durable ingest (fun _ _ => True) (fun u => u.validated = true) s ∧
    ¬ Durable ingest (fun _ _ => True) slotOK s :=
  ⟨{returned := true, validated := true}, rfl, evidence_only _ rfl, open_impossible _ _ trivial⟩

end TheoryLab.Commit
