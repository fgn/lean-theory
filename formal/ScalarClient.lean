import TheoryLab.Staging

open TheoryLab.Staging

def render : Scalar → String
  | .value n => toString n
  | .overflow => "overflow"
  | .undefined => "undefined"

def main : IO Unit := do
  let src ← IO.getStdin
  repeat
    let line ← src.getLine
    if line.isEmpty then break
    let [name, x, y] := line.trimAscii.toString.splitOn " "
      | throw (IO.userError "expected operation and two integers")
    let some a := x.toInt? | throw (IO.userError "bad left operand")
    let some b := y.toInt? | throw (IO.userError "bad right operand")
    let op ← match name with
      | "mul" => pure Op.mul
      | "div" => pure Op.div
      | "mod" => pure Op.mod
      | _ => throw (IO.userError "bad operator")
    let expr := Expr.binary op (.fixed 0) (.fixed 1)
    let env := fun i : Nat => if i = 0 then a else b
    let residual := stage env expr
    IO.println (render (eval (fun _ => 0) ⟨env, fun _ => true⟩ residual))
