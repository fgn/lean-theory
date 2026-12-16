import Std

namespace JaroProbeCost

/-- One symbol's vector loop, with width 32. Every constructor except `empty`
counts one actual load. A continuation is permitted only after a full miss;
its address advances by 32. The last load can miss, hit, or find a hit beyond
`stop` (which the kernel rejects). Thus failed windows are counted too.
`stop` is the exclusive bound. This models logical probe addresses; the kernel's
clamped physical load base does not change their advancement. -/
inductive Scan (stop : Nat) : Nat → Nat → Nat → Prop where
  | empty : Scan stop stop stop 0
  | hit {j p : Nat} : j ≤ p → p < stop → Scan stop j (p + 1) 1
  | terminal {j : Nat} : j < stop → Scan stop j stop 1
  | miss {j out loads : Nat} : j + 32 < stop →
      Scan stop (j + 32) out loads → Scan stop j out (loads + 1)

/-- At most one load per row is charged to termination. Every other load
consumes 32 positions in the cursor interval. -/
theorem scan_charge {stop j out loads : Nat} (h : Scan stop j out loads) :
    j ≤ out ∧ out ≤ stop ∧ j + 32 * loads ≤ out + 32 := by
  induction h with
  | empty => omega
  | hit hle hlt => omega
  | terminal hlt => omega
  | miss hlt _ ih =>
    rcases ih with ⟨ha, hb, hc⟩
    constructor
    · omega
    constructor
    · exact hb
    · omega

/-- A trace of k rows for one symbol. Each starts at max(lo,cursor).
The right endpoint must be at least the old cursor, and at most n.
These hold for the kernel's increasing windows: a hit leaves cursor ≤ stop,
and the next stop never decreases. The kernel's UInt16 cursor must not wrap.
The model assumes legal vector loads (in particular, the short-input fallback
must be used when n < 32). These are explicit refinement preconditions. -/
inductive Trace (n : Nat) : Nat → Nat → Nat → Nat → Prop where
  | nil (c : Nat) : c ≤ n → Trace n c c 0 0
  | row {c lo stop middle final k loads rest : Nat} :
      c ≤ stop → stop ≤ n →
      Scan stop (max lo c) middle loads →
      Trace n middle final k rest →
      Trace n c final (k + 1) (loads + rest)

/-- Telescoping cost theorem for arbitrary row count and window endpoints. -/
theorem trace_charge {n first last k loads : Nat}
    (h : Trace n first last k loads) :
    first ≤ last ∧ last ≤ n ∧ first + 32 * loads ≤ last + 32 * k := by
  induction h with
  | nil c hc => omega
  | @row c lo stop middle final k loads rest hcs hsn hs ht ih =>
    have hp := scan_charge hs
    have hm : c ≤ max lo c := Nat.le_max_right _ _
    rcases ih with ⟨ha, hb, hc⟩
    constructor
    · omega
    constructor
    · exact hb
    · omega

/-- Actual loads, including all failed windows, are bounded by one terminal
load per row plus floor(n/32) full-miss continuation loads per active symbol. -/
theorem symbol_load_bound {n first last k loads : Nat}
    (h : Trace n first last k loads) : loads ≤ k + n / 32 := by
  have hc := trace_charge h
  omega

/-- Summing the symbol theorem gives total rows plus one n/32 allowance for
each active symbol. `costs` can be restricted to the active alphabet. -/
theorem alphabet_load_bound (n : Nat) (costs : List (Nat × Nat))
    (h : ∀ p ∈ costs, p.2 ≤ p.1 + n / 32) :
    (costs.map Prod.snd).sum ≤
      (costs.map Prod.fst).sum + costs.length * (n / 32) := by
  induction costs with
  | nil => simp
  | cons p ps ih =>
    have hp := h p (by simp)
    have ht := ih (by intro q hq; exact h q (by simp [hq]))
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    rw [Nat.add_mul]
    omega

/-- A realistic all-miss window of length 100 performs four loads, including
the final load at 96. Its cursor expires at 100, not at the overshoot 128. -/
example : Scan 100 0 100 4 := by
  apply Scan.miss (by decide)
  apply Scan.miss (by decide)
  apply Scan.miss (by decide)
  exact Scan.terminal (by decide)

example : Trace 100 0 100 2 4 := by
  apply Trace.row (lo := 0) (stop := 100) (middle := 100) (loads := 4) (rest := 0) (k := 1)
      (by decide) (by decide)
  · apply Scan.miss (by decide)
    apply Scan.miss (by decide)
    apply Scan.miss (by decide)
    exact Scan.terminal (by decide)
  · apply Trace.row (lo := 0) (stop := 100) (middle := 100) (loads := 0) (rest := 0) (k := 0)
        (by decide) (by decide)
    · exact Scan.empty
    · exact Trace.nil 100 (by decide)

/-- Falsifier for omitting the terminal allowance: even a one-position failed
window requires a vector load, whereas floor(1/32) is zero. This is a logical
window inside a sufficiently long input, so it does not require a short load. -/
theorem terminal_allowance_necessary :
    Scan 1 0 1 1 ∧ ¬ (1 ≤ 1 / 32) := by
  exact ⟨Scan.terminal (by decide), by decide⟩

#print axioms symbol_load_bound
#print axioms alphabet_load_bound
end JaroProbeCost
