import hashlib
import json


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def check(scope, example, oracle):
    """The oracle validates the input domain and returns the expected answer."""
    if not scope or type(example) is not dict or set(example) != {"given", "want"}:
        raise ValueError("expected a scoped input and answer")
    answer = oracle(example["given"])
    if encode(answer) != encode(example["want"]):
        raise ValueError("wrong answer")
    key = hashlib.sha256(encode([scope, example]).encode()).hexdigest()
    return {"id": key, "example": example}


def handoff(scope, records, oracle):
    """Recheck before exposing only distinct, verified examples to the next worker."""
    unique = {}
    for record in records:
        checked = check(scope, record["example"], oracle)
        if checked["id"] != record["id"]:
            raise ValueError("example or scope changed")
        unique[checked["id"]] = checked["example"]
    return list(unique.values())
