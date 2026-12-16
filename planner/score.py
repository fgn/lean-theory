"""Conservative scoring of completed checks using an explicit transcript protocol.

No inference of correctness from speed. Preserve distinct statuses, replay
evidence, property identity, check scope and the raw trace for every launch.
"""
import collections
import re


def matches(pattern, s):
    return re.findall(pattern, s, re.M)


def first(pattern, s, default=""):
    m = re.search(pattern, s, re.M)
    return m[1] if m else default


def score(run, model, log):
    """Legacy --mode liveness may omit 'result'. Require verdict and scope in both modes."""
    def lines(k):
        return matches(rf"^{k}:[ \t]*(.*)$", log)

    result, verdicts, scopes = lines("result"), lines("verdict"), lines("scope")
    verdict = verdicts[0] if len(verdicts) == 1 else ""
    status = first(r"^status=(\S+)", result[0]) if len(result) == 1 else ""
    count = first(r"state-count=(\S+)", result[0]) if len(result) == 1 else ""
    kind = first(r"^([A-Z_]+)\b", verdict)
    prop = first(r"^(?:VIOLATION of|VIOLATED) `([^`]+)`", verdict)
    if kind == "HOLDS":
        prop = first(r"^HOLDS (.+?) \(", verdict)
    scope = scopes[0] if len(scopes) == 1 else ""
    live = first(r"\btemporal=(true|false)\b", scope)
    deadlock = first(r"\bdeadlock=(true|false)\b", scope)
    replayed = bool(re.search(r"(?:, |: )replay-verified(?=[,;)]| via sampled cloud\))", verdict))
    out = dict(
        raw_status=status, count_type=count, kind=kind, prop=prop,
        replayed=replayed, scope=scope, temporal=live,
        requested=model["mode"], verdict=verdict,
        property_count=first(r"^liveness:.*?(\d+) properties,", log),
        states=first(r"\b(\d+) (?:exact )?states\b", verdict),
        edges=first(r"\b(\d+) (?:trans|edges)\b", verdict),
        steps=first(r"\b(\d+) steps?\b", verdict),
        budget_progress=first(r"^(?:WALL_BUDGET|MEM_BUDGET).*\b(\d+) states\b", log),
        compile_ms=first(r"^timing:.*?\bcompile\+jit=([\d.]+)\s*ms\b", log),
        internal_ms=first(r"^timing:.*?\btotal=([\d.]+)\s*ms\b", log),
        wall_s=run["wall_ns"]/1e9, peak_mib=run["rss_kib"]/1024,
    )
    plans = collections.Counter()
    for line in lines("query-plan"):
        plans.update({k: int(v) for k, v in re.findall(r"(\w+)=(\d+)", line)})
    out.update(compiler_runs=len(lines("query-plan")))
    out.update({k: plans[k] for k in ("literals","images","searches","inline","fallback","cells","nodes")})
    failure = first(
        r"^(WALL_BUDGET|MEM_BUDGET|MEMORY_BUDGET|STATE_BUDGET|DISK_BUDGET|"
        r"ADAPT DECLINE|FRONTEND FAIL|LIVENESS DECLINE|ASSUME FAILED|EVAL ERROR|UNKNOWN|UNSUPPORTED)\b",
        log
    ).replace(" ","_")
    def finish(category, closed=False):
        return dict(**out, category=category, closed=closed)

    if run["cut"]:
        return finish(run["cut"].upper())
    if "panicked at " in log or "fatal runtime error:" in log:
        return finish("PANIC")
    if run["rc"] == 124:
        return finish("WALL_BUDGET")
    if run["rc"] < 0:
        return finish("SIGNAL")
    if run["rc"] or failure or count=="incomplete":
        detail = status if status not in {"SAFE","HOLDS","VIOLATED","VIOLATION"} else ""
        return finish(detail or failure or "ERROR")
    if len(verdicts)!=1 or len(result)>1 or len(scopes)!=1:
        return finish("AMBIGUOUS")
    if result and (kind != status or count not in {"exact","visited-or-reduced"}):
        return finish("AMBIGUOUS")
    if not result and model["mode"]!="liveness":
        return finish("NO_RESULT")
    if not re.fullmatch(r"user_invariants=\d+ obligations=\d+ deadlock=(?:true|false) temporal=(?:true|false)",scope):
        return finish("SCOPE_UNKNOWN")
    if deadlock!=str(model["has_deadlock_check"]).lower():
        return finish("DEADLOCK_SCOPE")
    if model["has_postcondition"]:
        return finish("POSTCONDITION_SCOPE")
    if model["mode"]=="safety" and live!="false":
        return finish("TEMPORAL_SCOPE")
    if model["mode"]=="liveness" and live!="true":
        # Refinements sometimes lower to safety obligations. A SAFE line
        # on its own does not certify temporal coverage.
        return finish("SAFETY_ONLY")
    if kind=="SAFE":
        if live!="false":
            return finish("TEMPORAL_SCOPE")
    elif kind=="HOLDS":
        if live!="true" or not prop or not int(out["property_count"] or 0):
            return finish("TEMPORAL_SCOPE")
    elif kind in {"VIOLATED","VIOLATION"}:
        if kind=="VIOLATED" and live!="true":
            return finish("TEMPORAL_SCOPE")
        if not replayed or not prop:
            return finish("NO_REPLAY_OR_ID")
        if prop=="Deadlock" and deadlock!="true":
            return finish("DEADLOCK_SCOPE")
    else:
        return finish("UNCLASSIFIED")
    return finish(kind,True)

