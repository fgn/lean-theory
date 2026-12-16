import QueryPlan

namespace FreshClient
open FiniteQuery

abbrev R := Nat × Nat

def cold : List (Test R Nat String) :=
  [⟨Prod.fst, .ok 4⟩, ⟨Prod.snd, .error "not bound"⟩]

theorem hidden : planned ([(1, 0), (3, 5)] : List R).any cold = ⟨.miss, 1⟩ := by
  rw [preserves]
  rfl

theorem reached : planned ([(4, 0), (3, 5)] : List R).any cold =
    ⟨.fault "not bound", 2⟩ := by
  rw [preserves]
  rfl

theorem vacuous : planned ([] : List R).any cold = empty := by
  rw [preserves]
  rfl

theorem zero_on_rows : scan [(1, 2)] ([] : List (Test R Nat String)) = ⟨.hit, 0⟩ := rfl
theorem zero_on_empty : scan [] ([] : List (Test R Nat String)) = empty := rfl

theorem correlated :
    ((1, 5) : R) ∉ ([(1, 4), (2, 5)] : List R).map id ∧
    1 ∈ ([(1, 4), (2, 5)] : List R).map Prod.fst ∧
    5 ∈ ([(1, 4), (2, 5)] : List R).map Prod.snd := by decide

theorem position :
    ([1, 1, 2] : List Nat).eraseDups = [1, 2, 2].eraseDups ∧
    ([1, 1, 2] : List Nat)[1]? ≠ [1, 2, 2][1]? := by decide

def partialCell (r : R) : Obs String :=
  if r.1 ≠ 1 then ⟨.miss, 1⟩
  else if r.2 = 0 then ⟨.fault "field", 1⟩ else ⟨.hit, 2⟩

theorem order_matters :
    ordered partialCell [(1, 1), (1, 0)] = ⟨.hit, 2⟩ ∧
    ordered partialCell [(1, 0), (1, 1)] = ⟨.fault "field", 1⟩ := by decide

theorem surviving_witness :
    ordered partialCell [(0, 0), (1, 1)] = ⟨.hit, 2⟩ ∧
    ordered partialCell [(1, 0), (1, 1)] = ⟨.fault "field", 1⟩ := by decide

def depends (x : Nat) : Test Nat Nat String := ⟨id, .ok x⟩

theorem changed_binding :
    scan [2] [depends 2] = ⟨.hit, 1⟩ ∧ scan [2] [depends 3] = ⟨.miss, 1⟩ := by decide

/-- Hoisting a row-dependent right side from the first row is unsound. -/
theorem capture :
    ([1, 2] : List Nat).any (fun n => decide (n = 2 * n - 2)) = true ∧
    ([1, 2] : List Nat).any (fun n => decide (n = 2 * 1 - 2)) = false := by decide

theorem pruned (rs : List R) :
    ordered (fun r : R => if decide (r.1 = 1) then partialCell r else empty) rs =
      ordered partialCell (rs.filter (fun r => decide (r.1 = 1))) :=
  prune (fun r => decide (r.1 = 1)) partialCell rs

end FreshClient
