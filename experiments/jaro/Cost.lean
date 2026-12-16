import Std

namespace Jaro.Cost

/-- The window projects to exactly this many reachable positions of
    the long input when the other input is nonempty. -/
def reach (m n w : Nat) := min m (n + w)

theorem projection (i m n w : Nat) (nonempty : 0 < n) :
    i < reach m n w ↔ i < m ∧ ∃ j < n, i ≤ j + w ∧ j ≤ i + w := by
  unfold reach
  constructor
  · intro h
    refine ⟨by omega, min i (n - 1), ?_, ?_, ?_⟩ <;> omega
  · rintro ⟨_, j, _, _, _⟩
    omega

/-- A representation with capacity cap can hold the reachable pattern
    exactly when at least one of the two bounds fits. -/
theorem fits (m n w cap : Nat) :
    reach m n w ≤ cap ↔ m ≤ cap ∨ n + w ≤ cap := by
  unfold reach
  omega

/-- With no shared prefix and eight bytes on the shorter side, the
    reachable part of the long input fits one 64-bit mask through 115. -/
theorem maskBoundary (m : Nat) (longer : 8 ≤ m) :
    reach m 8 (m / 2 - 1) ≤ 64 ↔ m ≤ 115 := by
  unfold reach
  omega

/-- With no shared prefix and 256 bytes on the shorter side, the
    reachable part of the long input stops fitting a 512-entry queue here. -/
theorem queueBoundary (m : Nat) (longer : 256 ≤ m) :
    512 < reach m 256 (m / 2 - 1) ↔ 516 ≤ m := by
  unfold reach
  omega

/-- In a separable cost model, swapping helps exactly when the scan
    work saved covers the additional pattern construction cost. -/
theorem swapPays (scan build : Nat → Nat) (s l : Nat)
    (mono : scan s ≤ scan l) (setup : build s ≤ build l) :
    scan s + build l ≤ scan l + build s ↔ build l - build s ≤ scan l - scan s := by
  omega

/-- Without any monotonicity assumption we can still select the cheaper
    orientation. The chosen cost is symmetric even if the kernel is not. -/
def best (time : Nat → Nat → Nat) (m n : Nat) :=
  min (time m n) (time n m)

theorem symmetric (time : Nat → Nat → Nat) (m n : Nat) :
    best time m n = best time n m := by
  exact Nat.min_comm _ _

end Jaro.Cost
#print axioms Jaro.Cost.projection
#print axioms Jaro.Cost.queueBoundary
#print axioms Jaro.Cost.swapPays
#print axioms Jaro.Cost.symmetric
#print axioms Jaro.Cost.fits
#print axioms Jaro.Cost.maskBoundary
