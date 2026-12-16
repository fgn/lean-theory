import Std

/-! Reverse a finite incidence query. The specification makes no promise that
    computing reverse neighbours is cheap. The implementation must provide
    a sound AND complete enumerator, or stay with the source search. -/
namespace TheoryLab.Coverage
variable {K R : Type} (hit : K → R → Prop) (keys : R → List K)

def Covers (need : List K) (rows : List R) : Prop :=
  ∀ k ∈ need, ∃ r ∈ rows, hit k r

def IndexLaw : Prop := ∀ r k, k ∈ keys r ↔ hit k r

theorem inverse (law : IndexLaw hit keys) (need : List K) (rows : List R) :
    Covers hit need rows ↔ ∀ k ∈ need, k ∈ rows.flatMap keys := by
  unfold IndexLaw at law
  simp only [Covers, List.mem_flatMap, law]

theorem join (law : IndexLaw hit keys) (need : List K) (left right : List R) :
    Covers hit need (left ++ right) ↔
      ∀ k ∈ need, k ∈ left.flatMap keys ∨ k ∈ right.flatMap keys := by
  rw [inverse hit keys law]
  simp only [List.flatMap_append, List.mem_append]

/-- A progressive implementation subtracts witnessed obligations. -/
def removeHits [DecidableEq K] (need : List K) (row : R) : List K :=
  need.filter (fun k => !(keys row).contains k)

theorem missing [DecidableEq K] (law : IndexLaw hit keys)
    (need : List K) (rows : List R) (k : K) :
    k ∈ rows.foldl (removeHits keys) need ↔ k ∈ need ∧ ¬ ∃ r ∈ rows, hit k r := by
  induction rows generalizing need with
  | nil => simp
  | cons r rs ih =>
    rw [List.foldl_cons, ih]
    simp [removeHits, law r k, and_assoc]

theorem complete [DecidableEq K] (law : IndexLaw hit keys)
    (need : List K) (rows : List R) :
    rows.foldl (removeHits keys) need = [] ↔ Covers hit need rows := by
  classical
  constructor
  · intro h k hk
    by_cases ok : ∃ r ∈ rows, hit k r
    · exact ok
    · have m := (missing hit keys law need rows k).mpr ⟨hk, ok⟩
      rw [h] at m
      contradiction
  · intro h
    cases e : rows.foldl (removeHits keys) need with
    | nil => rfl
    | cons k ks =>
      have m := (missing hit keys law need rows k).mp (by rw [e]; simp)
      exact False.elim (m.2 (h k m.1))

theorem equality_keys : IndexLaw (fun k r : K => k = r) (fun r => [r]) := by
  intro r k
  simp

/-- A coverage-preserving map cannot, in general, replace a replay trace. -/
theorem order_lost :
    (∀ need, Covers (· = ·) need [1,2] ↔ Covers (· = ·) need [2,1]) ∧
    ([1,2] : List Nat).head? ≠ [2,1].head? := by
  constructor
  · intro need
    simp [Covers, or_comm]
  · decide

end TheoryLab.Coverage
