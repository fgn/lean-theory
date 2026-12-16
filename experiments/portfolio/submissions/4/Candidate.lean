import Domain

namespace Candidate

open Domain

/-- One worker or a whole group. For groups, a blocker takes priority. -/
inductive Code where
  | proof | cancelled | blocked
  deriving DecidableEq, Repr

def encode : Worker → Code
  | .proof => .proof
  | .cancelled => .cancelled
  | _ => .blocked

def merge : Code → Code → Code
  | .blocked, _ | _, .blocked => .blocked
  | .proof, _ | _, .proof => .proof
  | _, _ => .cancelled

def summary (cs : List Code) : Code := cs.foldr merge .cancelled

def run (cs : List Code) : Bool := summary cs == .proof

theorem merge_assoc (a b c : Code) : merge (merge a b) c = merge a (merge b c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem merge_comm (a b : Code) : merge a b = merge b a := by
  cases a <;> cases b <;> rfl

@[simp] theorem merge_cancelled (a : Code) : merge a .cancelled = a := by
  cases a <;> rfl

@[simp] theorem cancelled_merge (a : Code) : merge .cancelled a = a := by
  cases a <;> rfl

@[simp] theorem merge_blocked (a : Code) : merge a .blocked = .blocked := by
  cases a <;> rfl

@[simp] theorem blocked_merge (a : Code) : merge .blocked a = .blocked := by
  cases a <;> rfl

@[simp] theorem merge_self (a : Code) : merge a a = a := by
  cases a <;> rfl

@[simp] theorem summary_nil : summary [] = .cancelled := rfl

@[simp] theorem summary_cons (a : Code) (cs : List Code) :
    summary (a :: cs) = merge a (summary cs) := rfl

theorem summary_append (xs ys : List Code) :
    summary (xs ++ ys) = merge (summary xs) (summary ys) := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp [ih, merge_assoc]

theorem summary_perm {xs ys : List Code} (h : xs.Perm ys) : summary xs = summary ys := by
  apply h.foldr_eq'
  intro x _ y _ z
  rw [← merge_assoc, ← merge_assoc, merge_comm y x]

def clear (c : Code) : Bool := c != .blocked

theorem summary_spec (cs : List Code) :
    summary cs = if cs.all clear then
      (if cs.any (· == .proof) then .proof else .cancelled)
    else .blocked := by
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    rw [summary_cons, ih, List.all_cons, List.any_cons]
    cases c <;> cases cs.all clear <;> cases cs.any (· == .proof) <;> rfl

theorem run_spec (cs : List Code) :
    run cs = (cs.all clear && cs.any (· == .proof)) := by
  rw [run, summary_spec]
  cases cs.all clear <;> cases cs.any (· == .proof) <;> rfl

theorem run_iff (cs : List Code) :
    run cs = true ↔ Code.proof ∈ cs ∧ Code.blocked ∉ cs := by
  simp [run_spec, clear]
  exact ⟨fun ⟨h, p⟩ => ⟨p, fun b => h .blocked b rfl⟩,
    fun ⟨p, b⟩ => ⟨fun _ h e => b (e ▸ h), p⟩⟩

theorem add_proof (cs : List Code) : run (.proof :: cs) = cs.all clear := by
  rw [run_spec, List.all_cons, List.any_cons]
  cases cs.all clear <;> rfl

private theorem clear_encode : clear ∘ encode = Domain.permits := by
  funext w
  cases w <;> rfl

theorem run_correct (ws : List Worker) : run (ws.map encode) = Domain.publish ws := by
  have hp : (fun c : Code => c == .proof) ∘ encode = fun w => w == .proof := by
    funext w
    cases w <;> rfl
  rw [run_spec, List.all_map, List.any_map, clear_encode, hp]
  rfl

/-- Two single-worker codes agree precisely when no list of peers separates them. -/
theorem encode_eq_iff (x y : Worker) : encode x = encode y ↔
    ∀ peers, Domain.publish (x :: peers) = Domain.publish (y :: peers) := by
  constructor
  · intro h peers
    rw [← run_correct, ← run_correct, List.map_cons, List.map_cons, h]
  · intro h
    have probes : Domain.publish [x] = Domain.publish [y] →
        Domain.publish [x, .proof] = Domain.publish [y, .proof] → encode x = encode y := by
      cases x <;> cases y <;> decide
    exact probes (h []) (h [.proof])

/-- Every exact code-only scheme must distinguish any pair distinguished here. -/
theorem refines {α : Type u} (e : Worker → α) (d : List α → Bool)
    (correct : ∀ ws, d (ws.map e) = Domain.publish ws)
    {x y : Worker} (h : e x = e y) : encode x = encode y := by
  apply (encode_eq_iff x y).mpr
  intro peers
  rw [← correct, ← correct, List.map_cons, List.map_cons, h]

theorem three_required {α : Type u} (e : Worker → α) (d : List α → Bool)
    (correct : ∀ ws, d (ws.map e) = Domain.publish ws) :
    e .proof ≠ e .cancelled ∧ e .proof ≠ e .crashed ∧ e .cancelled ≠ e .crashed := by
  refine ⟨?_, ?_, ?_⟩ <;> intro h <;> have he := refines e d correct h <;> contradiction

/-- Positions address the supplied list from zero. -/
inductive Receipt where
  | proof (index : Nat)
  | cancelled
  | blocked (index : Nat)
  deriving DecidableEq, Repr

def Receipt.code : Receipt → Code
  | .proof _ => .proof
  | .cancelled => .cancelled
  | .blocked _ => .blocked

/-- Independent of issuance. A proof position alone cannot exclude a blocker. -/
def check (cs : List Code) : Receipt → Bool
  | .proof i => cs[i]? == some .proof && cs.all clear
  | .cancelled => cs.all (· == .cancelled)
  | .blocked i => cs[i]? == some .blocked

private theorem all_cancelled {cs : List Code} (h : cs.all (· == .cancelled) = true) :
    summary cs = .cancelled := by
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    simp only [List.all_cons, Bool.and_eq_true, beq_iff_eq] at h
    rw [summary_cons, h.1, ih h.2, cancelled_merge]

theorem check_sound {cs : List Code} {r : Receipt} (h : check cs r = true) :
    summary cs = r.code := by
  cases r with
  | cancelled => exact all_cancelled h
  | proof i =>
    simp only [check, Bool.and_eq_true, beq_iff_eq] at h
    have hp : cs.any (· == .proof) = true :=
      List.any_eq_true.mpr ⟨.proof, List.mem_of_getElem? h.1, rfl⟩
    rw [summary_spec, hp, h.2]
    rfl
  | blocked i =>
    simp only [check, beq_iff_eq] at h
    have hb : cs.all clear ≠ true := by
      intro hall
      have impossible := List.all_eq_true.mp hall .blocked (List.mem_of_getElem? h)
      contradiction
    rw [summary_spec, ite_eq_right hb]
    rfl

/-- Use the length of the left list to translate a right-hand position. -/
def join (n : Nat) : Receipt → Receipt → Receipt
  | .blocked i, _ => .blocked i
  | _, .blocked j => .blocked (n + j)
  | .proof i, _ => .proof i
  | _, .proof j => .proof (n + j)
  | .cancelled, .cancelled => .cancelled

private theorem left_pos {xs : List Code} (ys : List Code) {i : Nat} {c : Code}
    (h : xs[i]? = some c) : (xs ++ ys)[i]? = some c := by
  obtain ⟨hi, _⟩ := List.getElem?_eq_some_iff.mp h
  rw [List.getElem?_append_left hi, h]

private theorem right_pos (xs : List Code) {ys : List Code} {i : Nat} {c : Code}
    (h : ys[i]? = some c) : (xs ++ ys)[xs.length + i]? = some c := by
  rw [List.getElem?_append_right (Nat.le_add_right _ _), Nat.add_sub_cancel_left, h]

private theorem clear_of_cancelled {cs : List Code} (h : cs.all (· == .cancelled) = true) :
    cs.all clear = true := by
  apply List.all_eq_true.mpr
  intro x hx
  have hx' : x = Code.cancelled := beq_iff_eq.mp (List.all_eq_true.mp h x hx)
  rw [hx']
  rfl

theorem check_join {xs ys : List Code} {r s : Receipt}
    (hx : check xs r = true) (hy : check ys s = true) :
    check (xs ++ ys) (join xs.length r s) = true := by
  cases r <;> cases s <;>
    simp only [check, join, List.all_append, Bool.and_eq_true, beq_iff_eq] at hx hy ⊢
  · exact ⟨left_pos ys hx.1, hx.2, hy.2⟩
  · exact ⟨left_pos ys hx.1, hx.2, clear_of_cancelled hy⟩
  · exact right_pos xs hy
  · exact ⟨right_pos xs hy.1, clear_of_cancelled hx, hy.2⟩
  · exact ⟨hx, hy⟩
  · exact right_pos xs hy
  all_goals exact left_pos ys hx

private def single : Code → Receipt
  | .proof => .proof 0
  | .cancelled => .cancelled
  | .blocked => .blocked 0

def issue (cs : List Code) : Receipt := cs.foldr (fun c => join 1 (single c)) .cancelled

theorem check_issue (cs : List Code) : check cs (issue cs) = true := by
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    have h : check [c] (single c) = true := by cases c <;> rfl
    exact check_join h ih

theorem issue_append (xs ys : List Code) :
    issue (xs ++ ys) = join xs.length (issue xs) (issue ys) := by
  induction xs with
  | nil =>
    change issue ys = join 0 .cancelled (issue ys)
    cases issue ys <;> simp [join]
  | cons c xs ih =>
    change join 1 (single c) (issue (xs ++ ys)) =
      join (xs.length + 1) (join 1 (single c) (issue xs)) (issue ys)
    rw [ih]
    cases c <;> cases issue xs <;> cases issue ys <;> simp [single, join] <;> omega

theorem join_code (n : Nat) (r s : Receipt) :
    (join n r s).code = merge r.code s.code := by
  cases r <;> cases s <;> rfl

theorem issue_code (cs : List Code) : (issue cs).code = summary cs :=
  (check_sound (check_issue cs)).symm

theorem checked_publish {ws : List Worker} {r : Receipt}
    (h : check (ws.map encode) r = true) : (r.code == .proof) = Domain.publish ws := by
  rw [← run_correct, run, check_sound h]

/-- Interpretation back on the exact ordered worker snapshot. -/
theorem check_workers (ws : List Worker) (r : Receipt) :
    check (ws.map encode) r = true ↔
      match r with
      | .proof i => ws[i]? = some .proof ∧ ∀ w ∈ ws, Domain.permits w = true
      | .cancelled => ∀ w ∈ ws, w = .cancelled
      | .blocked i => ∃ w, ws[i]? = some w ∧ Domain.permits w = false := by
  cases r with
  | proof i =>
    simp only [check, Bool.and_eq_true, beq_iff_eq, List.getElem?_map,
      List.all_map, clear_encode, List.all_eq_true]
    apply and_congr_left'
    cases ws[i]? with
    | none => decide
    | some w => cases w <;> decide
  | cancelled =>
    have he : (fun c : Code => c == .cancelled) ∘ encode = fun w => w == .cancelled := by
      funext w
      cases w <;> rfl
    simp only [check, List.all_map, he, List.all_eq_true, beq_iff_eq]
  | blocked i =>
    simp only [check, beq_iff_eq, List.getElem?_map]
    cases ws[i]? with
    | none => simp
    | some w => cases w <;> simp [encode, Domain.permits]

example : run ([Worker.proof, .cancelled].map encode) = true := by decide
example : run ([Worker.proof, .crashed].map encode) = false := by decide
example : run [] = false := by decide
example : run [.cancelled] = false := by decide
example : issue [.proof, .cancelled] = .proof 0 := by decide
example : issue [.proof, .blocked] = .blocked 1 := by decide
example : check [.proof, .blocked] (.proof 0) = false := by decide
example : check [.proof] (.proof 1) = false := by decide

end Candidate
