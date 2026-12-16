import Domain

namespace Candidate
open Domain

/-- Answers without peers and with a proof peer are FF, FT, TT respectively. -/
inductive Code where
  | blocked | needsProof | ready
  deriving DecidableEq, Repr

def encode : Worker → Code
  | .proof => .ready
  | .cancelled => .needsProof
  | .running | .crashed | .refuted => .blocked

def merge : Code → Code → Code
  | .blocked, _ | _, .blocked => .blocked
  | .needsProof, c => c
  | .ready, _ => .ready

def answer : Code → Bool
  | .ready => true
  | _ => false

def summarize (cs : List Code) : Code := cs.foldl merge .needsProof

def decision (cs : List Code) : Bool := answer (summarize cs)

def summary (ws : List Worker) : Code := summarize (ws.map encode)

theorem merge_assoc (a b c : Code) :
    merge (merge a b) c = merge a (merge b c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem merge_comm (a b : Code) : merge a b = merge b a := by
  cases a <;> cases b <;> rfl

@[simp] theorem merge_idem (a : Code) : merge a a = a := by cases a <;> rfl
@[simp] theorem merge_left (a : Code) : merge .needsProof a = a := by cases a <;> rfl
@[simp] theorem merge_right (a : Code) : merge a .needsProof = a := by cases a <;> rfl
@[simp] theorem block_left (a : Code) : merge .blocked a = .blocked := by cases a <;> rfl
@[simp] theorem block_right (a : Code) : merge a .blocked = .blocked := by cases a <;> rfl

private theorem fold_merge (cs : List Code) (a b : Code) :
    cs.foldl merge (merge a b) = merge a (cs.foldl merge b) := by
  induction cs generalizing b with
  | nil => rfl
  | cons c cs ih => simp only [List.foldl_cons, merge_assoc, ih]

theorem summarize_append (xs ys : List Code) :
    summarize (xs ++ ys) = merge (summarize xs) (summarize ys) := by
  unfold summarize
  rw [List.foldl_append, ← fold_merge, merge_right]

@[simp] theorem summarize_nil : summarize [] = .needsProof := rfl

@[simp] theorem summarize_one (c : Code) : summarize [c] = c := merge_left c

@[simp] theorem summarize_cons (c : Code) (cs : List Code) :
    summarize (c :: cs) = merge c (summarize cs) := by
  rw [← summarize_one c, ← summarize_append]
  simp

theorem summarize_perm {xs ys : List Code} (h : xs.Perm ys) :
    summarize xs = summarize ys := by
  induction h with
  | nil => rfl
  | cons c _ ih => simp only [summarize_cons, ih]
  | swap a b cs => simp only [summarize_cons, ← merge_assoc, merge_comm b a]
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

theorem summary_append (xs ys : List Worker) :
    summary (xs ++ ys) = merge (summary xs) (summary ys) := by
  simp only [summary, List.map_append, summarize_append]

@[simp] theorem summary_one (w : Worker) : summary [w] = encode w := by
  simp [summary]

/-- Classify a block by permission and proof presence. -/
private def classify (permitted hasProof : Bool) : Code :=
  if permitted then (if hasProof then .ready else .needsProof) else .blocked

private theorem classify_cons (w : Worker) (p q : Bool) :
    merge (encode w) (classify p q) =
      classify (permits w && p) ((w == .proof) || q) := by
  cases w <;> cases p <;> cases q <;> rfl

private theorem summary_spec (ws : List Worker) :
    summary ws = classify (ws.all permits) (ws.any (· == .proof)) := by
  induction ws with
  | nil => rfl
  | cons w ws ih =>
    change summarize (encode w :: ws.map encode) = _
    rw [summarize_cons, show summarize (ws.map encode) = _ from ih, classify_cons]
    rfl

theorem decision_spec (ws : List Worker) :
    decision (ws.map encode) = publish ws := by
  change answer (summary ws) = _
  rw [summary_spec, publish]
  cases ws.all permits <;> cases ws.any (· == .proof) <;> rfl

/-- The two publication experiments that characterize an entire block. -/
def profile (ws : List Worker) : Bool × Bool := (publish ws, publish (ws ++ [.proof]))

def tests (c : Code) : Bool × Bool := (answer c, answer (merge c .ready))

theorem profile_spec (ws : List Worker) : profile ws = tests (summary ws) := by
  have h (xs : List Worker) : publish xs = answer (summary xs) := (decision_spec xs).symm
  simp only [profile, h, summary_append, summary_one, tests, encode]

theorem profile_iff (xs ys : List Worker) :
    profile xs = profile ys ↔ summary xs = summary ys := by
  rw [profile_spec, profile_spec]
  cases summary xs <;> cases summary ys <;> decide

theorem summary_iff (xs ys : List Worker) :
    summary xs = summary ys ↔
      ∀ l r : List Worker, publish (l ++ xs ++ r) = publish (l ++ ys ++ r) := by
  constructor
  · intro h l r
    have e (ws : List Worker) : publish ws = answer (summary ws) := (decision_spec ws).symm
    simp only [e, summary_append, h]
  · intro h
    apply (profile_iff xs ys).mp
    unfold profile
    exact Prod.ext (by simpa using h [] []) (by simpa using h [] [.proof])

theorem encode_iff (x y : Worker) :
    encode x = encode y ↔
      ∀ l r : List Worker, publish (l ++ x :: r) = publish (l ++ y :: r) := by
  simpa using summary_iff [x] [y]

/-- An independent worker encoding with a decoder seeing only the resulting list. -/
def Exact {α : Type u} (send : Worker → α) (read : List α → Bool) : Prop :=
  ∀ ws, read (ws.map send) = publish ws

/-- Recover a worker's code from any exact decoder using at most two calls. -/
def recover {α : Type u} (read : List α → Bool) (proofCode c : α) : Code :=
  if read [c] then .ready else if read [c, proofCode] then .needsProof else .blocked

theorem recover_encode {α : Type u} {send : Worker → α} {read : List α → Bool}
    (h : Exact send read) (w : Worker) :
    recover read (send .proof) (send w) = encode w := by
  have alone : read [send w] = publish [w] := h [w]
  have paired : read [send w, send .proof] = publish [w, .proof] := h [w, .proof]
  rw [recover, alone, paired]
  cases w <;> rfl

theorem exact_iff {α : Type u} (send : Worker → α) :
    (∃ read : List α → Bool, Exact send read) ↔
      ∃ f : α → Code, ∀ w, f (send w) = encode w := by
  constructor
  · rintro ⟨read, h⟩
    exact ⟨recover read (send .proof), recover_encode h⟩
  · rintro ⟨f, hf⟩
    refine ⟨fun cs => decision (cs.map f), ?_⟩
    intro ws
    have e : f ∘ send = encode := funext hf
    simpa only [List.map_map, e] using decision_spec ws

theorem necessary {α : Type u} {send : Worker → α} {read : List α → Bool}
    (h : Exact send read) {x y : Worker} (e : send x = send y) :
    encode x = encode y := by
  rw [← recover_encode h x, ← recover_encode h y, e]

theorem lower_bound {α : Type u} {send : Worker → α} {read : List α → Bool}
    (h : Exact send read) :
    send .proof ≠ send .cancelled ∧ send .proof ≠ send .crashed ∧
      send .cancelled ≠ send .crashed := by
  exact ⟨fun e => Code.noConfusion (necessary h e),
         fun e => Code.noConfusion (necessary h e),
         fun e => Code.noConfusion (necessary h e)⟩

theorem no_bool (send : Worker → Bool) (read : List Bool → Bool) : ¬ Exact send read := by
  intro h
  have e := lower_bound h
  cases a : send .proof <;> cases b : send .cancelled <;> cases c : send .crashed <;>
    simp [a, b, c] at e

/-- A query on the raw portfolio recoverable from the whole list of codes. -/
def Recoverable {β : Type u} (q : List Worker → β) : Prop :=
  ∃ read : List Code → β, ∀ ws, read (ws.map encode) = q ws

private def representative : Code → Worker
  | .ready => .proof
  | .needsProof => .cancelled
  | .blocked => .crashed

theorem recoverable_iff {β : Type u} (q : List Worker → β) :
    Recoverable q ↔ ∀ l r : List Worker,
      q (l ++ .running :: r) = q (l ++ .crashed :: r) ∧
      q (l ++ .crashed :: r) = q (l ++ .refuted :: r) := by
  constructor
  · rintro ⟨read, h⟩ l r
    simp only [← h, List.map_append, List.map_cons, encode, and_self]
  · intro h
    refine ⟨fun cs => q (cs.map representative), ?_⟩
    have aux (ws l : List Worker) :
        q (l ++ (ws.map encode).map representative) = q (l ++ ws) := by
      induction ws generalizing l with
      | nil => rfl
      | cons w ws ih =>
        have e := ih (l ++ [representative (encode w)])
        simp only [List.append_assoc, List.singleton_append] at e
        rw [List.map_cons, List.map_cons, e]
        cases w with
        | running => exact (h l ws).1.symm
        | refuted => exact (h l ws).2
        | _ => rfl
    intro ws
    exact aux ws []

theorem cannot_detect_running : ¬ Recoverable (fun ws => ws.any (· == .running)) := by
  intro h
  have e := ((recoverable_iff _).mp h [] []).1
  contradiction

theorem cannot_detect_refuted : ¬ Recoverable (fun ws => ws.any (· == .refuted)) := by
  intro h
  have e := ((recoverable_iff _).mp h [] []).2
  contradiction

/-- If both diagnostics are required alongside publication, all five states matter. -/
theorem joint_distinction {α : Type u} {send : Worker → α}
    {read running refuted : List α → Bool} (h : Exact send read)
    (hr : ∀ ws : List Worker, running (ws.map send) = ws.any (· == .running))
    (hf : ∀ ws : List Worker, refuted (ws.map send) = ws.any (· == .refuted))
    {x y : Worker} (e : send x = send y) : x = y := by
  have p := necessary h e
  have r : [x].any (· == .running) = [y].any (· == .running) := by
    rw [← hr, ← hr]
    simp [e]
  have f : [x].any (· == .refuted) = [y].any (· == .refuted) := by
    rw [← hf, ← hf]
    simp [e]
  cases x <;> cases y <;> first | rfl | contradiction

/-- Exact, case-sensitive vocabulary of the JSON workers array. -/
def token : Worker → String
  | .proof => "proof"
  | .cancelled => "cancelled"
  | .running => "running"
  | .crashed => "crashed"
  | .refuted => "refuted"

def parseWorker : String → Option Worker
  | "proof" => some .proof
  | "cancelled" => some .cancelled
  | "running" => some .running
  | "crashed" => some .crashed
  | "refuted" => some .refuted
  | _ => none

/-- Apply after extracting a JSON array of strings. Unknown tokens are errors. -/
def evaluate (workers : List String) : Option Bool := do
  let ws ← workers.mapM parseWorker
  return decision (ws.map encode)

@[simp] theorem parse_token (w : Worker) : parseWorker (token w) = some w := by
  cases w <;> rfl

theorem evaluate_spec (ws : List Worker) :
    evaluate (ws.map token) = some (publish ws) := by
  have parsed : (ws.map token).mapM parseWorker = some ws := by
    induction ws with
    | nil => rfl
    | cons w ws ih => simp [List.mapM_cons, ih]
  unfold evaluate
  rw [parsed]
  exact congrArg some (decision_spec ws)

theorem proof_cancelled : decision ([.proof, .cancelled].map encode) = true := rfl
theorem proof_crashed : decision ([.proof, .crashed].map encode) = false := rfl
theorem empty : decision [] = false := rfl

example : evaluate ["proof", "cancelled"] = some true := by decide
example : evaluate ["proof", "crashed"] = some false := by decide
example : evaluate ["proof", "unknown"] = none := by decide
example : decision ([.cancelled, .cancelled].map encode) = false := rfl
example : decision ([.proof, .proof].map encode) = true := rfl
example : decision ([.proof, .running].map encode) = false := rfl
example : decision ([.proof, .refuted].map encode) = false := rfl

end Candidate
