import Std

/-! What can a representation forget? Observers may have different answer types.
    Minimality orders reachable encodings by the distinctions they retain. -/
namespace TheoryLab

structure Family (X I : Type) where
  Answer : I → Type
  ask : (i : I) → X → Answer i

namespace Family
variable {X I J R A : Type} (o : Family X I) (p : Family X J)

def Same (x y : X) : Prop := ∀ i, o.ask i x = o.ask i y

def Adequate (encode : X → R) : Prop :=
  ∀ x y, encode x = encode y → o.Same x y

def Minimal (encode : X → R) : Prop :=
  ∀ x y, encode x = encode y ↔ o.Same x y

def relation : Setoid X where
  r := o.Same
  iseqv := ⟨fun _ _ => rfl, fun h i => (h i).symm, fun h k i => (h i).trans (k i)⟩

abbrev Summary := Quotient o.relation

def compress (x : X) : o.Summary := Quotient.mk o.relation x

theorem canonical : o.Minimal o.compress :=
  fun _ _ => ⟨Quotient.exact, Quotient.sound (s := o.relation)⟩

def observe (i : I) : o.Summary → o.Answer i :=
  Quotient.lift (o.ask i) (fun _ _ h => h i)

theorem observe_compress (i : I) (x : X) :
    o.observe i (o.compress x) = o.ask i x := rfl

/-- Only reachable codes need decoders, even when X or an answer type is empty. -/
abbrev Image (f : X → R) := {r : R // ∃ x, f x = r}

def code (f : X → R) (x : X) : Image f := ⟨f x, x, rfl⟩

theorem factor (f : X → R) :
    o.Adequate f ↔ ∃ d : Image f → o.Summary, ∀ x, d (code f x) = o.compress x := by
  constructor
  · intro h
    refine ⟨fun r => o.compress (Classical.choose r.property), fun x => ?_⟩
    exact (o.canonical _ _).mpr (h _ _ (Classical.choose_spec (code f x).property))
  · rintro ⟨d, hd⟩ x y eq
    apply (o.canonical x y).mp
    rw [← hd, ← hd]
    exact congrArg d (Subtype.ext eq)

theorem factor_unique (f : X → R) (d e : Image f → o.Summary)
    (hd : ∀ x, d (code f x) = o.compress x) (he : ∀ x, e (code f x) = o.compress x) :
    d = e := by
  funext r
  rcases r with ⟨_, x, rfl⟩
  exact (hd x).trans (he x).symm

def plus : Family X (Sum I J) where
  Answer := Sum.elim o.Answer p.Answer
  ask
    | .inl i => o.ask i
    | .inr j => p.ask j

theorem same_plus (x y : X) :
    (o.plus p).Same x y ↔ o.Same x y ∧ p.Same x y := by
  constructor
  · exact fun h => ⟨fun i => h (.inl i), fun j => h (.inr j)⟩
  · rintro ⟨h, k⟩ (i | j)
    · exact h i
    · exact k j

/-- Unchanged encodings survive an extension exactly when every old collision
    remains invisible to every new observer. -/
theorem reuse_iff (f : X → R) (h : o.Minimal f) :
    (o.plus p).Adequate f ↔ ∀ x y, o.Same x y → p.Same x y := by
  constructor
  · exact fun a x y e => ((o.same_plus p x y).mp (a x y ((h x y).mpr e))).2
  · intro a x y e
    have old := (h x y).mp e
    exact (o.same_plus p x y).mpr ⟨old, a x y old⟩

def forget : (o.plus p).Summary → o.Summary :=
  Quotient.lift o.compress (fun x y h =>
    (o.canonical x y).mpr (((o.same_plus p x y).mp h).1))

theorem forget_compress (x : X) :
    o.forget p ((o.plus p).compress x) = o.compress x := rfl

theorem strict (x y : X) (old : o.Same x y) (new : ¬ p.Same x y) :
    o.compress x = o.compress y ∧ (o.plus p).compress x ≠ (o.plus p).compress y :=
  ⟨(o.canonical x y).mpr old, fun eq =>
    new (((o.same_plus p x y).mp (((o.plus p).canonical x y).mp eq)).2)⟩

/-- A summary for a live system has to tolerate *future* inputs as well. -/
def future (step : X → A → X) : Family X (List A × I) where
  Answer k := o.Answer k.2
  ask k x := o.ask k.2 (k.1.foldl step x)

def Stable (step : X → A → X) (f : X → R) : Prop :=
  ∀ x y, f x = f y → ∀ a, f (step x a) = f (step y a)

theorem future_stable (step : X → A → X) : Stable step (o.future step).compress := by
  intro x y e a
  apply ((o.future step).canonical _ _).mpr
  rintro ⟨as, i⟩
  exact ((o.future step).canonical _ _).mp e (a :: as, i)

theorem future_least (step : X → A → X) (f : X → R)
    (now : o.Adequate f) (closed : Stable step f) : (o.future step).Adequate f := by
  rintro x y e ⟨as, i⟩
  change o.ask i (as.foldl step x) = o.ask i (as.foldl step y)
  induction as generalizing x y with
  | nil => exact now x y e i
  | cons a as ih => exact ih _ _ (closed x y e a)

theorem future_iff (step : X → A → X) :
    (o.future step).Adequate o.compress ↔ Stable step o.compress := by
  constructor
  · intro h x y e a
    apply (o.canonical _ _).mpr
    exact fun i => h x y e ([a], i)
  · exact o.future_least step o.compress (fun x y => (o.canonical x y).mp)

/-- The update operation on the future quotient does not need a raw representative. -/
def advance (step : X → A → X) (a : A) :
    (o.future step).Summary → (o.future step).Summary :=
  Quotient.lift (fun x => (o.future step).compress (step x a))
    (fun x y h => o.future_stable step x y (((o.future step).canonical _ _).mpr h) a)

theorem advance_compress (step : X → A → X) (a : A) (x : X) :
    o.advance step a ((o.future step).compress x) = (o.future step).compress (step x a) := rfl

end Family
end TheoryLab
