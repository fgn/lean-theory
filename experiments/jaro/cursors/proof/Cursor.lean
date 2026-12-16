import Std

namespace JaroCursor

structure Window where
  lo : Nat
  hi : Nat
  deriving Repr, DecidableEq

/-- Remove only the first hit. Expired positions are retained. For an increasing
position list, the early stop at `hi` is the smallest-unused reference search. -/
def pick (ps : List Nat) (w : Window) : Option Nat × List Nat :=
  match ps with
  | [] => (none, [])
  | p :: tail =>
    if p < w.lo then
      let r := pick tail w
      (r.1, p :: r.2)
    else if p < w.hi then (some p, tail)
    else (none, ps)

/-- The scan permanently discards positions left of the current left edge. -/
def scan (ps : List Nat) (w : Window) : Option Nat × List Nat :=
  match ps with
  | [] => (none, [])
  | p :: tail =>
    if p < w.lo then scan tail w
    else if p < w.hi then (some p, tail)
    else (none, ps)

def reference (ps : List Nat) : List Window → List (Option Nat)
  | [] => []
  | w :: ws => let r := pick ps w; r.1 :: reference r.2 ws

def streaming (ps : List Nat) : List Window → List (Option Nat)
  | [] => []
  | w :: ws => let r := scan ps w; r.1 :: streaming r.2 ws

/-- Every following window starts at or to the right of `lower`. -/
def OrderedFrom (lower : Nat) : List Window → Prop
  | [] => True
  | w :: ws => lower ≤ w.lo ∧ OrderedFrom w.lo ws

theorem ordered_weaken {a b : Nat} {ws : List Window}
    (hab : a ≤ b) (h : OrderedFrom b ws) : OrderedFrom a ws := by
  cases ws with
  | nil => trivial
  | cons w ws => exact ⟨Nat.le_trans hab h.1, h.2⟩

/-- An expired position can never affect any later selected result. -/
theorem expired_irrelevant (p : Nat) (ps : List Nat) (ws : List Window)
    (h : OrderedFrom (p + 1) ws) :
    reference (p :: ps) ws = reference ps ws := by
  induction ws generalizing ps with
  | nil => rfl
  | cons w ws ih =>
    have hp : p < w.lo := by have := h.1; omega
    have ht : OrderedFrom (p + 1) ws := ordered_weaken h.1 h.2
    simp only [reference, pick, hp, ↓reduceIte]
    exact congrArg (fun tail => (pick ps w).1 :: tail) (ih (pick ps w).2 ht)

/-- One complete transition preserves all outputs, including `none` markers. -/
theorem transition (ps : List Nat) (w : Window) (ws : List Window)
    (h : OrderedFrom w.lo ws) :
    (pick ps w).1 :: reference (pick ps w).2 ws =
      (scan ps w).1 :: reference (scan ps w).2 ws := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    by_cases hp : p < w.lo
    · have ht : OrderedFrom (p + 1) ws := ordered_weaken (by omega) h
      simp only [pick, scan, hp, ↓reduceIte]
      rw [expired_irrelevant p (pick ps w).2 ws ht]
      exact ih
    · simp only [pick, scan, hp, ↓reduceIte]

/-- General extensional equality: selected positions and misses occur in exactly
 the same order. No bound on list lengths or number of windows is assumed. -/
theorem selected_equal (ps : List Nat) (ws : List Window) (lower : Nat)
    (h : OrderedFrom lower ws) : reference ps ws = streaming ps ws := by
  induction ws generalizing ps lower with
  | nil => rfl
  | cons w ws ih =>
    change (pick ps w).1 :: reference (pick ps w).2 ws = _
    rw [transition ps w ws h.2]
    exact congrArg (fun tail => (scan ps w).1 :: tail) (ih (scan ps w).2 w.lo h.2)

/-- The actual numerical cursor update: after a hit start after it; after a
miss start at the exclusive right edge. -/
def nextCursor (w : Window) : Option Nat → Nat
  | some p => p + 1
  | none => w.hi

/-- Positions 1, 3, 5 are three occurrences of the same symbol. The second
window misses; the final window still selects position 3. -/
example : reference [1,3,5] [⟨0,2⟩,⟨2,3⟩,⟨2,6⟩] =
    [some 1, none, some 3] := by decide

example : streaming [1,3,5] [⟨0,2⟩,⟨2,3⟩,⟨2,6⟩] =
    [some 1, none, some 3] := by decide

/-- Decreasing left edges are invalid: discarding expired position 1 changes a
later match when the left edge moves backwards. -/
example : reference [1,3] [⟨2,4⟩,⟨0,2⟩] ≠
    streaming [1,3] [⟨2,4⟩,⟨0,2⟩] := by decide

theorem scan_bounds (ps : List Nat) (w : Window) (p : Nat)
    (h : (scan ps w).1 = some p) : w.lo ≤ p ∧ p < w.hi := by
  induction ps with
  | nil => simp [scan] at h
  | cons q qs ih =>
    simp only [scan] at h
    split at h
    · exact ih h
    · split at h
      · have : q = p := Option.some.inj h
        subst p
        omega
      · simp at h

theorem scan_rest (ps : List Nat) (w : Window)
    (hs : ps.Pairwise (· < ·)) (hw : w.lo ≤ w.hi) :
    (scan ps w).2 = ps.filter (fun p => decide (nextCursor w (scan ps w).1 ≤ p)) := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    have hp := (List.pairwise_cons.mp hs).1
    have ht := (List.pairwise_cons.mp hs).2
    by_cases hlo : p < w.lo
    · simp only [scan, hlo, ↓reduceIte]
      have hn : w.lo ≤ nextCursor w (scan ps w).1 := by
        cases hh : (scan ps w).1 with
        | none => simpa [nextCursor] using hw
        | some q => have := scan_bounds ps w q hh; simp [nextCursor]; omega
      simp only [List.filter_cons]
      have hb : decide (nextCursor w (scan ps w).1 ≤ p) = false := by simp; omega
      rw [hb]
      exact ih ht
    · by_cases hhi : p < w.hi
      · simp only [scan, hlo, hhi, ↓reduceIte, nextCursor]
        have hall : ps.filter (fun q => decide (p + 1 ≤ q)) = ps := by
          apply List.filter_eq_self.mpr
          intro q hq
          have := hp q hq
          simp
          omega
        simp [hall]
      · simp only [scan, hlo, hhi, ↓reduceIte, nextCursor]
        symm
        apply List.filter_eq_self.mpr
        intro q hq
        simp only [List.mem_cons] at hq
        rcases hq with rfl | hq
        · simp; omega
        · have := hp q hq; simp; omega

def suffix (ps : List Nat) (cursor : Nat) : List Nat :=
  ps.filter (fun p => decide (cursor ≤ p))

theorem suffix_suffix (ps : List Nat) (a b : Nat) :
    suffix (suffix ps a) b = suffix ps (max a b) := by
  simp only [suffix, List.filter_filter]
  congr 1
  funext p
  simp [Nat.max_le, Bool.and_comm]

/-- Safe numerical cursor update. This also handles windows with decreasing
right edges, because misses never move the cursor backwards. -/
def safeCursorRun (positions : List Nat) (cursor : Nat) :
    List Window → List (Option Nat)
  | [] => []
  | w :: ws =>
    let hit := (scan (suffix positions cursor) w).1
    hit :: safeCursorRun positions (max cursor (nextCursor w hit)) ws

theorem stream_cursor (positions : List Nat) (cursor : Nat) (ws : List Window)
    (hs : positions.Pairwise (· < ·))
    (hw : ∀ w ∈ ws, w.lo ≤ w.hi) :
    streaming (suffix positions cursor) ws = safeCursorRun positions cursor ws := by
  induction ws generalizing cursor with
  | nil => rfl
  | cons w ws ih =>
    have hsort : (suffix positions cursor).Pairwise (· < ·) := hs.filter _
    have hrest := scan_rest (suffix positions cursor) w hsort (hw w (by simp))
    change (scan (suffix positions cursor) w).1 ::
      streaming (scan (suffix positions cursor) w).2 ws = _
    rw [hrest]
    change (scan (suffix positions cursor) w).1 ::
      streaming (suffix (suffix positions cursor) (nextCursor w (scan (suffix positions cursor) w).1)) ws = _
    rw [suffix_suffix]
    exact congrArg (fun tail => (scan (suffix positions cursor) w).1 :: tail)
      (ih _ (by intro v hv; exact hw v (by simp [hv])))

/-- Full selected-result equality with a numerical cursor and immutable original
position list. Valid windows and increasing positions are explicit assumptions. -/
theorem reference_safe_cursor (positions : List Nat) (ws : List Window)
    (hs : positions.Pairwise (· < ·))
    (hw : ∀ w ∈ ws, w.lo ≤ w.hi) (ho : OrderedFrom 0 ws) :
    reference positions ws = safeCursorRun positions 0 ws := by
  have hz : suffix positions 0 = positions := by simp [suffix]
  rw [selected_equal positions ws 0 ho]
  have h := stream_cursor positions 0 ws hs hw
  simpa only [hz] using h

/-- The requested implementation, scanning the immutable symbol-position list
from max(cursor, lo), then setting cursor to hi on a miss. -/
def cursorPick (positions : List Nat) (cursor : Nat) (w : Window) : Option Nat :=
  (scan (suffix positions cursor) w).1

def cursorRun (positions : List Nat) (cursor : Nat) :
    List Window → List (Option Nat)
  | [] => []
  | w :: ws =>
    let hit := cursorPick positions cursor w
    hit :: cursorRun positions (nextCursor w hit) ws

/-- The scan is precisely first-match search on increasing positions. -/
theorem scan_first (ps : List Nat) (w : Window)
    (hs : ps.Pairwise (· < ·)) :
    (scan ps w).1 = ps.find? (fun p => decide (w.lo ≤ p ∧ p < w.hi)) := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    have hp := (List.pairwise_cons.mp hs).1
    have ht := (List.pairwise_cons.mp hs).2
    by_cases hlo : p < w.lo
    · have hnot : ¬ (w.lo ≤ p ∧ p < w.hi) := by omega
      simpa [scan, hlo, List.find?, hnot] using ih ht
    · by_cases hhi : p < w.hi
      · have hy : w.lo ≤ p ∧ p < w.hi := by omega
        simp [scan, hlo, hhi, List.find?, hy]
      · have hn : (p :: ps).find? (fun q => decide (w.lo ≤ q ∧ q < w.hi)) = none := by
          apply List.find?_eq_none.mpr
          intro q hq
          simp only [decide_eq_true_eq]
          simp only [List.mem_cons] at hq
          rcases hq with rfl | hq
          · omega
          · have := hp q hq; omega
        simpa [scan, hlo, hhi] using hn.symm

/-- The numerical model scans the immutable B-position list from
`max(cursor, lo)` and returns its first position below the exclusive `hi`. -/
theorem cursorPick_spec (positions : List Nat) (cursor : Nat) (w : Window)
    (hs : positions.Pairwise (· < ·)) :
    cursorPick positions cursor w =
      positions.find? (fun p => decide (max cursor w.lo ≤ p ∧ p < w.hi)) := by
  unfold cursorPick
  have hsort : (suffix positions cursor).Pairwise (· < ·) := hs.filter _
  rw [scan_first (suffix positions cursor) w hsort]
  simp only [suffix, List.find?_filter]
  congr 1
  funext p
  simp [Nat.max_le, and_assoc]

example : cursorRun [1,3,5] 0 [⟨0,2⟩,⟨2,3⟩,⟨2,6⟩] =
    [some 1, none, some 3] := by decide

theorem scan_mem (ps : List Nat) (w : Window) (p : Nat)
    (h : (scan ps w).1 = some p) : p ∈ ps := by
  induction ps with
  | nil => simp [scan] at h
  | cons q qs ih =>
    simp only [scan] at h
    split at h
    · exact List.mem_cons_of_mem q (ih h)
    · split at h
      · have : q = p := Option.some.inj h
        simp [this]
      · simp at h

/-- Right edges also move monotonically. -/
def RightFrom (lower : Nat) : List Window → Prop
  | [] => True
  | w :: ws => lower ≤ w.hi ∧ RightFrom w.hi ws

theorem right_weaken {a b : Nat} {ws : List Window}
    (hab : a ≤ b) (h : RightFrom b ws) : RightFrom a ws := by
  cases ws with
  | nil => trivial
  | cons w ws => exact ⟨Nat.le_trans hab h.1, h.2⟩

/-- With monotone right edges the safe update reduces to precisely the requested
hit+1 / hi update. This theorem quantifies over arbitrary window lists. -/
theorem safe_eq_exact (positions : List Nat) (cursor : Nat) (ws : List Window)
    (hr : RightFrom cursor ws) :
    safeCursorRun positions cursor ws = cursorRun positions cursor ws := by
  induction ws generalizing cursor with
  | nil => rfl
  | cons w ws ih =>
    have hb : cursor ≤ nextCursor w (cursorPick positions cursor w) ∧
        nextCursor w (cursorPick positions cursor w) ≤ w.hi := by
      cases hh : cursorPick positions cursor w with
      | none => simpa [nextCursor] using hr.1
      | some p =>
        have hm := scan_mem (suffix positions cursor) w p hh
        have hl : cursor ≤ p := by simpa [suffix] using (List.mem_filter.mp hm).2
        have hu := (scan_bounds (suffix positions cursor) w p hh).2
        simp only [nextCursor]
        omega
    change cursorPick positions cursor w ::
      safeCursorRun positions (max cursor (nextCursor w (cursorPick positions cursor w))) ws = _
    rw [Nat.max_eq_right hb.1]
    exact congrArg (fun tail => cursorPick positions cursor w :: tail)
      (ih _ (right_weaken hb.2 hr.2))

/-- The requested full extensional theorem. Lists contain the increasing B
positions for one fixed symbol; windows belong to the corresponding A rows.
Both edges are monotone, each window is valid, and the initial cursor is zero.
Outputs preserve every selected position and every unmatched marker in order. -/
theorem reference_exact_cursor (positions : List Nat) (ws : List Window)
    (hs : positions.Pairwise (· < ·))
    (hw : ∀ w ∈ ws, w.lo ≤ w.hi)
    (hl : OrderedFrom 0 ws) (hr : RightFrom 0 ws) :
    reference positions ws = cursorRun positions 0 ws := by
  rw [reference_safe_cursor positions ws hs hw hl]
  exact safe_eq_exact positions 0 ws hr

/-- Even valid half-open windows and nondecreasing left edges are insufficient
for the requested numerical cursor update. A decreasing right edge resets the
cursor behind a position that was already used. -/
theorem cursor_counterexample :
    OrderedFrom 0 [⟨0,10⟩,⟨0,1⟩,⟨0,10⟩] ∧
    ([9] : List Nat).Pairwise (· < ·) ∧
    reference [9] [⟨0,10⟩,⟨0,1⟩,⟨0,10⟩] = [some 9, none, none] ∧
    cursorRun [9] 0 [⟨0,10⟩,⟨0,1⟩,⟨0,10⟩] = [some 9, none, some 9] := by
  constructor
  · simp [OrderedFrom]
  · decide

theorem decreasing_left_counterexample :
    reference [1,3] [⟨2,4⟩,⟨0,2⟩] = [some 3, some 1] ∧
    cursorRun [1,3] 0 [⟨2,4⟩,⟨0,2⟩] = [some 3, none] := by
  decide

#print axioms reference_exact_cursor
#print axioms reference_safe_cursor
#print axioms selected_equal
#print axioms cursor_counterexample
end JaroCursor
