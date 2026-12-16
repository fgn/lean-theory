import TheoryLab.Coverage

/-! A search engine may supply arbitrary positions or a missing key.
Bad evidence makes no claim. The check is relative to the provided keys and
rows. Parsing and generation of those keys need a separate source argument. -/
namespace TheoryLab.Certificate
open Coverage
variable {K : Type} [DecidableEq K]

inductive Evidence (K : Type) where
  | positions (indices : List Nat)
  | absent (key : K)

def matchesAll (rows : Array K) : List K → List Nat → Bool
  | [], [] => true
  | k :: ks, i :: is => decide (rows[i]? = some k) && matchesAll rows ks is
  | _, _ => false

theorem members (rows : Array K) (ks : List K) (indices : List Nat)
    (ok : matchesAll rows ks indices = true) :
    ∀ k ∈ ks, k ∈ rows.toList := by
  induction ks generalizing indices with
  | nil => simp
  | cons k ks ih =>
    cases indices with
    | nil => contradiction
    | cons i is =>
      simp only [matchesAll, Bool.and_eq_true, decide_eq_true_eq] at ok
      intro c hc
      rcases List.mem_cons.mp hc with rfl | rest
      · exact List.mem_of_getElem? (by rw [Array.getElem?_toList, ok.1])
      · exact ih is ok.2 c rest

def check (need : List K) (rows : Array K) : Evidence K → Option Bool
  | .positions indices => if matchesAll rows need indices then some true else none
  | .absent k => if k ∈ need ∧ k ∉ rows.toList then some false else none

theorem sound (need : List K) (rows : Array K) (e : Evidence K) (b : Bool)
    (valid : check need rows e = some b) :
    b = true ↔ Covers (· = ·) need rows.toList := by
  cases e with
  | positions indices =>
    simp [check] at valid
    obtain ⟨ok,rfl⟩ := valid
    exact ⟨fun _ k hk => ⟨k, members _ _ _ ok k hk,rfl⟩,fun _ => rfl⟩
  | absent key =>
    simp [check] at valid
    obtain ⟨⟨present,missing⟩,rfl⟩ := valid
    constructor
    · intro h
      contradiction
    · intro h
      obtain ⟨_,mem,rfl⟩ := h key present
      exact False.elim (missing (by simpa using mem))

theorem at_index (need : List K) (rows : Array K) (e : Evidence K) (b : Bool)
    (valid : check need rows e = some b) (i : Nat) (shape : Prop) :
    (i ≠ 0 ∨ shape ∧ b = true) ↔
      (i ≠ 0 ∨ shape ∧ Covers (· = ·) need rows.toList) := by
  rw [sound need rows e b valid]

theorem malformed :
    check [1,2] #[1,2] (.positions [0,0]) = none ∧
    check [1] #[1] (.positions [1]) = none ∧
    check [1] #[1] (.absent 1) = none ∧
    check [1] #[1] (.positions []) = none := by decide

end TheoryLab.Certificate
