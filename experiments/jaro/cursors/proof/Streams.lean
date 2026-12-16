import Cursor

namespace JaroStreams
open JaroCursor

/-- Symbols are natural-number identifiers. Each letter owns its A and B
occurrence positions; keys identify a letter and its occurrence rank in A. -/
structure Letter where
  a : List Nat
  b : List Nat

def window (radius bLength i : Nat) : Window :=
  ⟨i - radius, min bLength (i + radius + 1)⟩

theorem window_edges (radius bLength i j : Nat) (h : i ≤ j) :
    (window radius bLength i).lo ≤ (window radius bLength j).lo ∧
    (window radius bLength i).hi ≤ (window radius bLength j).hi := by
  simp only [window]
  constructor
  · omega
  · omega

theorem windows_ordered (radius bLength : Nat) (xs : List Nat)
    (hs : xs.Pairwise (· < ·)) :
    OrderedFrom 0 (xs.map (window radius bLength)) ∧
    RightFrom 0 (xs.map (window radius bLength)) := by
  have go : ∀ (ys : List Nat), ys.Pairwise (· < ·) → ∀ lower,
      (∀ i ∈ ys, lower ≤ i) →
      OrderedFrom (window radius bLength lower).lo (ys.map (window radius bLength)) ∧
      RightFrom (window radius bLength lower).hi (ys.map (window radius bLength)) := by
    intro ys hs
    induction ys with
    | nil => intro lower hl; exact ⟨True.intro, True.intro⟩
    | cons i ys ih =>
      intro lower hl
      have hp := List.pairwise_cons.mp hs
      have ht := ih hp.2 i (by intro j hj; exact Nat.le_of_lt (hp.1 j hj))
      have he := window_edges radius bLength lower i (hl i (by simp))
      exact ⟨⟨he.1, ht.1⟩, ⟨he.2, ht.2⟩⟩
  have h := go xs hs 0 (by intros; omega)
  exact ⟨ordered_weaken (by omega) h.1, right_weaken (by omega) h.2⟩

def outputs (run : List Nat → List Window → List (Option Nat))
    (letters : Nat → Letter) (radius bLength symbol : Nat) : List (Option Nat) :=
  run (letters symbol).b ((letters symbol).a.map (window radius bLength))

abbrev Key := Nat × Nat

/-- Decode by the original A symbol and its occurrence rank. Out-of-range keys
are misses. Keys are supplied in the original A index order. -/
def decode (results : Nat → List (Option Nat)) (key : Key) : Option Nat :=
  (results key.1)[key.2]?.join

def aStream (results : Nat → List (Option Nat)) (keys : List Key) : List Nat :=
  keys.filterMap fun k => (decode results k).map fun _ => k.1

/-- Gather matched B symbols by increasing original B index, independent of
which A row selected that index. -/
def bStream (results : Nat → List (Option Nat)) (keys : List Key)
    (b : List Nat) : List Nat :=
  (b.zipIdx).filterMap fun (symbol, index) =>
    if keys.any (fun k => decode results k == some index) then some symbol else none

def mismatches : List Nat → List Nat → Nat
  | a :: as, b :: bs => (if a = b then 0 else 1) + mismatches as bs
  | _, _ => 0

def transpositions (results : Nat → List (Option Nat)) (keys : List Key)
    (b : List Nat) : Nat :=
  mismatches (aStream results keys) (bStream results keys b) / 2

/-- Extensional per-letter equality transfers to both actual ordered streams
and the integer Jaro transposition count. This does not identify a whole-array
greedy matcher with the per-letter reference model. -/
theorem streams_exact (letters : Nat → Letter) (radius bLength : Nat)
    (hs : ∀ s, (letters s).b.Pairwise (· < ·))
    (ha : ∀ s, (letters s).a.Pairwise (· < ·))
    (hw : ∀ s w, w ∈ ((letters s).a.map (window radius bLength)) → w.lo ≤ w.hi)
    (keys : List Key) (b : List Nat) :
    let ref := outputs reference letters radius bLength
    let cur := outputs (fun ps ws => cursorRun ps 0 ws) letters radius bLength
    aStream ref keys = aStream cur keys ∧
    bStream ref keys b = bStream cur keys b ∧
    transpositions ref keys b = transpositions cur keys b := by
  have he : outputs reference letters radius bLength =
      outputs (fun ps ws => cursorRun ps 0 ws) letters radius bLength := by
    funext s
    have ho := windows_ordered radius bLength (letters s).a (ha s)
    exact reference_exact_cursor _ _ (hs s) (hw s) ho.1 ho.2
  simp only [he, and_self, eq_self]

/-- A = ab, B = baba, radius = 1. Symbol 0 is a; symbol 1 is b.
The selected streams are ab and ba, so the transposition count is one. -/
def repeatedLetters : Nat → Letter
  | 0 => ⟨[0], [1,3]⟩
  | 1 => ⟨[1], [0,2]⟩
  | _ => ⟨[], []⟩

def repeatedKeys : List Key := [(0,0), (1,0)]

example :
    let ref := outputs reference repeatedLetters 1 4
    let cur := outputs (fun ps ws => cursorRun ps 0 ws) repeatedLetters 1 4
    aStream ref repeatedKeys = [0,1] ∧
    bStream ref repeatedKeys [1,0,1,0] = [1,0] ∧
    transpositions ref repeatedKeys [1,0,1,0] = 1 ∧
    aStream cur repeatedKeys = [0,1] ∧
    bStream cur repeatedKeys [1,0,1,0] = [1,0] ∧
    transpositions cur repeatedKeys [1,0,1,0] = 1 := by decide

#print axioms streams_exact
end JaroStreams
