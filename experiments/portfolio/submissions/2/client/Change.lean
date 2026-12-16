import Candidate

open Domain Candidate

namespace LimeChange

def anyRunning (ws : List Worker) : Bool :=
  ws.any (· == .running)

theorem noRecovery : ¬ Recoverable anyRunning := cannot_detect_running

theorem noDecoder :
    ¬ ∃ read : List Code → Bool, ∀ ws : List Worker, read (ws.map encode) = anyRunning ws :=
  noRecovery

theorem otherVeto :
    let a : List Worker := [.refuted, .running]
    let b : List Worker := [.refuted, .crashed]
    a.map encode = b.map encode ∧ publish a = false ∧ publish b = false ∧
      anyRunning a = true ∧ anyRunning b = false := by decide

theorem singletonCollision :
    ([.running] : List Worker).map encode = ([.crashed] : List Worker).map encode ∧
    anyRunning [.running] ≠ anyRunning [.crashed] := by decide

-- Only the blocked class splits.
inductive Report where
  | ready | needsProof | running | veto
  deriving DecidableEq, Repr

def refineReport (w : Worker) : Report :=
  if w == .running then .running else
    match encode w with
    | .ready => .ready
    | .needsProof => .needsProof
    | .blocked => .veto

def forget : Report → Code
  | .ready => .ready
  | .needsProof => .needsProof
  | .running | .veto => .blocked

def observe (rs : List Report) : Bool × Bool :=
  (decision (rs.map forget), rs.any (· == .running))

theorem forget_refine : forget ∘ refineReport = encode := by
  funext w
  cases w <;> rfl

theorem running_refine :
    (fun r : Report => r == .running) ∘ refineReport = (fun w : Worker => w == .running) := by
  funext w
  cases w <;> rfl

theorem observe_spec (ws : List Worker) :
    observe (ws.map refineReport) = (publish ws, anyRunning ws) := by
  unfold observe anyRunning
  rw [List.map_map, forget_refine, decision_spec, List.any_map, running_refine]

-- Any exact pair of readers forces the same distinctions on single reports.
theorem necessary_report {α : Type} {send : Worker → α} {read busy : List α → Bool}
    (h : Exact send read)
    (hb : ∀ ws : List Worker, busy (ws.map send) = anyRunning ws)
    {x y : Worker} (e : send x = send y) : refineReport x = refineReport y := by
  have hs (w : Worker) : busy [send w] = (w == .running) := by
    simpa [anyRunning] using hb [w]
  have hr : (x == .running) = (y == .running) := by rw [← hs, ← hs, e]
  unfold refineReport
  rw [hr, necessary h e]

def representative : Report → Worker
  | .ready => .proof
  | .needsProof => .cancelled
  | .running => .running
  | .veto => .crashed

theorem fourRequired {α : Type} {send : Worker → α} {read busy : List α → Bool}
    (h : Exact send read)
    (hb : ∀ ws : List Worker, busy (ws.map send) = anyRunning ws) :
    Function.Injective (send ∘ representative) := by
  intro a b e
  have inv (r : Report) : refineReport (representative r) = r := by cases r <;> rfl
  change send (representative a) = send (representative b) at e
  simpa only [inv] using necessary_report h hb e

-- During maintenance, each split fixes the position of one report to remove.
def Robust (ws : List Worker) : Prop :=
  publish ws = true ∧
    ∀ (l : List Worker) (w : Worker) (r : List Worker),
      ws = l ++ w :: r → publish (l ++ r) = true

-- Once a proof is seen we only need to search for a second one.
def twoReady : List Code → Bool
  | [] => false
  | c :: cs => if c == .ready then cs.contains .ready else twoReady cs

theorem twoReady_iff (cs : List Code) : twoReady cs = true ↔ 2 ≤ cs.count .ready := by
  induction cs with
  | nil => decide
  | cons c cs ih =>
    rw [twoReady, List.count_cons]
    split
    · rw [List.contains_iff_mem, ← List.count_pos_iff]
      exact Nat.succ_le_succ_iff.symm
    · exact ih

def survives (cs : List Code) : Bool :=
  decision cs && twoReady cs

theorem count_ready (ws : List Worker) :
    (ws.map encode).count .ready = ws.count .proof := by
  induction ws with
  | nil => rfl
  | cons w ws ih =>
    have e : (encode w == .ready) = (w == .proof) := by cases w <;> rfl
    rw [List.map_cons, List.count_cons, List.count_cons, ih, e]

theorem publish_iff (ws : List Worker) :
    publish ws = true ↔ ws.all permits = true ∧ 0 < ws.count .proof := by
  simp [publish, List.count_pos_iff, List.any_eq_true]

theorem survives_spec (ws : List Worker) :
    survives (ws.map encode) = true ↔ Robust ws := by
  unfold survives Robust
  rw [Bool.and_eq_true, decision_spec, twoReady_iff, count_ready]
  constructor
  · rintro ⟨now, enough⟩
    refine ⟨now, ?_⟩
    intro l w r h
    subst ws
    apply (publish_iff _).mpr
    constructor
    · have hp := ((publish_iff _).mp now).1
      simp only [List.all_append, List.all_cons, Bool.and_eq_true] at hp ⊢
      exact ⟨hp.1, hp.2.2⟩
    · rw [List.count_append, List.count_cons] at enough
      rw [List.count_append]
      rw [← Nat.add_assoc] at enough
      split at enough
      · exact Nat.le_of_succ_le_succ enough
      · exact Nat.le_trans (by decide : 1 ≤ 2) enough
  · rintro ⟨now, after⟩
    refine ⟨now, ?_⟩
    have mem := List.count_pos_iff.mp ((publish_iff _).mp now).2
    obtain ⟨l, r, h⟩ := List.append_of_mem mem
    subst ws
    have remains := ((publish_iff _).mp (after l .proof r rfl)).2
    rw [List.count_append] at remains
    rw [List.count_append, List.count_cons_self, ← Nat.add_assoc]
    exact Nat.succ_le_succ remains

def answers (ws : List Worker) : Bool × Bool := (publish ws, anyRunning ws)

theorem maintenanceCollision :
    answers [.proof] = answers [.proof, .proof] ∧
    ¬ Robust [.proof] ∧ Robust [.proof, .proof] := by
  rw [← survives_spec, ← survives_spec]
  decide

theorem sameLengthCollision :
    answers [.proof, .cancelled] = answers [.proof, .proof] ∧
    ¬ Robust [.proof, .cancelled] ∧ Robust [.proof, .proof] := by
  rw [← survives_spec, ← survives_spec]
  decide

theorem noMaintenanceDecoder :
    ¬ ∃ decode : Bool × Bool → Bool, ∀ ws, (decode (answers ws) = true ↔ Robust ws) := by
  rintro ⟨decode, h⟩
  obtain ⟨heq, no, yes⟩ := maintenanceCollision
  apply no
  rw [← h, heq]
  exact (h _).mpr yes

-- Orient the positive member of any collision on the right.
theorem collision_minimum (xs ys : List Worker) (eq : answers xs = answers ys)
    (yes : Robust ys) : 1 ≤ xs.length ∧ 2 ≤ ys.length := by
  have now : publish xs = true := (congrArg Prod.fst eq).trans yes.1
  have enough := (survives_spec ys).mpr yes
  rw [survives, Bool.and_eq_true, twoReady_iff, count_ready] at enough
  exact ⟨Nat.le_trans ((publish_iff _).mp now).2 List.count_le_length,
    Nat.le_trans enough.2 List.count_le_length⟩

#check noDecoder
#check observe_spec
#check fourRequired
#check survives_spec
#check noMaintenanceDecoder
#check collision_minimum
#print axioms noRecovery
#print axioms noDecoder
#print axioms singletonCollision
#print axioms otherVeto
#print axioms observe_spec
#print axioms necessary_report
#print axioms fourRequired
#print axioms twoReady_iff
#print axioms count_ready
#print axioms publish_iff
#print axioms survives_spec
#print axioms maintenanceCollision
#print axioms sameLengthCollision
#print axioms noMaintenanceDecoder
#print axioms collision_minimum

end LimeChange
