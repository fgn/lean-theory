import TheoryLab.Observers

/-! A snapshot has one entry per registered checker. A proof here is already
    independently validated, final and scope-correct. No event log assumption. -/
namespace TheoryLab.Publication

inductive Worker where
  | running | crashed | refuted | cancelled | proof
  deriving DecidableEq, Repr

open Worker

def acceptable : Worker → Bool
  | proof | cancelled => true
  | _ => false

def publish (ws : List Worker) : Bool :=
  ws.all acceptable && ws.any (· == proof)

def waiting (ws : List Worker) : Bool := ws.any (· == running)

theorem publish_iff (ws : List Worker) :
    publish ws = true ↔ (∀ w ∈ ws, w = proof ∨ w = cancelled) ∧ proof ∈ ws := by
  have yes : ∀ w, acceptable w = true ↔ w = proof ∨ w = cancelled := by
    intro w
    cases w <;> decide
  simp [publish, List.all_eq_true, List.any_eq_true, yes]

theorem veto (ws : List Worker) (w : Worker) (hw : w ∈ ws)
    (bad : w = crashed ∨ w = refuted ∨ w = running) : publish ws = false := by
  cases h : publish ws with
  | false => rfl
  | true =>
    have a := ((publish_iff ws).mp h).1 w hw
    rcases bad with rfl | rfl | rfl <;> simp at a

inductive Decision where
  | blocked | cancelled | proof
  deriving DecidableEq, Repr

def decision : Worker → Decision
  | proof => .proof
  | cancelled => .cancelled
  | _ => .blocked

inductive View where
  | waiting | veto | cancelled | proof
  deriving DecidableEq, Repr

def view : Worker → View
  | running => .waiting
  | crashed | refuted => .veto
  | cancelled => .cancelled
  | proof => .proof

def eraseWait : View → Decision
  | .proof => .proof
  | .cancelled => .cancelled
  | _ => .blocked

theorem erase_view (x : Worker) : eraseWait (view x) = decision x := by
  cases x <;> rfl

def publishFrom (ds : List Decision) : Bool :=
  ds.all (· != .blocked) && ds.any (· == .proof)

theorem publish_map (ws : List Worker) : publishFrom (ws.map decision) = publish ws := by
  have a : (fun x => decision x != .blocked) = acceptable := by
    funext w
    cases w <;> rfl
  have b : (fun x => decision x == .proof) = (fun x => x == proof) := by
    funext w
    cases w <;> rfl
  simp only [publishFrom, publish, List.all_map, List.any_map, Function.comp_def, a, b]

theorem waiting_map (ws : List Worker) :
    (ws.map view).any (· == .waiting) = waiting ws := by
  have a : (fun x => view x == .waiting) = (fun x => x == running) := by
    funext w
    cases w <;> rfl
  simp only [waiting, List.any_map, Function.comp_def, a]

def release : Family Worker (List Worker) where
  Answer _ := Bool
  ask peers x := publish (x :: peers)

def progress : Family Worker (List Worker) where
  Answer _ := Bool
  ask peers x := waiting (x :: peers)

theorem three : release.Minimal decision := by
  intro x y
  constructor
  · intro e peers
    change publish (x :: peers) = publish (y :: peers)
    rw [← publish_map, ← publish_map, List.map_cons, List.map_cons, e]
  · intro h
    have a : publish [x, proof] = publish [y, proof] := h [proof]
    have b : publish [x, cancelled] = publish [y, cancelled] := h [cancelled]
    cases x <;> cases y <;> first | rfl | contradiction | simp [publish, acceptable] at a b

theorem four : (release.plus progress).Minimal view := by
  intro x y
  rw [release.same_plus]
  constructor
  · intro e
    refine ⟨(three x y).mp (by rw [← erase_view, ← erase_view, e]), ?_⟩
    intro peers
    change waiting (x :: peers) = waiting (y :: peers)
    rw [← waiting_map, ← waiting_map, List.map_cons, List.map_cons, e]
  · rintro ⟨a, b⟩
    have d := (three x y).mpr a
    have w : waiting [x] = waiting [y] := b []
    cases x <;> cases y <;> first | rfl | simp [decision, waiting] at d w

theorem progress_lost : ¬ progress.Adequate decision := by
  intro h
  have e : waiting [running] = waiting [crashed] := h running crashed rfl []
  contradiction

theorem strict_extension :
    release.compress running = release.compress crashed ∧
    (release.plus progress).compress running ≠ (release.plus progress).compress crashed := by
  apply release.strict progress running crashed ((three _ _).mp rfl)
  intro h
  have e : waiting [running] = waiting [crashed] := h []
  contradiction

/-- A new requirement to explain why publication failed splits the veto case. -/
def mathematicalVeto : Family Worker Unit where
  Answer _ := Bool
  ask _ x := x == refuted

theorem diagnosis_lost : ¬ mathematicalVeto.Adequate view := by
  intro h
  have e : (crashed == refuted) = (refuted == refuted) := h crashed refuted rfl ()
  contradiction

end TheoryLab.Publication
