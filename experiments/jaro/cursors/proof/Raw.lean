import Interleaving

namespace JaroRaw
open JaroInterleaving JaroStreams JaroCursor

/-- Keep the radius supplied by the caller, even after prefix removal. -/
def rows (a : List Nat) (r n : Nat) : List Row :=
  (List.range a.length).map fun i => (a[i]?.getD 0, window r n i)

theorem project (a : List Nat) (r n s : Nat) :
    windows s (rows a r n) =
      ((List.range a.length).filter fun i => a[i]?.getD 0 == s).map (window r n) := by
  unfold rows
  generalize List.range a.length = xs
  induction xs with
  | nil => rfl
  | cons i xs ih =>
    by_cases h : a[i]?.getD 0 = s
    · simp [windows, h, ih]
    · simp [windows, h, ih]

/-- Every input row, including misses, has the same selected index. -/
theorem decisions (a b : List Nat) (r : Nat) (h : a.length ≤ b.length) :
    greedy (occurrences b) (rows a r b.length) =
      cursors (occurrences b) (rows a r b.length) := by
  apply raw_greedy_eq_cursors
  · intro s w hw
    rw [project] at hw
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hw
    have := List.mem_range.mp (List.mem_filter.mp hi).1
    simp only [window]
    omega
  · intro s
    rw [project]
    exact (windows_ordered _ _ _ (List.pairwise_lt_range.filter _)).1
  · intro s
    rw [project]
    exact (windows_ordered _ _ _ (List.pairwise_lt_range.filter _)).2

/-- Matched A and B characters are both read in their own input order. -/
def counts (a b : List Nat) (hits : List (Option Nat)) : Nat × Nat :=
  let left := (a.zip hits).filterMap fun (s,j) => j.map fun _ => s
  let right := b.zipIdx.filterMap fun (s,j) =>
    if hits.contains (some j) then some s else none
  (left.length, mismatches left right / 2)

theorem counts_exact (a b : List Nat) (r : Nat) (h : a.length ≤ b.length) :
    counts a b (greedy (occurrences b) (rows a r b.length)) =
      counts a b (cursors (occurrences b) (rows a r b.length)) := by
  rw [decisions a b r h]

#print axioms counts_exact
end JaroRaw
