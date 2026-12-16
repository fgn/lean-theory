"""A synthetic, local self-test of the real notebook CLI. Python 3.10+."""
from itertools import combinations
from pathlib import Path
import json
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[2] / "skills/theory-builder/scripts/study.py"


def trial(work, digits, *, retain_all=False, legacy=False):
    # A declared policy on top of the notebook. The CLI itself does no ranking.
    def run(command, *args, rejected=None):
        result = subprocess.run(
            [sys.executable, STUDY, command, "run", *args],
            cwd=work, text=True, capture_output=True,
        )
        if rejected is not None:
            assert result.returncode == 2 and rejected in result.stderr, result
        else:
            assert result.returncode == 0, result.stderr
            return json.loads(result.stdout)

    work.mkdir()
    (work / "contract.md").write_text(
        "Store a nonempty ASCII decimal numeral congruent to 1 modulo 3. "
        "Leading zeroes are legal. Choose any shortest submitted numeral.\n"
    )
    (work / "test.md").write_text("Decode the incumbent modulo 3.\n")
    run("init", "--contract", "contract.md", "--builders", str(len(digits)), "--evolutions", "1")
    for i, data in enumerate(digits, 1):
        public = work / str(i)
        public.mkdir()
        (public / "numeral").write_bytes(data)
        run("seal", "--entry", str(i), "--public", str(i))
    lengths = [len(d) for d in digits]
    winners = {i for i, n in enumerate(lengths, 1) if n == min(lengths)}
    retained = sorted(winners) if retain_all else [min(winners)]
    (work / "decision.md").write_text(
        f"All entries meet the residue condition. Sizes in bytes {lengths}. "
        f"All minima {sorted(winners)}. Retest {retained}.\n"
    )
    flags = [item for i in retained for item in ("--keep", str(i))]
    run("close", "--decision", "decision.md", *flags)
    if legacy:
        # Reconstruct the prior schema using only this disposable synthetic notebook.
        path = work / "run/manifest.json"
        manifest = json.loads(path.read_text())
        assert len(retained) == 1
        del manifest["incumbents"]
        del manifest["decisions"][0]["incumbents"]
        path.write_text(json.dumps(manifest))
    run("reserve", "--stage", "use", "--file", "test.md")
    status = run("status")
    assert status["incumbents"] == [f"g00/public/{i}" for i in retained]
    if len(retained) > 1:
        assert status["incumbent"] is None
        run("packet", "--entry", "incumbent", "--stage", "use", "--out", "unused",
            rejected="single incumbent")
    run("packet", "--entry", "2", "--stage", "use", "--out", "unused",
        rejected="entry is not frozen")
    packets = []
    for pos, entry in enumerate(retained, 1):
        name = "incumbent" if len(retained) == 1 else f"incumbent:{pos}"
        packet = work / f"packet{pos}"
        exported = run("packet", "--entry", name, "--stage", "use", "--out", packet)
        assert exported["interface"] == f"g00/public/{entry}"
        packets.append({str(f.relative_to(packet)): f.read_bytes() for f in packet.rglob("*") if f.is_file()})
        assert packets[-1]["interface/numeral"] == digits[entry - 1]

    # An oracle with the coordinator's view. Inspect archived data, ignoring the decision.
    archive = work / "run/g00/public"
    assert all(f.read_bytes().isdigit() and int(f.read_bytes()) % 3 == 1
               for f in archive.glob("*/numeral"))
    sizes = {int(p.name): (p / "numeral").stat().st_size for p in archive.iterdir()}
    actual = {i for i, size in sizes.items() if size == min(sizes.values())}
    assert len(sizes) == len(digits) and actual == winners
    assert (work / "run/g00/decision.md").read_bytes() == (work / "decision.md").read_bytes()
    for packet in packets:
        assert int(packet["interface/numeral"]) % 3 == 1
        assert len(packet["interface/numeral"]) == min(sizes.values())
    return status, packets, actual


def main():
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        base = Path(tmp)
        tie = trial(base / "tie", [b"1", b"4"])
        strict = trial(base / "strict", [b"1", b"04"])
        assert tie[:2] == strict[:2]
        assert tie[2] == {1, 2} and strict[2] == {1}
        print("Equal status and incumbent packet. Archived minima {1,2} versus {1}.")
        print("Both incumbents pass. Direct prior entry 2 rejected in the new generation.")
        old = trial(base / "old", [b"1", b"4"], legacy=True)
        assert old[0]["incumbents"] == tie[0]["incumbents"] and old[1:] == tie[1:]
        print("Reconstructed singleton notebook resumes with the same packet.")
        tie_all = trial(base / "all", [b"1", b"4"], retain_all=True)
        assert tie_all[0]["incumbents"] != strict[0]["incumbents"]
        assert tie_all[1][0] == strict[1][0]
        assert tie_all[1][1]["interface/numeral"] == b"4"
        print("Repeated --keep separates both histories. Both tied entries export correctly.")
        menus = []
        for bad in range(3):
            digits = [b"1", b"4", b"7"]
            digits[bad] = b"0" + digits[bad]
            menus.append(trial(base / f"bad{bad + 1}", digits, retain_all=True)[2])
        assert menus == [{2, 3}, {1, 3}, {1, 2}]
        assert all(a & b for a, b in combinations(menus, 2))
        assert not set.intersection(*menus)
        print("Three runs. Every pair allows a shared choice. No choice fits all three.")


if __name__ == "__main__":
    main()
