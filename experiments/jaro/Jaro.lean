import Std

namespace Jaro

/-- Positions for one symbol. The window includes both endpoints. -/
def greedy : Nat → List Nat → List Nat → List (Nat × Nat)
  | _, [], _ => []
  | _, _, [] => []
  | w, a :: as, b :: bs =>
    if a + w < b then greedy w as (b :: bs)
    else if b + w < a then greedy w (a :: as) bs
    else (a, b) :: greedy w as bs
termination_by _ xs ys => xs.length + ys.length

def flip (p : Nat × Nat) : Nat × Nat := (p.2, p.1)

/-- Swapping the two streams preserves exactly the selected pairs. This
    stronger result does not require sortedness. -/
theorem swap (w : Nat) (xs ys : List Nat) :
    greedy w ys xs = (greedy w xs ys).map flip := by
  fun_induction greedy w xs ys with
  | case1 w ys => cases ys <;> simp [greedy]
  | case2 w a as => simp [greedy]
  | case3 w a as b bs h ih =>
    have hn : ¬ b + w < a := by omega
    simp [greedy, h, hn, ih]
  | case4 w a as b bs h h' ih =>
    simp [greedy, h', ih]
  | case5 w a as b bs h h' ih =>
    simp [greedy, h, h', ih, flip]

/-- Every selected pair satisfies the symmetric inclusive window. -/
theorem sound (w : Nat) (xs ys : List Nat) :
    ∀ p ∈ greedy w xs ys, p.1 ≤ p.2 + w ∧ p.2 ≤ p.1 + w := by
  fun_induction greedy w xs ys with
  | case1 w ys => cases ys <;> simp
  | case2 w a as => simp
  | case3 w a as b bs h ih => simpa [greedy, h] using ih
  | case4 w a as b bs h h' ih => simpa [greedy, h, h'] using ih
  | case5 w a as b bs h h' ih =>
    simp only [List.mem_cons]
    intro p hp
    rcases hp with rfl | hp
    · constructor <;> omega
    · exact ih p hp

/-- Sorted right positions make a dropped left head permanently unusable. -/
theorem skip_left_unmatchable (w a b : Nat) (bs : List Nat)
    (ordered : ∀ y ∈ b :: bs, b ≤ y) (early : a + w < b) :
    ∀ y ∈ b :: bs, ¬ (a ≤ y + w ∧ y ≤ a + w) := by
  intro y hy hadmissible
  have := ordered y hy
  omega

/-- Sorted left positions make a dropped right head permanently unusable. -/
theorem skip_right_unmatchable (w a b : Nat) (as : List Nat)
    (ordered : ∀ x ∈ a :: as, a ≤ x) (early : b + w < a) :
    ∀ x ∈ a :: as, ¬ (x ≤ b + w ∧ b ≤ x + w) := by
  intro x hx hadmissible
  have := ordered x hx
  omega

/-- When both heads fit, a first-admissible scan chooses the right head. -/
theorem first_admissible_head (w a b : Nat) (bs : List Nat)
    (h₁ : a ≤ b + w) (h₂ : b ≤ a + w) :
    (b :: bs).find? (fun y => decide (a ≤ y + w ∧ y ≤ a + w)) = some b := by
  simp [List.find?, h₁, h₂]

/-- This file proves the per-symbol two-list matcher. Connecting it to a
    whole-string implementation requires proving that its position streams
    are sorted, exhaustive, and disjoint by symbol. The local scan lemmas
    justify each skip, but no whole-program refinement is asserted here. -/
theorem pair_head (w a b : Nat) (as bs : List Nat)
    (h₁ : a ≤ b + w) (h₂ : b ≤ a + w) :
    greedy w (a :: as) (b :: bs) = (a, b) :: greedy w as bs := by
  have hn₁ : ¬ a + w < b := by omega
  have hn₂ : ¬ b + w < a := by omega
  simp [greedy, hn₁, hn₂]

/-- A position beyond the other input's length plus search cannot pair
    with any valid zero-based position of that input. -/
theorem past_length_cannot_participate (w n a b : Nat)
    (ha : n + w ≤ a) (hb : b < n) : ¬ (a ≤ b + w ∧ b ≤ a + w) := by
  omega

theorem selected_not_past_length (w n : Nat) (xs ys : List Nat)
    (p : Nat × Nat) (hp : p ∈ greedy w xs ys) (hb : p.2 < n) :
    p.1 < n + w := by
  have hs := sound w xs ys p hp
  omega

example : greedy 1 [0, 3, 5] [1, 2, 6] = [(0, 1), (3, 2), (5, 6)] := by simp [greedy]
example : greedy 1 [1, 2, 6] [0, 3, 5] = [(1, 0), (2, 3), (6, 5)] := by simp [greedy]

#print axioms swap
#print axioms sound
end Jaro
#print axioms Jaro.selected_not_past_length
