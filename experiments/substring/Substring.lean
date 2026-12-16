import Std

namespace SubstringStudy
variable {α : Type} {a b : List α} {i j n : Nat}

def Run (a b : List α) (i j n : Nat) : Prop :=
  i + n ≤ a.length ∧ j + n ≤ b.length ∧ ∀ t < n, a[i+t]? = b[j+t]?

def Earlier (p q i j : Nat) : Prop := p < i ∨ (p = i ∧ q < j)

structure Winner (a b : List α) (i j n : Nat) : Prop where
  valid : Run a b i j n
  longest : ∀ p q k, Run a b p q k → k ≤ n
  first : ∀ p q, Run a b p q n → ¬ Earlier p q i j

theorem leftMaximal (w : Winner a b i j n) (hi : 0 < i) (hj : 0 < j) :
    a[i-1]? ≠ b[j-1]? := by
  intro eq
  obtain ⟨ha,hb,h⟩ := w.valid
  have longer : Run a b (i-1) (j-1) (n+1) := by
    refine ⟨by omega, by omega, ?_⟩
    intro t ht
    cases t with
    | zero => exact eq
    | succ k =>
      rw [show i - 1 + k.succ = i + k by omega,
          show j - 1 + k.succ = j + k by omega]
      exact h k (by omega)
  have := w.longest _ _ _ longer
  omega

def Pass (a b : List α) (i j bound : Nat) : Prop :=
  i + bound < a.length ∧ j + bound < b.length ∧
  a[i]? = b[j]? ∧ a[i+bound]? = b[j+bound]? ∧
  (0 < i → 0 < j → a[i-1]? ≠ b[j-1]?)

theorem survives (w : Winner a b i j n) {bound : Nat} (lt : bound < n) :
    Pass a b i j bound := by
  obtain ⟨ha,hb,h⟩ := w.valid
  exact ⟨by omega, by omega, h 0 (by omega), h bound lt, leftMaximal w⟩

theorem blockSurvives (w : Winner a b i j n) (pos : 0 < n)
    {p q old current : Nat} (stale : old ≤ current)
    (seen : current = 0 ∨ (Run a b p q current ∧ Earlier p q i j)) :
    current < n ∧ Pass a b i j old ∧ Pass a b i j current := by
  have lt : current < n := by
    rcases seen with zero | ⟨r,earlier⟩
    · omega
    have le := w.longest _ _ _ r
    have ne : current ≠ n := by
      intro eq
      subst current
      exact w.first _ _ r earlier
    omega
  exact ⟨lt, survives w (by omega), survives w lt⟩

theorem firstOccurrences (w : Winner a b i j n) :
    (∀ p, Run a a p i n → i ≤ p) ∧ (∀ q, Run b a q i n → j ≤ q) := by
  obtain ⟨ha,hb,h⟩ := w.valid
  constructor
  · intro p r
    have other : Run a b p j n :=
      ⟨r.1,hb,fun t ht => (r.2.2 t ht).trans (h t ht)⟩
    exact Nat.le_of_not_gt fun lt => w.first p j other (.inl lt)
  · intro q r
    have other : Run a b i q n :=
      ⟨ha,r.1,fun t ht => (r.2.2 t ht).symm⟩
    exact Nat.le_of_not_gt fun lt => w.first i q other (.inr ⟨rfl,lt⟩)

def Seen (a b : List α) (i j bound : Nat) : Prop :=
  bound = 0 ∨ ∃ p q, Run a b p q bound ∧ Earlier p q i j

def Keep (a b : List α) (bound : Nat → Nat → Nat) (i j : Nat) : Prop :=
  Pass a b i j (bound i j) ∧
  (7 ≤ bound i j → ∀ t, t ≤ 6 → a[i+t]? = b[j+t]?)

theorem retainsWinner (w : Winner a b i j n) (pos : 0 < n)
    (bound : Nat → Nat → Nat) (seen : ∀ p q, Seen a b p q (bound p q)) :
    Keep a b bound i j := by
  obtain ⟨p,q,h⟩ : ∃ p q, bound i j = 0 ∨
      (Run a b p q (bound i j) ∧ Earlier p q i j) := by
    rcases seen i j with zero | ⟨p,q,r,e⟩
    · exact ⟨0,0,.inl zero⟩
    · exact ⟨p,q,.inr ⟨r,e⟩⟩
  have good := blockSurvives w pos (Nat.le_refl (bound i j)) h
  have lt := good.1
  exact ⟨good.2.2, fun _ t _ => w.valid.2.2 t (by omega)⟩

theorem sameAnswer (w : Winner a b i j n) (pos : 0 < n)
    (bound : Nat → Nat → Nat) (seen : ∀ p q, Seen a b p q (bound p q))
    {x y len : Nat} (valid : Run a b x y len)
    (best : ∀ p q k, Keep a b bound p q → Run a b p q k →
      k < len ∨ (k = len ∧ ¬ Earlier p q x y)) :
    (x, y, len) = (i, j, n) := by
  have le := w.longest _ _ _ valid
  rcases best i j n (retainsWinner w pos bound seen) w.valid with lt | ⟨eq,h⟩
  · omega
  subst len
  have alt := w.first _ _ valid
  unfold Earlier at h alt
  have hx : x = i := by omega
  have hy : y = j := by omega
  rw [hx,hy]

theorem lastBlock (j limit width : Nat) (hw : 0 < width)
    (room : width ≤ limit) (start : j < limit) :
    let base := min j (limit - width)
    base + width ≤ limit ∧ j - base < width ∧
    ∀ k, j ≤ k → (k < limit ∧ k < j + width ↔ k - j + (j - base) < width) := by
  dsimp
  refine ⟨by omega, by omega, ?_⟩
  intro k hk
  omega

example : Winner [1,2,1] [2,1,2,2,1] 0 1 2 := by
  constructor
  · refine ⟨by decide, by decide, ?_⟩
    intro k hk
    match k with
    | 0 => rfl
    | 1 => rfl
    | _ + 2 => omega
  · intro p q k h
    obtain ⟨ha,hb,h⟩ := h
    simp only [List.length_cons, List.length_nil] at ha hb
    by_cases small : k ≤ 2
    · exact small
    have z : p = 0 := by omega
    subst p
    have h0 := h 0 (by omega)
    have h2 := h 2 (by omega)
    have cases : q = 0 ∨ q = 1 ∨ q = 2 := by omega
    rcases cases with rfl | rfl | rfl <;> simp at h0 h2
  · intro p q h e
    unfold Earlier at e
    have hp : p = 0 := by omega
    have hq : q = 0 := by omega
    subst p q
    have bad := h.2.2 0 (by decide)
    contradiction

example : Pass [1,2,3] [1,4,3] 0 0 2 ∧ ¬ Run [1,2,3] [1,4,3] 0 0 3 := by
  constructor
  · exact ⟨by decide, by decide, rfl, rfl, by omega⟩
  · intro r
    have bad := r.2.2 1 (by decide)
    contradiction

end SubstringStudy
