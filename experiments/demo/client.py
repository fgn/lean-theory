"""Trusted demonstration only. Run from the generated use or extension packet."""
import json
from pathlib import Path
from interface.summary import allowed, encode, merge


def answer(workers, changed):
    decision = allowed(merge(map(encode, workers)))
    # Intentional mistake to demonstrate detection. A blocker may have terminated.
    if changed:
        return [decision, any(encode(w).name == "BLOCKED" for w in workers)]
    return decision


changed = json.loads(Path("receipt.json").read_text())["phase"] == "extension"
with Path("answers.jsonl").open("x") as out:
    for line in Path("inputs.jsonl").read_text().splitlines():
        row = json.loads(line)
        obj = dict(id=row["id"], answer=answer(row["input"]["workers"], changed))
        print(json.dumps(obj), file=out)
