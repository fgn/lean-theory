import Std

/-! A laboratory for partial evaluation. Costs count syntax occurrences,
    with constant cost for one primitive. No claim about Rust stacks or JIT code. -/
namespace TheoryLab.Staging

inductive Scalar where
  | value (n : Int)
  | undefined
  | overflow
  deriving Repr, DecidableEq

inductive Op where
  | mul | div | mod
  deriving Repr, DecidableEq

def fits (n : Int) : Scalar :=
  if -(2^63) ≤ n ∧ n < 2^63 then .value n else .overflow

def calculate (op : Op) (a b : Int) : Scalar :=
  match op with
  | .mul => fits (a * b)
  | .div => if b = 0 then .undefined else fits (a.fdiv b)
  | .mod => if b ≤ 0 then .undefined else fits (a.emod b)

/-- Left-to-right error priority is an explicit choice of this model. -/
def applyOp (op : Op) : Scalar → Scalar → Scalar
  | .value a, .value b => calculate op a b
  | .value _, other => other
  | other, _ => other

inductive Expr where
  | literal (v : Scalar)
  | fixed (slot : Nat)
  | varying (slot : Nat)
  | binary (op : Op) (left right : Expr)
  | branch (flag : Nat) (yes no : Expr)
  deriving Repr

structure State where
  number : Nat → Int
  flag : Nat → Bool

abbrev Static := Nat → Int

def eval (env : Static) (s : State) : Expr → Scalar
  | .literal v => v
  | .fixed k => fits (env k)
  | .varying k => fits (s.number k)
  | .binary op x y => applyOp op (eval env s x) (eval env s y)
  | .branch i x y => if s.flag i then eval env s x else eval env s y

def fuse (op : Op) : Expr → Expr → Expr
  | .literal a, .literal b => .literal (applyOp op a b)
  | x, y => .binary op x y

/-- Precompute a tagged result. Do not *raise* a latent error at preparation. -/
def stage (env : Static) : Expr → Expr
  | .literal v => .literal v
  | .fixed i => .literal (fits (env i))
  | .varying k => .varying k
  | .binary op x y => fuse op (stage env x) (stage env y)
  | .branch i x y => .branch i (stage env x) (stage env y)

theorem eval_fuse (env : Static) (s : State) (op : Op) (x y : Expr) :
    eval env s (fuse op x y) = applyOp op (eval env s x) (eval env s y) := by
  cases x <;> cases y <;> rfl

/-- After preparation, even replacing the static environment cannot affect the answer. -/
theorem preservation (env replacement : Static) (s : State) (e : Expr) :
    eval replacement s (stage env e) = eval env s e := by
  induction e with
  | binary op x y ih jh => rw [stage, eval_fuse, ih, jh, eval]
  | branch i x y ih jh => simp only [stage, eval, ih, jh]
  | _ => rfl

structure Shape where
  nodes : Nat
  depth : Nat

def shape : Expr → Shape
  | .binary _ x y | .branch _ x y =>
    ⟨(shape x).nodes + (shape y).nodes + 1, max (shape x).depth (shape y).depth + 1⟩
  | _ => ⟨1,1⟩

theorem bound_fuse (op : Op) (x y : Expr) :
    (shape (fuse op x y)).nodes ≤ (shape x).nodes + (shape y).nodes + 1 ∧
    (shape (fuse op x y)).depth ≤ max (shape x).depth (shape y).depth + 1 := by
  cases x <;> cases y <;> simp only [fuse, shape] <;> omega

theorem nonexpansion (env : Static) (e : Expr) :
    (shape (stage env e)).nodes ≤ (shape e).nodes ∧
    (shape (stage env e)).depth ≤ (shape e).depth := by
  induction e with
  | binary op x y ih jh =>
    have h := bound_fuse op (stage env x) (stage env y)
    simp only [stage, shape]
    omega
  | branch i x y ih jh =>
    simp only [stage, shape]
    omega
  | _ => exact ⟨Nat.le_refl _, Nat.le_refl _⟩

def dead : Expr :=
  .branch 0 (.binary .mod (.fixed 0) (.literal (.value 0))) (.literal (.value 42))

theorem conditional_error (env : Static) :
    eval env ⟨env, fun _ => false⟩ (stage env dead) = .value 42 := by rfl

theorem demanded_error :
    eval (fun _ => 0) ⟨fun _ => 0, fun _ => true⟩ (stage (fun _ => 3) dead) =
      .undefined := by decide

theorem cannot_cache_by_syntax :
    eval (fun _ => 1) ⟨fun _ => 0, fun _ => false⟩ (.fixed 0) ≠
    eval (fun _ => 2) ⟨fun _ => 0, fun _ => false⟩ (.fixed 0) := by decide

/-- Successful outputs are compared only where the reference supplied one.
    This leaves room to finish additional cases, subject to a separate soundness law. -/
structure Plan (α : Type) where
  answer : α
  cost : Nat

variable {α : Type}

def execute (plan : Plan α) (budget : Nat) : Option α :=
  if plan.cost ≤ budget then some plan.answer else none

def Preserves (source target : Plan α) :=
  ∀ b v, execute source b = some v → execute target b = some v

theorem improves_iff (source target : Plan α) :
    Preserves source target ↔ target.answer = source.answer ∧ target.cost ≤ source.cost := by
  constructor
  · intro h
    have e := h source.cost source.answer (by simp [execute])
    simp [execute] at e
    exact ⟨e.2, e.1⟩
  · rintro ⟨a, c⟩ b v eq
    simp [execute] at eq ⊢
    exact ⟨Nat.le_trans c eq.1, a.trans eq.2⟩

theorem equal_budgets_equal_cost (p q : Plan α) (e : ∀ b, execute p b = execute q b) :
    p.cost = q.cost := by
  have pq : Preserves p q := fun b v h => (e b).symm.trans h
  have qp : Preserves q p := fun b v h => (e b).trans h
  exact Nat.le_antisymm ((improves_iff q p).mp qp).2 ((improves_iff p q).mp pq).2

end TheoryLab.Staging
