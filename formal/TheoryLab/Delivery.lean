import TheoryLab.Publication

/-!
Events describe delivery, not physical order. One slot, already keyed by
run, scope and worker. An acknowledgement includes successful termination.
All sequences are admitted, including inconsistent reports. A crash or
validated refutation is sticky. A returned worker may lack evidence, and
a signed result may arrive late. Proposals do not authorize anything.
-/
namespace TheoryLab.Delivery
open Publication

inductive Event where
  | proposed | validated | refuted | returned | ack | crashed
  deriving DecidableEq, Repr

structure Facts where
  proposed : Bool := false
  validated : Bool := false
  refuted : Bool := false
  returned : Bool := false
  ack : Bool := false
  crashed : Bool := false
  deriving DecidableEq, Repr

def ingest (s : Facts) : Event → Facts
  | .proposed => {s with proposed := true}
  | .validated => {s with validated := true}
  | .refuted => {s with refuted := true}
  | .returned => {s with returned := true}
  | .ack => {s with ack := true}
  | .crashed => {s with crashed := true}

theorem duplicate (s : Facts) (e : Event) : ingest (ingest s e) e = ingest s e := by
  cases e <;> rfl

theorem swap (s : Facts) (e f : Event) : ingest (ingest s e) f = ingest (ingest s f) e := by
  cases e <;> cases f <;> rfl

theorem reorder (s : Facts) (xs ys : List Event) (h : xs.Perm ys) :
    xs.foldl ingest s = ys.foldl ingest s := by
  induction h generalizing s with
  | nil => rfl
  | cons _ _ ih => exact ih _
  | swap x y l => simp only [List.foldl_cons, swap s y x]
  | trans _ _ left right => exact (left s).trans (right s)

/-- This policy is a projection. The evidence need not disappear after a crash. -/
def snapshot (s : Facts) : View :=
  if !(s.returned || s.ack || s.crashed) then .waiting
  else if s.crashed || s.refuted then .veto
  else if s.validated then .proof
  else if s.ack then .cancelled
  else .veto

def current : Family Facts Unit where
  Answer _ := View
  ask _ := snapshot

def live := current.future ingest

theorem insufficient : ¬ live.Adequate snapshot := by
  intro h
  have e : snapshot (ingest {} .returned) =
      snapshot (ingest {validated := true} .returned) :=
    h {} {validated := true} rfl ([.returned], ())
  contradiction

theorem late_crash :
    let s : Facts := {returned := true, validated := true}
    snapshot s = .proof ∧ snapshot (ingest s .crashed) = .veto ∧
    (ingest s .crashed).validated = true := by decide

inductive Memory where
  | openEmpty | openProof | openVeto | failed | awaitingEvidence | cancelled | proof
  deriving DecidableEq, Repr

def summarize (s : Facts) : Memory :=
  if s.crashed then .failed
  else if s.returned || s.ack then
    if s.refuted then .failed
    else if s.validated then .proof
    else if s.ack then .cancelled
    else .awaitingEvidence
  else if s.refuted then .openVeto
  else if s.validated then .openProof
  else .openEmpty

def read : Memory → View
  | .openEmpty | .openProof | .openVeto => .waiting
  | .failed | .awaitingEvidence => .veto
  | .cancelled => .cancelled
  | .proof => .proof

def update (m : Memory) (e : Event) : Memory :=
  match e, m with
  | .crashed, _ | _, .failed => .failed
  | .proposed, _ => m
  | .refuted, .openEmpty | .refuted, .openProof | .refuted, .openVeto => .openVeto
  | .refuted, _ => .failed
  | .validated, .openEmpty => .openProof
  | .validated, .openVeto => .openVeto
  | .validated, .openProof => .openProof
  | .validated, _ => .proof
  | .ack, .openVeto | .returned, .openVeto => .failed
  | .ack, .openProof | .returned, .openProof | .ack, .proof => .proof
  | .ack, _ => .cancelled
  | .returned, .openEmpty => .awaitingEvidence
  | .returned, _ => m

theorem agrees (s : Facts) : read (summarize s) = snapshot s := by
  rcases s with ⟨p,v,r,t,a,c⟩
  cases c <;> cases a <;> cases t <;> cases r <;> cases v <;> rfl

theorem step (s : Facts) (e : Event) :
    summarize (ingest s e) = update (summarize s) e := by
  rcases s with ⟨p,v,r,t,a,c⟩
  cases e <;> cases c <;> cases a <;> cases t <;> cases r <;> cases v <;> rfl

theorem replay (s : Facts) (es : List Event) :
    summarize (es.foldl ingest s) = es.foldl update (summarize s) := by
  induction es generalizing s with
  | nil => rfl
  | cons e es ih => rw [List.foldl_cons, List.foldl_cons, ih, step]

/-- Every pair is separated by the present or one hypothetical delivery. -/
theorem probes (m n : Memory) (a : read m = read n)
    (b : read (update m .ack) = read (update n .ack)) : m = n := by
  cases m <;> cases n <;> first | rfl | contradiction

theorem seven : live.Minimal summarize := by
  intro x y
  constructor
  · intro eq
    rintro ⟨es, _⟩
    change snapshot _ = snapshot _
    rw [← agrees, ← agrees, replay, replay, eq]
  · intro h
    apply probes
    · rw [agrees, agrees]
      exact h ([], ())
    · rw [← step, ← step, agrees, agrees]
      exact h ([.ack], ())

theorem reachable : Function.Surjective summarize := by
  intro m
  cases m
  · exact ⟨{}, rfl⟩
  · exact ⟨{validated := true}, rfl⟩
  · exact ⟨{refuted := true}, rfl⟩
  · exact ⟨{crashed := true}, rfl⟩
  · exact ⟨{returned := true}, rfl⟩
  · exact ⟨{ack := true}, rfl⟩
  · exact ⟨{returned := true, validated := true}, rfl⟩

end TheoryLab.Delivery
