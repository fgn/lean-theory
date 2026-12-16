import Candidate

open Domain Candidate

namespace Birch

-- The two bits are publication and waiting, in this order.
abbrev Answers := Bool × Bool

def oracle (ws : List Worker) : Answers :=
  (publish ws, ws.any (· == .running))

def readout (c : Code) : Answers := (allows c, pending c)

theorem read_block (ws : List Worker) : readout (block ws) = oracle ws :=
  Prod.ext (correct ws).2.1 (correct ws).2.2

-- One worker with an arbitrary finite collection of peers.
theorem one_worker (w : Worker) (ws : List Worker) :
    readout (join (encode w) (block ws)) = oracle (w :: ws) := by
  rw [← cons, read_block]

theorem proof_cancelled :
    readout (join (encode .proof) (block [.cancelled])) = (true, false) := by
  rw [one_worker]
  rfl

theorem proof_crashed :
    readout (join (encode .proof) (block [.crashed])) = (false, false) := by
  rw [one_worker]
  rfl

-- Chunks use the existing code type. The coordinator receives two codes.
def merge : Code → Code → Code := join

theorem block_append (xs ys : List Worker) :
    block (xs ++ ys) = merge (block xs) (block ys) := by
  unfold merge
  induction xs with
  | nil =>
    change block ys = join .neutral (block ys)
    exact (identity _).symm
  | cons w xs ih =>
    rw [List.cons_append, cons, cons w xs, ih, assoc]

theorem merge_correct (xs ys : List Worker) :
    readout (merge (block xs) (block ys)) = oracle (xs ++ ys) := by
  rw [← block_append, read_block]

-- Publication alone sees just three states, represented by
-- (already publishes, permits a proof). The two veto codes coincide here.
theorem publication_probes (a b : Code)
    (now : allows (merge a (block [])) = allows (merge b (block [])))
    (later : allows (merge a (block [.proof])) = allows (merge b (block [.proof]))) :
    allows a = allows b ∧ clear a = clear b := by
  cases a <;> cases b <;> first | exact ⟨rfl, rfl⟩ | contradiction

theorem publication_minimal (xs ys : List Worker) :
    (allows (block xs) = allows (block ys) ∧ clear (block xs) = clear (block ys)) ↔
      ∀ zs, publish (xs ++ zs) = publish (ys ++ zs) := by
  have step (us vs : List Worker) : allows (merge (block us) (block vs)) = publish (us ++ vs) :=
    congrArg Prod.fst (merge_correct us vs)
  constructor
  · rintro ⟨ha, hc⟩ zs
    rw [← step, ← step ys]
    unfold merge
    rw [(read_join _ _).2.1, (read_join (block ys) _).2.1, ha, hc]
  · intro h
    apply publication_probes <;> rw [step, step, h]

def collect (chunks : List Code) : Code := chunks.foldr merge .neutral

theorem collect_block (chunks : List (List Worker)) :
    collect (chunks.map block) = block chunks.flatten := by
  induction chunks with
  | nil => rfl
  | cons xs rest ih =>
    change merge (block xs) (collect (rest.map block)) = block (xs ++ rest.flatten)
    rw [ih, block_append]

theorem collect_correct (chunks : List (List Worker)) :
    readout (collect (chunks.map block)) = oracle chunks.flatten := by
  rw [collect_block, read_block]

-- Try treating the two current answers as the entire summary.
theorem collision :
    oracle [] = oracle [.crashed] ∧
    oracle ([] ++ [.proof]) ≠ oracle ([.crashed] ++ [.proof]) := by
  decide

theorem answers_insufficient :
    ¬ ∃ combine : Answers → Answers → Answers,
      ∀ xs ys, combine (oracle xs) (oracle ys) = oracle (xs ++ ys) := by
  rintro ⟨combine, h⟩
  apply collision.2
  rw [← h, ← h [.crashed], collision.1]

-- Two suffix probes suffice to distinguish any two codes.
theorem probes (a b : Code)
    (now : readout (merge a (block [])) = readout (merge b (block [])))
    (later : readout (merge a (block [.proof])) = readout (merge b (block [.proof]))) :
    a = b := by
  cases a <;> cases b <;> first | rfl | contradiction

theorem minimal (xs ys : List Worker) :
    block xs = block ys ↔ ∀ zs, oracle (xs ++ zs) = oracle (ys ++ zs) := by
  constructor
  · intro h zs
    rw [← merge_correct, ← merge_correct ys, h]
  · intro h
    apply probes <;> rw [merge_correct, merge_correct, h]

theorem two_sided (xs ys : List Worker) :
    block xs = block ys ↔
      ∀ us vs, oracle (us ++ xs ++ vs) = oracle (us ++ ys ++ vs) := by
  constructor
  · intro h us vs
    apply (minimal _ _).mp _ vs
    rw [block_append, block_append, h]
  · intro h
    exact (minimal _ _).mpr (h [])

-- Four singleton chunks realize all four codes.
def representative : Code → List Worker
  | .neutral => [.cancelled]
  | .proof => [.proof]
  | .veto => [.crashed]
  | .pending => [.running]

theorem realized (a : Code) : block (representative a) = a := by
  cases a <;> rfl

-- Even a decoder allowed to see the raw suffix must retain four distinct
-- summary values. A decoder which first summarizes the suffix is a special case.
theorem lower_bound {S : Type} (summarize : List Worker → S)
    (decode : S → List Worker → Answers)
    (valid : ∀ xs zs, decode (summarize xs) zs = oracle (xs ++ zs)) :
    Function.Injective (fun c => summarize (representative c)) := by
  intro a b hab
  change summarize (representative a) = summarize (representative b) at hab
  have heq : block (representative a) = block (representative b) := by
    apply (minimal _ _).mpr
    intro zs
    rw [← valid, ← valid (representative b), hab]
  rwa [realized, realized] at heq

-- Boundary cases. Pending takes priority even when publication is impossible.
theorem boundary :
    readout (collect []) = (false, false) ∧
    readout (merge (block []) (block [])) = (false, false) ∧
    readout (merge (block [.proof]) (block [])) = (true, false) ∧
    readout (merge (block []) (block [.proof])) = (true, false) ∧
    readout (merge (block [.refuted]) (block [.proof])) = (false, false) ∧
    readout (merge (block [.proof]) (block [.crashed])) = (false, false) ∧
    readout (merge (block [.crashed]) (block [.running])) = (false, true) ∧
    readout (merge (block [.running]) (block [.refuted])) = (false, true) := by
  decide

#check one_worker
#check merge_correct
#check publication_minimal
#check collect_correct
#check answers_insufficient
#check minimal
#check two_sided
#check lower_bound
#print axioms Birch.one_worker
#print axioms Birch.proof_cancelled
#print axioms Birch.proof_crashed
#print axioms Birch.merge_correct
#print axioms Birch.publication_minimal
#print axioms Birch.collect_correct
#print axioms Birch.answers_insufficient
#print axioms Birch.minimal
#print axioms Birch.two_sided
#print axioms Birch.lower_bound
#print axioms Birch.boundary

end Birch
