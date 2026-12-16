import Domain

namespace Candidate
open Domain

/-- A summary for any block of workers, including the empty block. -/
inductive Code where
  | neutral | ready | blocked
  deriving DecidableEq, Repr

def encode : Worker → Code
  | .proof => .ready
  | .cancelled => .neutral
  | .running | .crashed | .refuted => .blocked

/-- The maximum in neutral < ready < blocked. -/
def merge : Code → Code → Code
  | .blocked, _ | _, .blocked => .blocked
  | .ready, _ | _, .ready => .ready
  | .neutral, .neutral => .neutral

def accept : Code → Bool
  | .ready => true
  | _ => false

def summarize (cs : List Code) : Code := cs.foldl merge .neutral

def run (cs : List Code) : Bool := accept (summarize cs)

def block (ws : List Worker) : Code := summarize (ws.map encode)

@[simp] theorem neutral_merge (c : Code) : merge .neutral c = c := by cases c <;> rfl
@[simp] theorem merge_neutral (c : Code) : merge c .neutral = c := by cases c <;> rfl
@[simp] theorem blocked_merge (c : Code) : merge .blocked c = .blocked := by cases c <;> rfl
@[simp] theorem merge_blocked (c : Code) : merge c .blocked = .blocked := by cases c <;> rfl
@[simp] theorem merge_self (c : Code) : merge c c = c := by cases c <;> rfl

theorem merge_comm (a b : Code) : merge a b = merge b a := by
  cases a <;> cases b <;> rfl

theorem merge_assoc (a b c : Code) :
    merge (merge a b) c = merge a (merge b c) := by
  cases a <;> cases b <;> cases c <;> rfl

@[simp] theorem summarize_nil : summarize [] = .neutral := rfl

private theorem foldl_merge (cs : List Code) (a b : Code) :
    cs.foldl merge (merge a b) = merge a (cs.foldl merge b) := by
  induction cs generalizing b with
  | nil => rfl
  | cons c cs ih => rw [List.foldl_cons, List.foldl_cons, merge_assoc, ih]

theorem resume (cs : List Code) (a : Code) :
    cs.foldl merge a = merge a (summarize cs) := by
  simpa only [merge_neutral, summarize] using foldl_merge cs a .neutral

@[simp] theorem summarize_cons (c : Code) (cs : List Code) :
    summarize (c :: cs) = merge c (summarize cs) := by
  change cs.foldl merge (merge .neutral c) = _
  rw [neutral_merge, resume]

theorem summarize_append (cs ds : List Code) :
    summarize (cs ++ ds) = merge (summarize cs) (summarize ds) := by
  unfold summarize
  rw [List.foldl_append]
  exact resume ds _

theorem summarize_perm {cs ds : List Code} (h : cs.Perm ds) :
    summarize cs = summarize ds := by
  induction h with
  | nil => rfl
  | cons c _ ih => rw [summarize_cons, summarize_cons, ih]
  | swap a b cs => simp only [summarize_cons, ← merge_assoc, merge_comm b a]
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

@[simp] theorem block_nil : block [] = .neutral := rfl

@[simp] theorem block_cons (w : Worker) (ws : List Worker) :
    block (w :: ws) = merge (encode w) (block ws) :=
  summarize_cons _ _

theorem block_stream (ws : List Worker) :
    block ws = ws.foldl (fun acc w => merge acc (encode w)) .neutral :=
  List.foldl_map

theorem block_append (xs ys : List Worker) :
    block (xs ++ ys) = merge (block xs) (block ys) := by
  unfold block
  rw [List.map_append, summarize_append]

theorem block_perm {xs ys : List Worker} (h : xs.Perm ys) : block xs = block ys :=
  summarize_perm (h.map encode)

theorem summarize_grouped (parts : List (List Code)) :
    summarize (parts.map summarize) = summarize parts.flatten := by
  induction parts with
  | nil => rfl
  | cons xs parts ih =>
    rw [List.map_cons, summarize_cons, ih, List.flatten_cons, summarize_append]

theorem grouped (parts : List (List Worker)) :
    summarize (parts.map block) = block parts.flatten := by
  unfold block
  simpa only [List.map_flatten, List.map_map, Function.comp_def] using
    summarize_grouped (parts.map (List.map encode))

theorem block_spec (ws : List Worker) :
    block ws = if ws.all permits then
      if ws.any (· == .proof) then .ready else .neutral
    else .blocked := by
  induction ws with
  | nil => rfl
  | cons w ws ih =>
    rw [block_cons, ih, List.all_cons, List.any_cons]
    cases ws.all permits <;> cases ws.any (· == .proof) <;> cases w <;> rfl

theorem accept_block (ws : List Worker) : accept (block ws) = publish ws := by
  rw [block_spec, publish]
  cases ws.all permits <;> cases ws.any (· == .proof) <;> rfl

theorem correct (ws : List Worker) : run (ws.map encode) = publish ws :=
  accept_block ws

theorem grouped_correct (parts : List (List Worker)) :
    run (parts.map block) = publish parts.flatten := by
  rw [run, grouped, accept_block]

/-- Recover any block from its verdict alone and its verdict with one extra proof. -/
def recover (alone withProof : Bool) : Code :=
  if alone then .ready else if withProof then .neutral else .blocked

theorem recover_block (xs : List Worker) :
    recover (publish xs) (publish (xs ++ [.proof])) = block xs := by
  rw [← accept_block, ← accept_block, block_append]
  cases block xs <;> rfl

/-- Every exact compositional summary maps to Code, preserving merges on its image.
    No algebraic laws are needed on unused elements of α. -/
theorem factor {α : Type _} (pack : List Worker → α)
    (join : α → α → α) (finish : α → Bool)
    (cat : ∀ xs ys, pack (xs ++ ys) = join (pack xs) (pack ys))
    (ok : ∀ xs, finish (pack xs) = publish xs) :
    ∃ read : α → Code, (∀ xs, read (pack xs) = block xs) ∧
      ∀ xs ys, read (join (pack xs) (pack ys)) =
        merge (read (pack xs)) (read (pack ys)) := by
  let f (a : α) := recover (finish a) (finish (join a (pack [.proof])))
  have h (xs : List Worker) : f (pack xs) = block xs := by
    dsimp only [f]
    rw [← cat, ok, ok, recover_block]
  exact ⟨f, h, fun xs ys => by rw [← cat, h, h, h, block_append]⟩

theorem block_eq_iff (xs ys : List Worker) :
    block xs = block ys ↔ ∀ zs, publish (xs ++ zs) = publish (ys ++ zs) := by
  constructor
  · intro h zs
    rw [← accept_block, ← accept_block, block_append, block_append, h]
  · intro h
    have solo : publish xs = publish ys := by simpa using h []
    rw [← recover_block xs, ← recover_block ys, solo, h [.proof]]

theorem encode_eq_iff (u v : Worker) :
    encode u = encode v ↔ ∀ zs, publish (u :: zs) = publish (v :: zs) := by
  simpa using block_eq_iff [u] [v]

/-- A worker encoding supports the policy exactly when it determines the three codes. -/
theorem supports_iff {α : Type _} (tag : Worker → α) :
    (∃ test : List α → Bool, ∀ ws, test (ws.map tag) = publish ws) ↔
    (∃ read : α → Code, ∀ w, read (tag w) = encode w) := by
  constructor
  · rintro ⟨test, ht⟩
    refine ⟨fun a => recover (test [a]) (test [a, tag .proof]), ?_⟩
    intro w
    change recover (test ([w].map tag)) (test ([w, .proof].map tag)) = _
    rw [ht, ht]
    exact (recover_block [w]).trans (by simp)
  · rintro ⟨read, hr⟩
    refine ⟨fun as => run (as.map read), ?_⟩
    intro ws
    simpa only [List.map_map, Function.comp_def, hr] using correct ws

def representative : Code → Worker
  | .neutral => .cancelled
  | .ready => .proof
  | .blocked => .crashed

@[simp] theorem encode_representative (c : Code) :
    encode (representative c) = c := by cases c <;> rfl

theorem three_required {α : Type _} (tag : Worker → α) (test : List α → Bool)
    (h : ∀ ws, test (ws.map tag) = publish ws) :
    Function.Injective (fun c => tag (representative c)) := by
  obtain ⟨read, hr⟩ := (supports_iff tag).mp ⟨test, h⟩
  intro c d hcd
  simpa only [hr, encode_representative] using congrArg read hcd

/-- Which observations of one worker survive encoding? -/
theorem observation_iff {β : Type _} (q : Worker → β) :
    (∃ read : Code → β, ∀ w, read (encode w) = q w) ↔
      q .running = q .crashed ∧ q .refuted = q .crashed := by
  constructor
  · rintro ⟨read, h⟩
    rw [← h, ← h, ← h]
    exact ⟨rfl, rfl⟩
  · rintro ⟨hr, hf⟩
    refine ⟨fun c => q (representative c), ?_⟩
    intro w
    cases w
    · rfl
    · rfl
    · exact hr.symm
    · rfl
    · exact hf.symm

/-- An encoded list still records proofs even if a different worker blocks. -/
theorem proof_seen (ws : List Worker) :
    (ws.map encode).any (· == .ready) = ws.any (· == .proof) := by
  induction ws with
  | nil => rfl
  | cons w ws ih =>
    rw [List.map_cons, List.any_cons, List.any_cons, ih]
    cases w <;> rfl

theorem proof_lost :
    ¬ ∃ read : Code → Bool, ∀ ws, read (block ws) = ws.any (· == .proof) := by
  rintro ⟨read, h⟩
  have t : read .blocked = true := h [.proof, .crashed]
  have f : read .blocked = false := h [.cancelled, .crashed]
  exact Bool.noConfusion (t.symm.trans f)

theorem refutation_lost :
    ¬ ∃ read : List Code → Bool, ∀ ws : List Worker, read (ws.map encode) = ws.any (· == .refuted) := by
  rintro ⟨read, h⟩
  have t : read [.blocked] = true := h [.refuted]
  have f : read [.blocked] = false := h [.crashed]
  exact Bool.noConfusion (t.symm.trans f)

/-- A name is supplied by the JSON layer. Unknown names also block release. -/
def encodeName : String → Code
  | "proof" => .ready
  | "cancelled" => .neutral
  | _ => .blocked

def runNames (workers : List String) : Bool := run (workers.map encodeName)

def workerName : Worker → String
  | .proof => "proof"
  | .cancelled => "cancelled"
  | .running => "running"
  | .crashed => "crashed"
  | .refuted => "refuted"

theorem encodeName_correct (w : Worker) : encodeName (workerName w) = encode w := by
  cases w <;> rfl

theorem runNames_correct (ws : List Worker) :
    runNames (ws.map workerName) = publish ws := by
  simpa only [runNames, List.map_map, Function.comp_def, encodeName_correct] using correct ws

example : run ([Worker.proof, .cancelled].map encode) = true := rfl
example : run ([Worker.proof, .crashed].map encode) = false := rfl
example : run [] = false := rfl
example : run [block [], block [.cancelled], block [.proof]] = true := rfl
example : run [block [.proof, .cancelled], block [.running]] = false := rfl

end Candidate
