import TheoryLab.Publication

/-!
One permanent proof and n additional registered workers, running or
acknowledged. A future batch names workers to acknowledge. Acknowledging a
worker already acknowledged is harmless in the retry protocol, disallowed
in the exactly-once protocol. No access to a second copy of the input.
-/
namespace TheoryLab.Updates
open Publication Worker

abbrev Mask (n : Nat) := Fin n → Bool

variable {n : Nat} {R : Type}

def covers (x y : Mask n) : Prop := ∀ i, x i = true → y i = true

def remaining (x batch : Mask n) : Mask n := fun i => x i && !batch i

def after (x batch : Mask n) : List Worker :=
  proof :: (List.finRange n).map (fun i => if remaining x batch i then running else cancelled)

theorem bridge (x batch : Mask n) : publish (after x batch) = true ↔ covers x batch := by
  simp [publish, after, List.all_eq_true, acceptable, remaining, covers]
  constructor
  · intro h i a
    specialize h i
    cases b : batch i <;> simp [a, b] at *
  · intro h i
    specialize h i
    cases a : x i <;> cases b : batch i <;> simp [a, b] at *

/-- Count the outstanding acknowledgements. -/
def count (x : Mask n) : Fin (n+1) :=
  ⟨(List.finRange n).countP x, Nat.lt_succ_of_le (by simpa using
    (List.countP_le_length (l := List.finRange n) (p := x)))⟩

theorem difference (x b : Mask n) (h : covers b x) :
    (count (remaining x b)).val + (count b).val = (count x).val := by
  unfold count
  change List.countP _ _ + List.countP _ _ = List.countP _ _
  induction List.finRange n with
  | nil => simp
  | cons i l ih =>
    simp only [List.countP_cons]
    specialize h i
    cases a : x i <;> cases c : b i <;> simp [remaining, a, c] at h ⊢ <;> omega

theorem cleared (x b : Mask n) : (count (remaining x b)).val = 0 ↔ covers x b := by
  simp [count, List.countP_eq_zero, remaining, covers]

/-- Every legal batch consists of distinct still-outstanding workers. -/
def Exact (f : Mask n → R) : Prop :=
  ∃ read : R → Mask n → Prop, ∀ x b, covers b x → (read (f x) b ↔ covers x b)

theorem counter_suffices : Exact (@count n) := by
  refine ⟨fun c b => c = count b, ?_⟩
  intro x b h
  have eq := difference x b h
  rw [← cleared]
  simp only [Fin.ext_iff]
  omega

def first (k : Fin (n+1)) : Mask n := fun i => decide (i.val < k.val)

theorem first_iff (k j : Fin (n+1)) : covers (first k) (first j) ↔ k ≤ j := by
  simp [covers, first]
  constructor
  · intro h
    by_cases bad : k ≤ j
    · exact bad
    have := h ⟨j.val, by omega⟩ (by simp; omega)
    simp at this
  · intro h i hi
    omega

/-- n+1 different states are forced even when invalid batches never occur. -/
theorem reliable_lower (f : Mask n → R) (h : Exact f) : Function.Injective (f ∘ first) := by
  obtain ⟨r, hr⟩ := h
  have lower : ∀ i j : Fin (n+1), i ≤ j → f (first i) = f (first j) → j ≤ i := by
    intro i j ij e
    have a := (first_iff i i).mpr (by omega)
    have ans := (hr _ _ a).mpr a
    rw [e] at ans
    exact (first_iff j i).mp ((hr _ _ ((first_iff _ _).mpr ij)).mp ans)
  intro k j eq
  by_cases a : k ≤ j
  · have := lower k j a eq
    omega
  · have := lower j k (by omega) eq.symm
    omega

/-- With retries, all masks are legal future batches. -/
def retry (n : Nat) : Family (Mask n) (Mask n) where
  Answer _ := Prop
  ask b x := covers x b

theorem retry_minimal : (retry n).Minimal id := by
  intro x y
  constructor
  · intro h
    change x = y at h
    rw [h]
    exact fun _ => rfl
  · intro h
    have a : covers x y := (h y).mpr (fun _ z => z)
    have b : covers y x := (h x).mp (fun _ z => z)
    funext i
    specialize a i
    specialize b i
    cases s : x i <;> cases t : y i <;> simp [s, t] at *

theorem retry_lower (f : Mask n → R) (h : (retry n).Adequate f) : Function.Injective f :=
  fun x y e => (retry_minimal x y).mpr (h x y e)

theorem retry_defeats_count : ¬ (retry 2).Adequate count := by
  intro h
  have eq := retry_lower count h (a₁ := fun i => i == 0) (a₂ := fun i => i == 1) (by decide)
  have := congrFun eq 0
  contradiction

end TheoryLab.Updates
