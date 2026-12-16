"""A worker contribution depends on its answers with no peer and with a proof."""
from enum import IntEnum


class Code(IntEnum):
    CANCELLED = 0
    PROOF = 1
    BLOCKED = 2


def encode(worker):
    if worker == "proof":
        return Code.PROOF
    if worker == "cancelled":
        return Code.CANCELLED
    if worker in ("running", "crashed", "refuted"):
        return Code.BLOCKED
    raise ValueError("outside the contract")


def merge(codes):
    return max(codes, default=Code.CANCELLED)


def allowed(code):
    return code == Code.PROOF
