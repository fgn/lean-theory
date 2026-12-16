import Streams

namespace JaroInterleaving
open JaroCursor JaroStreams

abbrev Row := Nat × Window

def windows (s : Nat) : List Row → List Window
  | [] => []
  | (t,w) :: rs => if t = s then w :: windows s rs else windows s rs

def localRun {σ : Type} (step : σ → Window → Option Nat × σ)
    (state : σ) : List Window → List (Option Nat)
  | [] => []
  | w :: ws => let r := step state w; r.1 :: localRun step r.2 ws

def globalRun {σ : Type} (step : Nat → σ → Window → Option Nat × σ)
    (state : Nat → σ) : List Row → List (Option Nat)
  | [] => []
  | (s,w) :: rs =>
    let r := step s (state s) w
    r.1 :: globalRun step (fun t => if t = s then r.2 else state t) rs

theorem interleave_congr {σ τ : Type}
    (f : Nat → σ → Window → Option Nat × σ)
    (g : Nat → τ → Window → Option Nat × τ)
    (rs : List Row) (a : Nat → σ) (b : Nat → τ)
    (h : ∀ s, localRun (f s) (a s) (windows s rs) =
      localRun (g s) (b s) (windows s rs)) :
    globalRun f a rs = globalRun g b rs := by
  induction rs generalizing a b with
  | nil => rfl
  | cons row rs ih =>
    rcases row with ⟨s,w⟩
    have he := h s
    simp only [windows, ↓reduceIte, localRun, List.cons.injEq] at he
    simp only [globalRun]
    rw [he.1]
    apply congrArg (List.cons (g s (b s) w).1)
    apply ih
    intro t
    by_cases ht : t = s
    · subst t
      simpa using he.2
    · have hst : s ≠ t := Ne.symm ht
      simpa [windows, hst, ht] using h t

def greedy (positions : Nat → List Nat) (rs : List Row) : List (Option Nat) :=
  globalRun (fun _ ps w => pick ps w) positions rs

def cursors (positions : Nat → List Nat) (rs : List Row) : List (Option Nat) :=
  globalRun (fun s c w => let hit := cursorPick (positions s) c w
    (hit, nextCursor w hit)) (fun _ => 0) rs

theorem local_reference (ps : List Nat) (ws : List Window) :
    localRun pick ps ws = reference ps ws := by
  induction ws generalizing ps with
  | nil => rfl
  | cons w ws ih => simp only [localRun, reference]; rw [ih]

theorem local_cursor (ps : List Nat) (c : Nat) (ws : List Window) :
    localRun (fun c w => let hit := cursorPick ps c w
      (hit, nextCursor w hit)) c ws = cursorRun ps c ws := by
  induction ws generalizing c with
  | nil => rfl
  | cons w ws ih => simp only [localRun, cursorRun]; rw [ih]

/-- The state changes once per A row, in the supplied A order. Each symbol's
B positions are strictly increasing. Both window edges are nondecreasing
within that symbol, and every window is valid. -/
theorem greedy_eq_cursors (positions : Nat → List Nat) (rs : List Row)
    (hs : ∀ s, (positions s).Pairwise (· < ·))
    (hw : ∀ s w, w ∈ windows s rs → w.lo ≤ w.hi)
    (hl : ∀ s, OrderedFrom 0 (windows s rs))
    (hr : ∀ s, RightFrom 0 (windows s rs)) :
    greedy positions rs = cursors positions rs := by
  apply interleave_congr
  intro s
  rw [local_reference, local_cursor]
  exact reference_exact_cursor _ _ (hs s) (hw s) (hl s) (hr s)

example : greedy (fun _ => [1,3,5])
    [(0,⟨0,2⟩),(0,⟨2,3⟩),(0,⟨2,6⟩)] = [some 1, none, some 3] := by decide

example : cursors (fun _ => [1,3,5])
    [(0,⟨0,2⟩),(0,⟨2,3⟩),(0,⟨2,6⟩)] = [some 1, none, some 3] := by decide

example : greedy (fun s => if s = 0 then [1,3] else [0,2])
    [(0,⟨0,2⟩),(1,⟨0,3⟩)] = [some 1, some 0] ∧
    cursors (fun s => if s = 0 then [1,3] else [0,2])
    [(0,⟨0,2⟩),(1,⟨0,3⟩)] = [some 1, some 0] := by decide

/-- Increasing occurrence positions derived directly from a raw symbol array.
The range bounds ensure that every retained index denotes an actual element. -/
def occurrences (raw : List Nat) (symbol : Nat) : List Nat :=
  (List.range raw.length).filter (fun i => raw[i]? == some symbol)

theorem occurrences_sorted (raw : List Nat) (symbol : Nat) :
    (occurrences raw symbol).Pairwise (· < ·) := by
  exact List.pairwise_lt_range.filter _

/-- The B sortedness premise needs no separate assumption when occurrence
lists are extracted from raw B. Window premises remain explicit. -/
theorem raw_greedy_eq_cursors (b : List Nat) (rs : List Row)
    (hw : ∀ s w, w ∈ windows s rs → w.lo ≤ w.hi)
    (hl : ∀ s, OrderedFrom 0 (windows s rs))
    (hr : ∀ s, RightFrom 0 (windows s rs)) :
    greedy (occurrences b) rs = cursors (occurrences b) rs := by
  exact greedy_eq_cursors _ _ (occurrences_sorted b) hw hl hr

#print axioms greedy_eq_cursors
#print axioms raw_greedy_eq_cursors
end JaroInterleaving
