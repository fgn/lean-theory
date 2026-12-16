import TheoryLab.Certificate

/-! Reader for the fixed, generated MappingTrace data grammar. The external
driver also checks exact file hashes. This is not a general TLA+ parser. -/
open TheoryLab.Certificate

abbrev Key := Nat × Nat × Nat × Nat

def nat (s : String) : IO Nat := do
  let some n := s.trimAscii.toString.toNat? | throw (IO.userError "bad numeral")
  return n

def row (s : String) : IO Key := do
  let s := (s.trimAscii.toString.dropSuffix ",").toString
  let [a,b,c,d] := s.splitOn ", " | throw (IO.userError "malformed record")
  let k ← nat (a.dropPrefix "[k |-> ").toString
  let kp ← nat (b.dropPrefix "kPrime |-> ").toString
  let e ← nat (c.dropPrefix "esi |-> ").toString
  let i ← nat ((d.dropPrefix "isi |-> ").toString.dropSuffix "]").toString
  unless s == s!"[k |-> {k}, kPrime |-> {kp}, esi |-> {e}, isi |-> {i}]" do
    throw (IO.userError "unrecognized record format")
  return (k,kp,e,i)

def readInput (path : String) : IO (List Key × Array Key) := do
  let data ← IO.FS.readFile path
  let [_head,rest] := data.splitOn "ImplementationKPrimes == <<" | throw (IO.userError "no bounds")
  let [numbers,tail] := rest.splitOn ">>\nImplementationMaxESI == " | throw (IO.userError "no maximum")
  let [limit,body] := tail.splitOn "\n\nImplementationTrace == <<\n" | throw (IO.userError "no data")
  let [records,_] := body.splitOn "\n>>\n" | throw (IO.userError "bad data terminator")
  let bounds ← (numbers.splitOn ", ").mapM nat
  let maximum ← nat limit
  unless bounds.length == 477 && bounds.head? == some 10 && bounds.getLast? == some 56403 do
    throw (IO.userError "unexpected range shape")
  let mut start := 1
  let mut needs := #[]
  for top in bounds do
    if top < start || maximum < top then throw (IO.userError "unsorted bounds")
    for k in [start,top] do
      for esi in [0,k-1,k,maximum] do
        let isi := if esi < k then esi else esi + top - k
        needs := needs.push (k,top,esi,isi)
    start := top+1
  let mut rows := #[]
  for s in records.splitOn "\n" do
    rows := rows.push (← row s)
  if rows.isEmpty then throw (IO.userError "empty trace")
  return (needs.toList,rows)

def main (args : List String) : IO Unit := do
  let [path,proof] := args | throw (IO.userError "supply data file and evidence")
  let (need,rows) ← readInput path
  let input ← IO.FS.readFile proof
  let e ← match input.trimAscii.toString.splitOn " " with
    | "positions" :: xs => pure (Evidence.positions (← xs.mapM nat))
    | ["absent",x,y,z,t] => pure (Evidence.absent (← nat x, ← nat y, ← nat z, ← nat t))
    | _ => throw (IO.userError "bad evidence")
  match check need rows e with
  | none => throw (IO.userError "rejected evidence")
  | some b => IO.println s!"{b} {need.length} {rows.size}"
