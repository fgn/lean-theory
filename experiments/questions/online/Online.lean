import Std

/-! Exact memory for online publication with authenticated, at-most-once reports. -/

namespace Online

inductive Outcome where
  | proof | cancelled | crashed | refuted
  deriving DecidableEq, Repr

abbrev Report := Nat × Outcome

def isProof (r : Report) : Bool := r.2 == .proof

def clears (r : Report) : Bool := r.2 == .proof || r.2 == .cancelled

/-- Each roster member starts running. The input source guarantees these conditions. -/
def Legal (n : Nat) (xs : List Report) : Prop :=
  (xs.map Prod.fst).Nodup ∧ ∀ i ∈ xs.map Prod.fst, i < n

/-- Publication requires a proof, no missing reports and no crash or refutation. -/
def Publishes (n : Nat) (xs : List Report) : Prop :=
  xs.any isProof = true ∧ xs.length = n ∧ xs.all clears = true

structure Machine (S : Type) where
  initial : S
  step : S → Report → S
  answer : S → Bool

def Machine.run {S : Type} (m : Machine S) (xs : List Report) : S :=
  xs.foldl m.step m.initial

def Correct {S : Type} (n : Nat) (m : Machine S) : Prop :=
  ∀ xs, Legal n xs → (m.answer (m.run xs) = true ↔ Publishes n xs)

private theorem length_bound (xs ys : List Nat) (hd : xs.Nodup)
    (hs : ∀ i ∈ xs, i ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hne, ht⟩ := List.nodup_cons.mp hd
    have hx := hs x (by simp)
    have h := ih (ys.erase x) ht (by
      intro i hi
      have hix : i ≠ x := fun e => hne (e ▸ hi)
      exact (List.mem_erase_of_ne hix).mpr (hs i (by simp [hi])))
    rw [List.length_erase_of_mem hx] at h
    have hpos : 0 < ys.length := List.length_pos_iff.mpr (by
      rintro rfl
      simp at hx)
    simp only [List.length_cons]
    omega

theorem Legal.length_le {n : Nat} {xs : List Report} (h : Legal n xs) :
    xs.length ≤ n := by
  simpa using length_bound (xs.map Prod.fst) (List.range n) h.1
    (fun i hi => List.mem_range.mpr (h.2 i hi))

/-! ## Construction -/

abbrev Memory (n : Nat) := Bool × Fin n

def decrement {n : Nat} (hn : 0 < n) (r : Fin n) : Fin n :=
  ⟨if r.val = 0 then n - 1 else r.val - 1, by split <;> omega⟩

def packed {n : Nat} (hn : 0 < n) : Machine (Memory n) where
  initial := (false, ⟨0, hn⟩)
  step s r := (s.1 || isProof r, if clears r then decrement hn s.2 else s.2)
  answer s := s.1 && (s.2.val == 0)

/-- Missing reports, crashes and refutations each leave one blocker. -/
def blockers (n : Nat) (xs : List Report) : Nat := n - xs.countP clears

private theorem residue_step {n b : Nat} (hn : 0 < n) (hb : 0 < b) (hle : b ≤ n)
    (r : Fin n) (hr : r.val = b % n) :
    (decrement hn r).val = (b - 1) % n := by
  simp only [decrement, hr, Nat.mod_eq_of_lt (show b - 1 < n by omega)]
  by_cases h : b = n
  · simp [h]
  · rw [Nat.mod_eq_of_lt (show b < n by omega)]
    split <;> omega

theorem packed_invariant {n : Nat} (hn : 0 < n) (xs : List Report)
    (hlen : xs.length ≤ n) :
    ((packed hn).run xs).1 = xs.any isProof ∧
    ((packed hn).run xs).2.val = blockers n xs % n := by
  -- Induct from the end of the stream to expose the most recent report.
  generalize he : xs.reverse = ys
  have he' : xs = ys.reverse := by simp [← he]
  clear he
  subst xs
  induction ys with
  | nil => simp [Machine.run, packed, blockers]
  | cons r ys ih =>
    rw [List.reverse_cons] at hlen ⊢
    simp only [List.length_append, List.length_cons, List.length_nil] at hlen
    obtain ⟨flag, res⟩ := ih (by omega)
    have step : (packed hn).run (ys.reverse ++ [r]) =
        (packed hn).step ((packed hn).run ys.reverse) r := by
      simp [Machine.run, List.foldl_append]
    rw [step]
    constructor
    · change (((packed hn).run ys.reverse).1 || isProof r) = _
      simp [flag]
    · change (if clears r then decrement hn _ else _ : Fin n).val = _
      by_cases good : clears r = true
      · rw [ite_eq_left good]
        have hcnt : ys.reverse.countP clears ≤ ys.reverse.length := List.countP_le_length
        have hpos : 0 < blockers n ys.reverse := by
          unfold blockers
          omega
        rw [residue_step hn hpos (Nat.sub_le _ _) _ res]
        simp only [blockers, List.countP_append, List.countP_singleton, good, ite_true,
          Nat.sub_sub]
      · rw [ite_eq_right good, res]
        simp [blockers, good]

theorem packed_correct {n : Nat} (hn : 0 < n) : Correct n (packed hn) := by
  intro xs hlegal
  have hlen := hlegal.length_le
  obtain ⟨flag, res⟩ := packed_invariant hn xs hlen
  change (((packed hn).run xs).1 && (((packed hn).run xs).2.val == 0)) = true ↔ _
  rw [Bool.and_eq_true, flag, res, beq_iff_eq]
  unfold Publishes
  apply and_congr_right
  intro hp
  obtain ⟨r, hr, hproof⟩ := List.any_eq_true.mp hp
  have hpos : 0 < xs.countP clears :=
    List.countP_pos_iff.mpr ⟨r, hr, by simp [clears, show r.2 == .proof from hproof]⟩
  have hcnt : xs.countP clears ≤ xs.length := List.countP_le_length
  -- A proof has discharged at least one obligation, so zero cannot stand for n.
  have hsmall : blockers n xs < n := by
    unfold blockers
    omega
  rw [Nat.mod_eq_of_lt hsmall,
    List.all_eq_true, ← List.countP_eq_length]
  unfold blockers
  omega

/-! ## Pairwise distinguishable histories -/

/-- Report for workers [start, start + len) in order. Cancel all except possibly
the last, who proves if requested. -/
def batch (start len : Nat) (p : Bool) : List Report :=
  (List.range' start len).map fun i =>
    (i, if p && (i + 1 == start + len) then .proof else .cancelled)

@[simp] theorem ids_batch (s l : Nat) (p : Bool) :
    (batch s l p).map Prod.fst = List.range' s l := by
  simp [batch, Function.comp_def]

@[simp] theorem length_batch (s l : Nat) (p : Bool) :
    (batch s l p).length = l := by simp [batch]

@[simp] theorem clears_batch (s l : Nat) (p : Bool) :
    (batch s l p).all clears = true := by
  rw [List.all_eq_true]
  intro r hr
  obtain ⟨i, _, rfl⟩ := List.mem_map.mp hr
  unfold clears
  split <;> rfl

theorem proof_batch (s l : Nat) (p : Bool) :
    (batch s l p).any isProof = true ↔ p = true ∧ 0 < l := by
  rw [List.any_eq_true]
  constructor
  · rintro ⟨r, hr, hp⟩
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hr
    obtain ⟨j, hj, _⟩ := List.mem_range'.mp hi
    have h : p = true := by
      cases p <;> simp [isProof] at hp ⊢
    exact ⟨h, by omega⟩
  · rintro ⟨rfl, hl⟩
    refine ⟨(s + (l - 1), .proof), ?_, rfl⟩
    apply List.mem_map.mpr
    refine ⟨s + (l - 1), List.mem_range'.mpr ⟨l - 1, by omega, by simp⟩, ?_⟩
    simp [show s + (l - 1) + 1 = s + l by omega]

/-- A proof flag and index select one of two chains of n histories. -/
def running {n : Nat} (x : Memory n) : Nat := x.2.val + (if x.1 then 0 else 1)

theorem running_bounds {n : Nat} (x : Memory n) :
    running x ≤ n ∧ (x.1 = true → running x < n) ∧ (running x = 0 → x.1 = true) := by
  unfold running
  split <;> simp_all <;> omega

/-- Workers [0, running x) have yet to report. -/
def history {n : Nat} (x : Memory n) : List Report :=
  batch (running x) (n - running x) x.1

theorem legal_completion {n : Nat} (x : Memory n) (k : Nat) (p : Bool)
    (hk : k ≤ running x) : Legal n (history x ++ batch 0 k p) := by
  have ⟨hbound, _⟩ := running_bounds x
  simp only [Legal, history, List.map_append, ids_batch, List.nodup_append,
    List.mem_append, List.mem_range', Nat.one_mul, Nat.zero_add]
  refine ⟨⟨List.nodup_range', List.nodup_range', ?_⟩, ?_⟩
  · rintro a ⟨i, hi, rfl⟩ b ⟨j, hj, rfl⟩
    omega
  · rintro i (⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩) <;> omega

theorem legal_history {n : Nat} (x : Memory n) : Legal n (history x) := by
  simpa [show batch 0 0 false = [] by rfl] using
    legal_completion x 0 false (Nat.zero_le _)

theorem publishes_completion {n : Nat} (x : Memory n) (k : Nat) (p : Bool) :
    Publishes n (history x ++ batch 0 k p) ↔
      (x.1 = true ∨ (p = true ∧ 0 < k)) ∧ running x = k := by
  obtain ⟨hle, hlt, _⟩ := running_bounds x
  simp only [Publishes, history, List.any_append, Bool.or_eq_true, proof_batch,
    List.length_append, length_batch, List.all_append, clears_batch, Bool.and_self,
    and_true]
  constructor
  · rintro ⟨h, he⟩
    exact ⟨h.imp And.left id, by omega⟩
  · rintro ⟨h | h, he⟩
    · exact ⟨.inl ⟨h, Nat.sub_pos_of_lt (hlt h)⟩, by omega⟩
    · exact ⟨.inr h, by omega⟩

/-- Determinism extends an equality of states along a shared legal suffix. -/
theorem Correct.shared_suffix {n : Nat} {S : Type} {m : Machine S} (hc : Correct n m)
    {xs ys zs : List Report} (he : m.run xs = m.run ys)
    (hx : Legal n (xs ++ zs)) (hy : Legal n (ys ++ zs)) :
    Publishes n (xs ++ zs) ↔ Publishes n (ys ++ zs) := by
  rw [← hc _ hx, ← hc _ hy]
  simp only [Machine.run, List.foldl_append] at he ⊢
  rw [he]

/-- Finish the smaller running prefix in both histories, including one proof
if that prefix is nonempty. Only the smaller history can then publish. -/
private theorem separate_lengths {n : Nat} {S : Type} {m : Machine S} (hc : Correct n m)
    {x y : Memory n} (hlt : running x < running y) :
    m.run (history x) ≠ m.run (history y) := by
  intro he
  have h := hc.shared_suffix he
    (legal_completion x (running x) true (Nat.le_refl _))
    (legal_completion y (running x) true (Nat.le_of_lt hlt))
  rw [publishes_completion, publishes_completion] at h
  have hx : x.1 = true ∨ (true = true ∧ 0 < running x) := by
    by_cases hz : running x = 0
    · exact .inl ((running_bounds x).2.2 hz)
    · exact .inr ⟨rfl, by omega⟩
  exact (Nat.ne_of_lt hlt) (h.mp ⟨hx, rfl⟩).2.symm

/-- Every sufficient deterministic machine reaches two disjoint families of n states. -/
theorem history_injective {n : Nat} {S : Type} {m : Machine S} (hc : Correct n m) :
    Function.Injective (fun x : Memory n => m.run (history x)) := by
  intro x y he
  have hk : running x = running y := by
    have hxy : ¬ running x < running y := fun h => separate_lengths hc h he
    have hyx : ¬ running y < running x := fun h => separate_lengths hc h he.symm
    omega
  -- With equal running prefixes, cancel all remaining workers in both histories.
  have h := hc.shared_suffix he
    (legal_completion x (running x) false (Nat.le_refl _))
    (legal_completion y (running x) false (Nat.le_of_eq hk))
  rw [publishes_completion, publishes_completion] at h
  have hp : x.1 = y.1 := Bool.eq_iff_iff.mpr (by simpa [hk] using h)
  apply Prod.ext hp
  apply Fin.ext
  unfold running at hk
  rw [hp] at hk
  omega

/-- Number the two families consecutively. -/
def label {n : Nat} (i : Fin (2 * n)) : Memory n :=
  if h : i.val < n then (false, ⟨i.val, h⟩)
  else (true, ⟨i.val - n, by omega⟩)

theorem label_injective (n : Nat) : Function.Injective (@label n) := by
  intro i j h
  apply Fin.ext
  unfold label at h
  split at h <;> split at h <;> simp at h <;> omega

/-- The injection lands inside the reachable states, with a legal witness for each. -/
theorem lower_bound {n : Nat} {S : Type} {m : Machine S} (hc : Correct n m) :
    ∃ f : Fin (2 * n) → S, Function.Injective f ∧
      ∀ i, ∃ xs, Legal n xs ∧ m.run xs = f i := by
  exact ⟨fun i => m.run (history (label i)),
    (history_injective hc).comp (label_injective n),
    fun i => ⟨history (label i), legal_history _, rfl⟩⟩

/-! ## Exact state budget -/

private theorem finite_bound {a b : Nat} {f : Fin a → Fin b}
    (hi : Function.Injective f) : a ≤ b := by
  let g : Fin a → Nat := fun i => (f i).val
  have hd : ((List.finRange a).map g).Nodup := by
    apply List.pairwise_map.mpr
    exact List.Pairwise.imp (fun h e => h (hi (Fin.ext e))) (List.nodup_finRange a)
  have hs : ∀ i ∈ (List.finRange a).map g, i ∈ List.range b := by
    intro i hi'
    obtain ⟨j, _, rfl⟩ := List.mem_map.mp hi'
    exact List.mem_range.mpr (f j).isLt
  simpa using length_bound _ _ hd hs

def encode {n k : Nat} (hk : 2 * n ≤ k) (s : Memory n) : Fin k :=
  ⟨if s.1 then n + s.2.val else s.2.val, by split <;> omega⟩

def decode {n k : Nat} (hn : 0 < n) (i : Fin k) : Memory n :=
  if h : i.val < 2 * n then label ⟨i.val, h⟩ else (packed hn).initial

theorem decode_encode {n k : Nat} (hn : 0 < n) (hk : 2 * n ≤ k) (s : Memory n) :
    decode hn (encode hk s) = s := by
  obtain ⟨p, i⟩ := s
  cases p <;> simp only [decode, encode, label, Bool.false_eq_true, ite_false, ite_true]
    <;> split <;> try omega
  all_goals split <;> simp <;> omega

/-- An implementation over a literal state budget. Extra states are unreachable. -/
def numbered {n k : Nat} (hn : 0 < n) (hk : 2 * n ≤ k) : Machine (Fin k) where
  initial := encode hk (packed hn).initial
  step i r := encode hk ((packed hn).step (decode hn i) r)
  answer i := (packed hn).answer (decode hn i)

theorem numbered_correct {n k : Nat} (hn : 0 < n) (hk : 2 * n ≤ k) :
    Correct n (numbered hn hk) := by
  intro xs hlegal
  have hr : (numbered hn hk).run xs = encode hk ((packed hn).run xs) := by
    unfold Machine.run
    apply List.foldl_hom (encode hk)
    intro s r
    simp [numbered, decode_encode]
  rw [hr]
  change (packed hn).answer (decode hn (encode hk _)) = true ↔ _
  rw [decode_encode]
  exact packed_correct hn xs hlegal

/-- For every positive roster size, a k-state machine exists exactly when k ≥ 2n. -/
theorem exact_budget {n k : Nat} (hn : 0 < n) :
    (∃ m : Machine (Fin k), Correct n m) ↔ 2 * n ≤ k := by
  constructor
  · rintro ⟨m, hm⟩
    obtain ⟨f, hi, _⟩ := lower_bound hm
    exact finite_bound hi
  · exact fun hk => ⟨numbered hn hk, numbered_correct hn hk⟩

/-! ## Connection to the worker-by-worker publication rule -/

/-- An absent worker is still running. Neither a crash nor a refutation discharges
a worker's obligation. -/
def RosterPublishes (n : Nat) (xs : List Report) : Prop :=
  (∃ i : Fin n, (i.val, Outcome.proof) ∈ xs) ∧
  ∀ i : Fin n, (i.val, Outcome.proof) ∈ xs ∨ (i.val, Outcome.cancelled) ∈ xs

private theorem covers_roster {n : Nat} {xs : List Report} (h : Legal n xs)
    (hlen : xs.length = n) (i : Fin n) : i.val ∈ xs.map Prod.fst := by
  apply Decidable.byContradiction
  intro hmiss
  have hd : (i.val :: xs.map Prod.fst).Nodup := List.nodup_cons.mpr ⟨hmiss, h.1⟩
  have bound := length_bound _ (List.range n) hd (by
    intro j hj
    apply List.mem_range.mpr
    rcases List.mem_cons.mp hj with rfl | hmem
    · exact i.isLt
    · exact h.2 j hmem)
  simp [hlen] at bound
  omega

theorem publishes_iff_roster {n : Nat} {xs : List Report} (h : Legal n xs) :
    Publishes n xs ↔ RosterPublishes n xs := by
  unfold Publishes RosterPublishes
  rw [List.any_eq_true, List.all_eq_true]
  constructor
  · rintro ⟨⟨⟨j, o⟩, hr, hp⟩, hlen, hall⟩
    constructor
    · have hlt : j < n := h.2 j (List.mem_map.mpr ⟨(j,o), hr, rfl⟩)
      have ho : o = Outcome.proof := by simpa [isProof] using hp
      exact ⟨⟨j, hlt⟩, ho ▸ hr⟩
    · intro i
      obtain ⟨⟨a, y⟩, hy, he⟩ := List.mem_map.mp (covers_roster h hlen i)
      change a = i.val at he
      subst a
      have hc : y = Outcome.proof ∨ y = Outcome.cancelled := by
        simpa [clears] using hall _ hy
      rcases hc with rfl | rfl
      · exact .inl hy
      · exact .inr hy
  · rintro ⟨⟨i, hp⟩, hall⟩
    refine ⟨⟨(i.val, .proof), hp, rfl⟩, ?_⟩
    have hs : ∀ j ∈ List.range n, j ∈ (xs.filter clears).map Prod.fst := by
      intro j hj
      apply List.mem_map.mpr
      rcases hall ⟨j, List.mem_range.mp hj⟩ with proof | cancelled
      · exact ⟨(j, .proof), List.mem_filter.mpr ⟨proof, rfl⟩, rfl⟩
      · exact ⟨(j, .cancelled), List.mem_filter.mpr ⟨cancelled, rfl⟩, rfl⟩
    have bound := length_bound _ _ List.nodup_range hs
    rw [List.length_range, List.length_map, ← List.countP_eq_length_filter] at bound
    have hcnt : xs.countP clears ≤ xs.length := List.countP_le_length
    have hlen := h.length_le
    rw [← List.countP_eq_length]
    omega

/-- Prefix formulation, including the empty prefix and the entire stream. -/
def AnswersPrefixes {S : Type} (n : Nat) (m : Machine S) : Prop :=
  ∀ xs ys, Legal n (xs ++ ys) → (m.answer (m.run xs) = true ↔ RosterPublishes n xs)

theorem correct_iff_prefixes {n : Nat} {S : Type} {m : Machine S} :
    Correct n m ↔ AnswersPrefixes n m := by
  constructor
  · intro hc xs ys h
    have hx : Legal n xs := by
      simp only [Legal, List.map_append, List.nodup_append] at h
      exact ⟨h.1.1, fun i hi => h.2 i (List.mem_append.mpr (.inl hi))⟩
    exact (hc xs hx).trans (publishes_iff_roster hx)
  · intro hc xs h
    have h' := hc xs [] (by simpa using h)
    exact h'.trans (publishes_iff_roster h).symm

/-- Exact budget when the specification quantifies over each worker at each prefix. -/
theorem exact_prefix_budget {n k : Nat} (hn : 0 < n) :
    (∃ m : Machine (Fin k), AnswersPrefixes n m) ↔ 2 * n ≤ k := by
  simp only [← correct_iff_prefixes]
  exact exact_budget hn

end Online
