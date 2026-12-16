/- One unit of time throughout each comparison. Costs and savings are exact. -/
namespace Decision

/-- The incumbent and the challenger share the same historical outlay. -/
def worthSwitching (paid remaining uses saving : Nat) : Prop :=
  paid + remaining < paid + uses * saving

theorem prospectiveThreshold (paid remaining uses saving : Nat) (positive : 0 < saving) :
    worthSwitching paid remaining uses saving ↔ remaining / saving + 1 ≤ uses := by
  unfold worthSwitching
  rw [Nat.add_lt_add_iff_left, ← Nat.div_lt_iff_lt_mul positive, Nat.lt_iff_add_one_le]

/-- Aggregating paid and remaining effort hides a distinction needed for adoption. -/
theorem aggregateInsufficient :
    ¬ ∃ choose : Nat → Nat → Nat → Prop, ∀ paid remaining uses saving : Nat,
      choose (paid + remaining) uses saving ↔ worthSwitching paid remaining uses saving := by
  rintro ⟨choose, correct⟩
  have yes : choose 108 3 4 := (correct 100 8 3 4).mpr (by unfold worthSwitching; decide)
  have no : ¬ worthSwitching 0 108 3 4 := by unfold worthSwitching; decide
  exact no ((correct 0 108 3 4).mp yes)

/-- Stop on the first failure. The truth values are fixed in either order. -/
def runBoth (first second : Bool) : Bool := if first then second else false

theorem sameDecision (a b : Bool) : runBoth a b = runBoth b a := by
  cases a <;> cases b <;> rfl

/-- Each case pays for the first check. Only first-check passes pay for the second. -/
def spend (first second passes failures : Nat) : Nat :=
  (passes + failures) * first + passes * second

/-- Both orders are legal and the counts refer to the same workload. -/
theorem cheaperOrder (a b pa fa pb fb : Nat) (total : pa + fa = pb + fb) :
    spend a b pa fa ≤ spend b a pb fb ↔ fb * a ≤ fa * b := by
  have lhs : spend a b pa fa = (pb * a + pa * b) + fb * a := by
    unfold spend
    rw [total, Nat.add_mul]
    ac_rfl
  have rhs : spend b a pb fb = (pb * a + pa * b) + fa * b := by
    unfold spend
    rw [← total, Nat.add_mul]
    ac_rfl
  rw [lhs, rhs, Nat.add_le_add_iff_left]

theorem reversal : spend 75 60 1 1 < 240 ∧ 240 < spend 60 75 2 0 := by decide

abbrev Workload := List (Bool × Bool)

/-- A missing B observation has no truth value in the log. -/
def logA (rows : Workload) : List (Bool × Option Bool) :=
  rows.map fun (a, b) => (a, if a then some b else none)

def costA (rows : Workload) : Nat :=
  (rows.map fun (a, _) => 60 + if a then 75 else 0).sum

def costB (rows : Workload) : Nat :=
  (rows.map fun (_, b) => 75 + if b then 60 else 0).sum

/-- Two completions agree on every observed outcome and strictly prefer opposite orders. -/
theorem logInsufficient :
    ¬ ∃ chooseA : List (Bool × Option Bool) → Prop, ∀ rows : Workload,
      chooseA (logA rows) ↔ costA rows ≤ costB rows := by
  rintro ⟨chooseA, correct⟩
  let x : Workload := [(true,true), (true,false), (false,true)]
  let y : Workload := [(true,true), (true,false), (false,false)]
  have yes : chooseA (logA x) := (correct x).mpr (by decide +revert)
  have no : ¬ costA y ≤ costB y := by decide +revert
  exact no ((correct y).mp yes)

end Decision
