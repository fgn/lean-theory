"""Generate separated experimental packets and score JSONL without executing submissions."""

import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from .cards import CARDS, brief
from .fixtures import instances
from .oracles import ORACLES

VERSION = "theory-builder-evals/1"
DEFAULT_SEED = 817
DEFAULT_SAMPLES = 32


def canonical(obj):
    return json.dumps(
        obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    )


def digest(data):
    return hashlib.sha256(data).hexdigest()


def strict_load(s):
    def pairs(xs):
        d = dict(xs)
        if len(d) != len(xs):
            raise ValueError("duplicate key")
        return d

    value = json.loads(s, object_pairs_hook=pairs)
    canonical(value)  # Reject non-finite numbers, including overflow.
    return value


def rows(name, change, seed, samples):
    phase = "extension" if change else "use"
    for x in instances(name, change, seed, samples):
        uid = digest(canonical([VERSION, name, phase, x]).encode())[:20]
        yield dict(id=uid, input=x)


def write_json(path, obj):
    path.write_text(
        json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    )


def new_folder(p):
    p.mkdir(parents=True, exist_ok=False)
    return p


def author(name, out):
    new_folder(out)
    (out / "Problem.md").write_text(brief(name))
    (out / "Return.md").write_text(
        "Give a reusable public interface with its assumptions and laws. Include a worked example "
        "and a possible failure. Put questions and research evidence in a separate note. "
        "Keep the original task intact. Do not inspect other packets or reference solutions.\n"
    )


def read_tree(folder):
    if not folder.is_dir() or folder.is_symlink():
        raise ValueError("expected a real directory")
    files = {}
    for p in sorted(folder.rglob("*")):
        if p.is_symlink():
            raise ValueError(f"links are not public artifacts: {p}")
        if p.is_file():
            files[p.relative_to(folder).as_posix()] = p.read_bytes()
        elif not p.is_dir():
            raise ValueError(f"unsupported artifact: {p}")
    return files


def copy_tree(files, dest):
    new_folder(dest)
    for k, data in files.items():
        p = dest / k
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)


def hashes(files):
    return {k: digest(v) for k, v in files.items()}


def freeze(name, public, notes, out):
    files = read_tree(public)
    if not files or not any(data.strip() for data in files.values()):
        raise ValueError("empty interface")
    if notes.resolve().is_relative_to(public.resolve()):
        raise ValueError("keep notes outside the public directory")
    if not notes.is_file() or notes.is_symlink():
        raise ValueError("expected private note file")
    data = notes.read_bytes()
    if not data.strip():
        raise ValueError("empty evidence note")
    if out.resolve().is_relative_to(public.resolve()):
        raise ValueError("archive outside the public directory")
    new_folder(out)
    copy_tree(files, out / "public")
    (out / "notes.md").write_bytes(data)
    manifest = dict(
        version=VERSION,
        case=name,
        contract=digest(brief(name).encode()),
        public=hashes(files),
        note=digest(data),
    )
    write_json(out / "freeze.json", manifest)
    return digest(canonical(manifest).encode())


def frozen(path):
    stamp = strict_load((path / "freeze.json").read_text())
    name = stamp["case"]
    files = read_tree(path / "public")
    if (
        stamp["version"] != VERSION
        or stamp["public"] != hashes(files)
        or stamp["contract"] != digest(brief(name).encode())
        or stamp["note"] != digest((path / "notes.md").read_bytes())
    ):
        raise ValueError("frozen submission or original contract changed")
    return name, files, digest(canonical(stamp).encode())


def packet(path, phase, seed, samples, out):
    name, files, stamp = frozen(path)
    if out.resolve().is_relative_to(path.resolve()):
        raise ValueError("export outside the frozen study")
    if (
        phase not in {"use", "extension"}
        or type(seed) is not int
        or type(samples) is not int
        or samples < 0
    ):
        raise ValueError("invalid generation parameters")
    new_folder(out)
    copy_tree(files, out / "interface")
    text = brief(name)
    if phase == "extension":
        text += "\n## Change of requirements\n\n" + CARDS[name].change + "\n"
    text += (
        "\n## Independent application\n\nBefore using the interface, state the task in your own words. "
        "Use only the supplied public files. Make no changes to them. Record the first obstacle, "
        "extra assumptions, new primitives and any direct solution bypassing the interface. "
        "Provide a general justification or smallest obstruction and the requested examples. "
        "Read each JSON line in inputs.jsonl. Write one JSON object per line in answers.jsonl "
        "with exactly the fields id (copied unchanged) and answer (the required JSON value). "
        "Keep client code or proofs and a separate feedback note. A correct answer obtained "
        "by bypassing the public definitions must be reported as a bypass.\n"
    )
    (out / "Task.md").write_text(text)
    with (out / "inputs.jsonl").open("x") as f:
        for row in rows(name, phase == "extension", seed, samples):
            print(canonical(row), file=f)
    write_json(
        out / "receipt.json",
        dict(
            version=VERSION,
            freeze=stamp,
            case=name,
            phase=phase,
            seed=seed,
            samples=samples,
            task=digest((out / "Task.md").read_bytes()),
            inputs=digest((out / "inputs.jsonl").read_bytes()),
        ),
    )
    return stamp


def read_predictions(path):
    answers = {}
    for line, text in enumerate(path.read_text().splitlines(), 1):
        try:
            item = strict_load(text)
            if (
                not isinstance(item, dict)
                or set(item) != {"id", "answer"}
                or not isinstance(item["id"], str)
                or item["id"] in answers
            ):
                raise ValueError("expected a unique id and an answer")
            answers[item["id"]] = item["answer"]
        except (ValueError, TypeError) as e:
            raise ValueError(f"line {line}: {e}") from e
    return answers


def score(name, change, seed, samples, answers):
    expected = {
        r["id"]: ORACLES[name](r["input"], change)
        for r in rows(name, change, seed, samples)
    }
    if not expected or set(answers) - set(expected):
        raise ValueError("empty test or unknown IDs, verify the phase and seed")
    missing = sorted(set(expected) - set(answers))
    wrong = sorted(
        k for k in answers if canonical(answers[k]) != canonical(expected[k])
    )
    return dict(
        version=VERSION,
        case=name,
        phase="extension" if change else "use",
        seed=seed,
        samples=samples,
        total=len(expected),
        passed=len(expected) - len(missing) - len(wrong),
        missing=missing,
        wrong=wrong,
        all_passed=not missing and not wrong,
    )


def grade(path, assigned, answers):
    """Regenerate the assigned task and compare input, interface and contract bytes."""
    name, _, stamp = frozen(path)
    receipt = strict_load((assigned / "receipt.json").read_text())
    phase, seed, samples = (receipt[k] for k in ("phase", "seed", "samples"))
    with TemporaryDirectory() as work:
        expected = Path(work) / "expected"
        packet(path, phase, seed, samples, expected)
        for file, data in read_tree(expected).items():
            f = assigned / file
            if f.is_symlink() or f.read_bytes() != data:
                raise ValueError(f"packet mismatch: {file}")
        if hashes(read_tree(assigned / "interface")) != hashes(
            read_tree(expected / "interface")
        ):
            raise ValueError("modified public interface")
    result = score(name, phase == "extension", seed, samples, read_predictions(answers))
    result.update(
        freeze=stamp,
        receipt=digest((assigned / "receipt.json").read_bytes()),
        submission=digest(answers.read_bytes()),
    )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="cmd", required=True)
    cmds.add_parser("list")
    for command in ["author", "freeze", "packet", "grade", "judge"]:
        p = cmds.add_parser(command)
        if command in {"author", "freeze", "judge"}:
            p.add_argument("case", choices=CARDS)
        if command == "freeze":
            p.add_argument("--public", type=Path, required=True)
            p.add_argument("--notes", type=Path, required=True)
        if command in {"packet", "grade"}:
            p.add_argument("--frozen", type=Path, required=True)
        if command == "packet":
            p.add_argument("--phase", choices=["use", "extension"], required=True)
            p.add_argument("--seed", type=int, default=DEFAULT_SEED)
            p.add_argument("--samples", type=int, default=DEFAULT_SAMPLES)
        if command in {"author", "freeze", "packet"}:
            p.add_argument("--out", type=Path, required=True)
        if command == "grade":
            p.add_argument("--answers", type=Path, required=True)
            p.add_argument("--packet", type=Path, required=True)
    a = parser.parse_args()
    if getattr(a, "samples", 0) < 0:
        parser.error("samples must be nonnegative")
    try:
        if a.cmd == "list":
            for name in CARDS:
                print(f"{name:14s} {brief(name).splitlines()[0][2:]}")
        if a.cmd == "author":
            author(a.case, a.out)
        if a.cmd == "freeze":
            print(freeze(a.case, a.public, a.notes, a.out))
        if a.cmd == "packet":
            print(packet(a.frozen, a.phase, a.seed, a.samples, a.out))
        if a.cmd == "grade":
            result = grade(a.frozen, a.packet, a.answers)
            print(json.dumps(result, indent=2))
            return int(not result["all_passed"])
        if a.cmd == "judge":
            card = CARDS[a.case]
            print(card.source, card.inspect, card.wrong_turn, sep="\n\n")
    except (OSError, ValueError, KeyError, TypeError) as e:
        parser.error(str(e))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
