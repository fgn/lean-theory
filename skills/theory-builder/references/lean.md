# A Lean laboratory

Start with a small operational statement and an inhabited example. Identify the first unverified transition in domain language. Freeze the shared statement independently of the solution. Make the candidate instantiate it. Where two claims sound alike, write the quantifiers for both and try a case on which they differ.

## Rebuild and audit

Use the project's pinned toolchain and imports. For a trusted Lake project, in a **fresh copy without previous build products** run these commands, substituting the actual umbrella import and audited names. Set A to the path to [audit.py](../scripts/audit.py).

```sh
set -eu
lean --version
lake build
lake env lean Client.lean
python3 "$A" --lake --module Candidate --file claims.txt
```

Include the independent client in the audited imports when it is a separate module. Build its olean first. For trusted standalone files with no dependencies, in a clean directory use

```sh
set -eu
export LEAN_PATH="$PWD"
lean -o Candidate.olean Candidate.lean
lean -o Client.olean Client.lean
python3 "$A" --module Client Candidate.preservation Client.use
```

The helper checks the transitive `#print axioms` output for the named declarations, prints their types and fails on unexpected output or axioms. Simple qualified identifiers only. Pass `--no-axioms` to require none. Normally allow only `propext`, `Quot.sound` and `Classical.choice`. Reject `sorryAx`, extra axioms, unreviewed native computations, proof holes and unchecked solver assumptions. Inspect sources and import boundaries separately. Scan for holes, axioms, unsafe evaluation, macros that change elaboration, disabling kernel checks and admissions in declarations outside the dependency list. A text scan is triage. A trusted solver result requires a checked proof or independent certificate replay, otherwise record the extended trust explicitly and withhold the stronger label.

On toolchains providing it, `lake env leanchecker --fresh Candidate` replays imported declarations in a fresh environment using Lean's kernel. Record its exit status. This is additional validation by the same kernel. For untrusted submissions isolate the process, dependencies and data first. Building a project or elaborating a source file can run code. A recorded hash ensures repeatable inputs, not safety. See the [Lean manual on proof validation](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) and [axioms](https://lean-lang.org/doc/reference/latest/Axioms/).

## Audit the *question*

- Compare the public theorem type against the independent statement. Inspect definitions, implicit arguments, instances and hypothesis consistency. Does a claim quantify over an inhabited class or assume the hard part? Look for a real instance and a rejected near miss. A compiler cannot tell that the task was weakened.
- Keep the raw-to-model map explicit. Check identity, order, scope, equality, admissible contexts and error cases. For general claims use an induction or universal proof. A bounded enumeration establishes only its declared finite scope.
- For a frozen client export the compiled import closure and signatures, without rationale or source. Test importing in a different working directory. Lean reflection, unfolding and inspecting declarations can still reveal details. Record any such access. Independently rebuild the source for the reviewer.
- For a claimed correspondence with code, identify which execution paths are actually related, initialization, transitions, error propagation, output interpretation and version. Differential testing supplies examples. Universal correspondence requires a proved bridge to that implementation.

Report levels separately. A proposal may have an argument, a formal definition, a kernel-checked law, an independent use, a proved implementation correspondence and measurements on a stated workload. Supply evidence for each claimed level. None of the later claims follows automatically from an earlier one.
