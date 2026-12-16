import Std

namespace JaroBand

/-- A row of the conceptual equality window, before the used mask. -/
def eligible (w i j : Nat) : Prop := i ≤ j + w ∧ j ≤ i + w

def advance (w i : Nat) (bits : Nat → Prop) : Nat → Prop
  | 0 => i < w
  | j + 1 => bits j

theorem advance_exact (w i : Nat) :
    advance w i (eligible w i) = eligible w (i + 1) := by
  funext j
  apply propext
  cases j <;> simp only [advance, eligible] <;> omega

/-- At each row, use the same choice operation with the current
    availability state. Only the window is supplied by the recurrence. -/
def rolling {S : Type} (step : S → Nat → (Nat → Prop) → S)
    (w : Nat) : Nat → Nat → S → (Nat → Prop) → S
  | 0, _, s, _ => s
  | k + 1, i, s, mask =>
    rolling step w k (i + 1) (step s i mask) (advance w i mask)

def direct {S : Type} (step : S → Nat → (Nat → Prop) → S)
    (w : Nat) : Nat → Nat → S → S
  | 0, _, s => s
  | k + 1, i, s => direct step w k (i + 1) (step s i (eligible w i))

theorem rolling_exact {S : Type} (step : S → Nat → (Nat → Prop) → S)
    (w k i : Nat) (s : S) :
    rolling step w k i s (eligible w i) = direct step w k i s := by
  induction k generalizing i s with
  | zero => rfl
  | succ k ih => simp only [rolling, direct, advance_exact, ih]

theorem four_rows {S : Type} (step : S → Nat → (Nat → Prop) → S)
    (w i : Nat) (s : S) :
    rolling step w 4 i s (eligible w i) = direct step w 4 i s :=
  rolling_exact step w 4 i s

example : ¬ eligible 1 2 0 ∧ eligible 1 2 1 := by unfold eligible; omega

#print axioms rolling_exact
end JaroBand
