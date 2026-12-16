/- A study chooses one admissible action. X includes all facts of the review,
   C includes everything supplied to the chooser, including any later query. -/
namespace Choices

def Supports {X C A : Type} (code : X → C) (ok : X → A → Prop) : Prop :=
  ∃ decide : C → A, ∀ x, ok x (decide (code x))

/-- A single action must work on every input in the fibre.
    A total decoder also needs an arbitrary action for each unused code. -/
theorem common_action {X C A : Type} (code : X → C) (ok : X → A → Prop) :
    Supports code ok ↔ ∀ c, ∃ a, ∀ x, code x = c → ok x a := by
  constructor
  · rintro ⟨d, h⟩ c
    refine ⟨d c, ?_⟩
    intro x e
    subst c
    exact h x
  · intro h
    exact ⟨fun c => Classical.choose (h c),
      fun x => Classical.choose_spec (h (code x)) x rfl⟩

/-- Knowing the whole menu is a different obligation. -/
theorem menu_fixed {X C A : Type} (code : X → C) (ok : X → A → Prop) :
    (∃ menu : C → A → Prop, ∀ x a, menu (code x) a ↔ ok x a) ↔
    ∀ x y, code x = code y → ∀ a, ok x a ↔ ok y a := by
  constructor
  · rintro ⟨menu, f⟩ x y e a
    exact (f x a).symm.trans (e ▸ f y a)
  · intro h
    refine ⟨fun c a => ∃ x, code x = c ∧ ok x a, ?_⟩
    intro x a
    constructor
    · rintro ⟨y, e, hy⟩
      exact (h y x e a).mp hy
    · exact fun hx => ⟨x, rfl, hx⟩

/- A missing obligation leaves the action free. -/
def promised : Option Bool → Bool → Prop
  | none, _ => True
  | some x, y => x = y

def compatible (x y : Option Bool) := ∃ b, promised x b ∧ promised y b

theorem partial_nontransitive :
    compatible (some false) none ∧ compatible none (some true) ∧
    ¬ compatible (some false) (some true) := by
  refine ⟨⟨false, rfl, trivial⟩, ⟨true, trivial, rfl⟩, ?_⟩
  rintro ⟨b, h, k⟩
  have impossible : false = true := Eq.trans h (Eq.symm k)
  cases impossible

/- Label a review by its unique overpriced entry. Either remaining entry is valid. -/
inductive Entry where | one | two | three deriving DecidableEq
open Entry

abbrev eligible (review pick : Entry) : Prop := pick ≠ review

theorem pairwise (i j : Entry) : ∃ a, eligible i a ∧ eligible j a := by
  cases i <;> cases j <;> first
    | exact ⟨one, by decide, by decide⟩
    | exact ⟨two, by decide, by decide⟩
    | exact ⟨three, by decide, by decide⟩

theorem no_constant_pick : ¬ Supports (fun _ : Entry => ()) eligible := by
  rintro ⟨pick, h⟩
  exact h (pick ()) rfl

def isolateOne (i : Entry) : Bool := decide (i = one)
def isolateTwo (i : Entry) : Bool := decide (i = two)

theorem first_split : Supports isolateOne eligible := by
  refine ⟨(fun | true => two | false => one), ?_⟩
  intro i
  cases i <;> decide

theorem second_split : Supports isolateTwo eligible := by
  refine ⟨(fun | true => one | false => two), ?_⟩
  intro i
  cases i <;> decide

/-- Any code coarser than both valid binary codes collapses all three reviews. -/
theorem no_coarsest {C : Type} (code : Entry → C) (h : Supports code eligible) :
    ¬ (∀ other : Entry → Bool, Supports other eligible →
       ∀ i j, other i = other j → code i = code j) := by
  intro coarse
  have all : ∀ i, code i = code three := by
    intro i
    cases i
    · exact coarse isolateTwo second_split one three rfl
    · exact coarse isolateOne first_split two three rfl
    · rfl
  obtain ⟨pick, valid⟩ := h
  have bad := valid (pick (code three))
  rw [all (pick (code three))] at bad
  exact bad rfl

end Choices
