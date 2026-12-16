import Candidate

open Candidate Domain

namespace CedarChange

def anyRunning (ws : List Worker) : Bool := ws.any (· == .running)

theorem noRunningDecoder :
    ¬ ∃ d : List Code → Bool, ∀ ws, d (ws.map encode) = anyRunning ws := by
  rintro ⟨d, hd⟩
  have bad : true = false := (hd [.running]).symm.trans (hd [.crashed])
  contradiction

theorem vetoCollision :
    [Worker.running, .refuted].map encode = [Worker.crashed, .refuted].map encode ∧
    publish [.running, .refuted] = false ∧ publish [.crashed, .refuted] = false ∧
    anyRunning [.running, .refuted] ≠ anyRunning [.crashed, .refuted] := by decide

inductive Detail where
  | proof | cancelled | running | otherBlocker
  deriving DecidableEq

def enrich : Worker → Detail
  | .proof => .proof
  | .cancelled => .cancelled
  | .running => .running
  | .crashed | .refuted => .otherBlocker

def forget : Detail → Code
  | .proof => .proof
  | .cancelled => .cancelled
  | .running | .otherBlocker => .blocked

def recover (xs : List Detail) : Bool × Bool :=
  (run (xs.map forget), xs.any (· == .running))

theorem recover_correct (ws : List Worker) :
    recover (ws.map enrich) = (publish ws, anyRunning ws) := by
  have h : forget ∘ enrich = encode := by funext w; cases w <;> rfl
  have g : (fun x : Detail => x == .running) ∘ enrich = (fun w : Worker => w == .running) := by
    funext w
    cases w <;> rfl
  simp only [recover, List.map_map, List.any_map, h, g, run_correct, anyRunning]

theorem refines_both {α : Type} (e : Worker → α) (d : List α → Bool × Bool)
    (hd : ∀ ws, d (ws.map e) = (publish ws, anyRunning ws))
    {x y : Worker} (h : e x = e y) : enrich x = enrich y := by
  have old := Candidate.refines e (fun cs => (d cs).1) (fun ws => congrArg Prod.fst (hd ws)) h
  have active : anyRunning [x] = anyRunning [y] := by
    apply congrArg Prod.snd (a₁ := (publish [x], anyRunning [x])) (a₂ := (publish [y], anyRunning [y]))
    rw [← hd, ← hd, List.map_cons, List.map_cons, h]
  revert old active
  cases x <;> cases y <;> decide

#check noRunningDecoder
#check recover_correct
#check refines_both
#print axioms noRunningDecoder
#print axioms vetoCollision
#print axioms recover_correct
#print axioms refines_both

/-- Permission now, and after deleting any one occurrence. -/
def robust (ws : List Worker) : Prop :=
  publish ws = true ∧
  ∀ (l : List Worker) (w : Worker) (r : List Worker), ws = l ++ w :: r → publish (l ++ r) = true

def withdrawalTest (cs : List Code) : Bool := run cs && decide (2 ≤ cs.count .proof)

theorem withdrawal_correct (ws : List Worker) :
    withdrawalTest (ws.map encode) = true ↔ robust ws := by
  rw [withdrawalTest, Bool.and_eq_true, decide_eq_true_eq, run_correct, robust]
  refine and_congr_right fun hp => ?_
  obtain ⟨p, b⟩ := (run_iff _).mp ((run_correct ws).trans hp)
  constructor
  · intro hc l w r eq
    rw [← run_correct, run_iff]
    rw [eq, List.map_append, List.map_cons] at hc b
    rw [List.map_append]
    constructor
    · rw [← List.count_pos_iff]
      simp only [List.count_append, List.count_cons] at hc ⊢
      split at hc <;> omega
    · simp only [List.mem_append, List.mem_cons] at b ⊢
      exact fun t => b (t.imp_right Or.inr)
  · intro h
    obtain ⟨w, hw, he⟩ := List.mem_map.mp p
    obtain ⟨l, r, eq⟩ := List.append_of_mem hw
    have hm := ((run_iff _).mp ((run_correct _).trans (h l w r eq))).1
    rw [← List.count_pos_iff] at hm
    rw [eq, List.map_append, List.map_cons, he]
    simp only [List.map_append, List.count_append, List.count_cons, beq_self_eq_true, ite_true] at hm ⊢
    omega

theorem aggregateCollision :
    (publish [.proof], anyRunning [.proof]) =
      (publish [.proof, .proof], anyRunning [.proof, .proof]) ∧
    ¬robust [.proof] ∧ robust [.proof, .proof] := by
  rw [← withdrawal_correct, ← withdrawal_correct]
  decide

theorem sameLengthCollision :
    (publish [.proof, .cancelled], anyRunning [.proof, .cancelled]) =
      (publish [.proof, .proof], anyRunning [.proof, .proof]) ∧
    ¬robust [.proof, .cancelled] ∧ robust [.proof, .proof] := by
  rw [← withdrawal_correct, ← withdrawal_correct]
  decide

#check withdrawal_correct
#check aggregateCollision
#check sameLengthCollision
#print axioms withdrawal_correct
#print axioms aggregateCollision
#print axioms sameLengthCollision
end CedarChange
