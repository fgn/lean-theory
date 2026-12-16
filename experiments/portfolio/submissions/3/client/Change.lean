import Candidate
open Domain Candidate

namespace AshChange

def running (ws : List Worker) : Bool := ws.any (· == .running)
def answers (ws : List Worker) : Bool × Bool := (publish ws, running ws)

theorem veto_collision :
    [Worker.refuted, .running].map encode = [Worker.refuted, .crashed].map encode ∧
    answers [.refuted, .running] = (false, true) ∧
    answers [.refuted, .crashed] = (false, false) := by
  exact ⟨rfl, rfl, rfl⟩

theorem impossible :
    ¬ ∃ test : List Code → Bool, ∀ ws, test (ws.map encode) = running ws := by
  rintro ⟨test, h⟩
  have one : ∃ read : Code → Bool, ∀ w : Worker, read (encode w) = (w == .running) := by
    refine ⟨fun c => test [c], ?_⟩
    intro w
    simpa [running] using h [w]
  have bad := ((observation_iff (fun w => w == .running)).mp one).1
  contradiction

-- Retain the old code and split its blocked case.
inductive Tag where
  | neutral | ready | running | veto
  deriving DecidableEq, Repr

def splitCode (c : Code) (r : Bool) : Tag :=
  match c with
  | .neutral => .neutral
  | .ready => .ready
  | .blocked => if r then .running else .veto

def encode4 (w : Worker) : Tag := splitCode (encode w) (w == .running)

def forget : Tag → Code
  | .neutral => .neutral
  | .ready => .ready
  | .running | .veto => .blocked

def test4 (ts : List Tag) : Bool × Bool :=
  (run (ts.map forget), ts.any (· == .running))

theorem repaired (ws : List Worker) : test4 (ws.map encode4) = answers ws := by
  have old : forget ∘ encode4 = encode := by
    funext w
    cases w <;> rfl
  have seen : (fun t : Tag => t == .running) ∘ encode4 =
      (fun w : Worker => w == .running) := by
    funext w
    cases w <;> rfl
  unfold test4 answers running
  rw [List.map_map, old, correct, List.any_map, seen]

def exampleWorker : Tag → Worker
  | .neutral => .cancelled
  | .ready => .proof
  | .running => .running
  | .veto => .crashed

-- Every pair-valued test must distinguish four individual reports.
theorem four_required {α : Type _} (tag : Worker → α) (test : List α → Bool × Bool)
    (ok : ∀ ws, test (ws.map tag) = answers ws) :
    Function.Injective (fun t => tag (exampleWorker t)) := by
  obtain ⟨read, h⟩ := (supports_iff tag).mp
    ⟨fun ts => (test ts).1, fun ws => congrArg Prod.fst (ok ws)⟩
  let decode := fun a => splitCode (read a) (test [a]).2
  have left : ∀ t, decode (tag (exampleWorker t)) = t := by
    intro t
    have single : test [tag (exampleWorker t)] = answers [exampleWorker t] :=
      ok [exampleWorker t]
    unfold decode
    rw [h, single]
    cases t <;> rfl
  intro t u heq
  exact (left t).symm.trans ((congrArg decode heq).trans (left u))

#check impossible
#check repaired
#check four_required
#print axioms veto_collision
#print axioms impossible
#print axioms repaired
#print axioms four_required

-- Removing one position means retaining its prefix and suffix, even for duplicates.
def survives (ws : List Worker) : Prop :=
  publish ws = true ∧
  ∀ (l : List Worker) (w : Worker) (r : List Worker),
    ws = l ++ w :: r → publish (l ++ r) = true

def reserve (cs : List Code) : Bool :=
  run cs && decide (2 ≤ cs.countP (· == .ready))

theorem publish_count (ws : List Worker) :
    publish ws = true ↔ ws.all permits = true ∧ 0 < ws.countP (· == .proof) := by
  simp [publish, List.countP_pos_iff, List.any_eq_true]

theorem reserve_correct (ws : List Worker) :
    reserve (ws.map encode) = true ↔ survives ws := by
  have count : (fun c : Code => c == .ready) ∘ encode =
      (fun w : Worker => w == .proof) := by
    funext w
    cases w <;> rfl
  unfold reserve survives
  rw [Bool.and_eq_true, decide_eq_true_eq, correct, List.countP_map, count]
  constructor
  · rintro ⟨now, enough⟩
    refine ⟨now, ?_⟩
    rintro l w r rfl
    have allowed := ((publish_count _).mp now).1
    rw [List.all_append, List.all_cons, Bool.and_eq_true, Bool.and_eq_true] at allowed
    rw [publish_count, List.all_append, Bool.and_eq_true, List.countP_append]
    refine ⟨⟨allowed.1, allowed.2.2⟩, ?_⟩
    rw [List.countP_append, List.countP_cons] at enough
    split at enough <;> omega
  · rintro ⟨now, after⟩
    refine ⟨now, ?_⟩
    obtain ⟨w, hw, proof⟩ := List.countP_pos_iff.mp ((publish_count _).mp now).2
    obtain ⟨l, r, rfl⟩ := List.append_of_mem hw
    have other := ((publish_count _).mp (after l w r rfl)).2
    rw [List.countP_append] at other
    rw [List.countP_append, List.countP_cons, ite_eq_left proof]
    omega

theorem same_length_collision :
    answers [.proof, .cancelled] = answers [.proof, .proof] ∧
    ¬ survives [.proof, .cancelled] ∧ survives [.proof, .proof] := by
  rw [← reserve_correct, ← reserve_correct]
  decide

theorem no_pair_decoder :
    ¬ ∃ test : Bool × Bool → Bool, ∀ ws, test (answers ws) = true ↔ survives ws := by
  rintro ⟨test, h⟩
  obtain ⟨same, bad, good⟩ := same_length_collision
  apply bad
  rw [← h, same, h]
  exact good

#check reserve_correct
#check no_pair_decoder
#print axioms reserve_correct
#print axioms same_length_collision
#print axioms no_pair_decoder

end AshChange
