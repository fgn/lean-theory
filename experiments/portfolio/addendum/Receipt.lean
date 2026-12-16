import Candidate
namespace Candidate
theorem issue_spec (cs : List Code) :
    issue cs = match cs.findIdx? (· == .blocked) with
      | some i => .blocked i
      | none => match cs.findIdx? (· == .proof) with
        | some i => .proof i
        | none => .cancelled := by
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    rw [← List.singleton_append, issue_append]
    simp only [List.singleton_append, List.length_singleton]
    rw [ih, List.findIdx?_cons, List.findIdx?_cons]
    cases c <;> cases cs.findIdx? (· == .blocked) <;> cases cs.findIdx? (· == .proof) <;>
      simp [join, Nat.one_add] <;> first | rfl | simp [issue, join]

end Candidate
