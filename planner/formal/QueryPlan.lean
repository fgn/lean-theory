import Std

/-!
The source is an ordered list. Every projection is total on the source.
A request supplies a pure, row-independent argument at each position.
Its outcome can be an error. Reached positions form a prefix. Demands
count distinct positions, so repeated reads of a pure argument are free
in this observation. Their execution cost is accounted for separately.
-/
namespace FiniteQuery

inductive Answer (E : Type) where
  | miss
  | hit
  | fault (reason : E)
  deriving DecidableEq, Repr

structure Obs (E : Type) where
  result : Answer E
  demands : Nat
  deriving DecidableEq, Repr

variable {R A E : Type}

def empty : Obs E := ⟨.miss, 0⟩

def bump (x : Obs E) : Obs E := ⟨x.result, x.demands + 1⟩

def earlier (x y : Obs E) : Obs E :=
  match x.result with
  | .miss => ⟨y.result, max x.demands y.demands⟩
  | _ => x

def ordered (p : R → Obs E) : List R → Obs E
  | [] => empty
  | r :: rs => earlier (p r) (ordered p rs)

theorem skip (x : Obs E) : earlier empty x = x := by
  simp [empty, earlier]

theorem append (p : R → Obs E) (xs ys : List R) :
    ordered p (xs ++ ys) = earlier (ordered p xs) (ordered p ys) := by
  induction xs with
  | nil => simp [ordered, skip]
  | cons r rs ih =>
    simp only [List.cons_append, ordered, ih]
    cases p r with
    | mk x a =>
      cases ordered p rs with
      | mk y b => cases x <;> cases y <;> simp [earlier, Nat.max_assoc]

/-- The scan used by an independent checker may discard rows with a
    known false first guard. No totality of the residual test is assumed. -/
theorem prune (g : R → Bool) (p : R → Obs E) (rows : List R) :
    ordered (fun r => if g r then p r else empty) rows = ordered p (rows.filter g) := by
  induction rows with
  | nil => rfl
  | cons r rs ih =>
    cases hg : g r <;> simp [ordered, List.filter, hg, ih, skip]

structure Test (R A E : Type) where
  field : R → A
  probe : Except E A

variable [DecidableEq A]

def row (r : R) : List (Test R A E) → Obs E
  | [] => ⟨.hit, 0⟩
  | ⟨_, .error e⟩ :: _ => ⟨.fault e, 1⟩
  | ⟨f, .ok a⟩ :: ts =>
    bump (if f r = a then row r ts else empty)

def scan (rows : List R) (ts : List (Test R A E)) : Obs E :=
  ordered (fun r => row r ts) rows

private theorem combine (x y : Obs E) :
    earlier (bump x) (bump y) = bump (earlier x y) := by
  cases x with
  | mk z n => cases z <;> simp [earlier, bump, Nat.succ_max_succ]

private theorem column (f : R → A) (a : A) (ts : List (Test R A E))
    (r : R) (rs : List R) :
    scan (r :: rs) (⟨f, .ok a⟩ :: ts) =
      bump (scan ((r :: rs).filter (fun x => decide (f x = a))) ts) := by
  induction rs generalizing r with
  | nil =>
    by_cases h : f r = a <;> simp [scan, ordered, row, h, earlier, bump, empty]
    cases row r ts with
    | mk x n => cases x <;> rfl
  | cons s ss ih =>
    have step : scan (r :: s :: ss) (⟨f, .ok a⟩ :: ts) =
        earlier (bump (if f r = a then row r ts else empty)) (scan (s :: ss) (⟨f, .ok a⟩ :: ts)) := rfl
    rw [step, ih s, combine]
    by_cases h : f r = a <;> simp [h, scan, ordered, skip]

/-- The only operation the plan uses is asking whether a whole prefix
    has a witness. The same row must satisfy every position in it. -/
def planned (present : (R → Bool) → Bool) : List (Test R A E) → Obs E
  | [] => if present (fun _ => true) then ⟨.hit, 0⟩ else empty
  | ⟨_, .error e⟩ :: _ => if present (fun _ => true) then ⟨.fault e, 1⟩ else empty
  | ⟨f, .ok a⟩ :: ts =>
    if present (fun _ => true) then
      bump (planned (fun g => present (fun r => decide (f r = a) && g r)) ts)
    else empty

theorem preserves (rows : List R) (ts : List (Test R A E)) :
    planned rows.any ts = scan rows ts := by
  induction ts generalizing rows with
  | nil => cases rows <;> simp [planned, scan, ordered, row, earlier]
  | cons t ts ih =>
    obtain ⟨f, value⟩ := t
    cases value with
    | error e => cases rows <;> simp [planned, scan, ordered, row, earlier]
    | ok a =>
      cases rows with
      | nil => simp [planned, scan, ordered]
      | cons r rs =>
        have same : (fun g : R → Bool => (r :: rs).any (fun x => decide (f x = a) && g x)) =
            ((r :: rs).filter (fun x => decide (f x = a))).any := by
          funext g
          simp [List.any_filter]
        rw [planned, column, same, ih]
        simp

/-- A projected key can itself be a tuple. The key must come from one
    source row, including when duplicate keys collapse in the index. -/
theorem image_iff (rows : List R) (key : R → A) (a : A) :
    a ∈ (rows.map key).eraseDups ↔ ∃ r ∈ rows, key r = a := by
  simp

end FiniteQuery
