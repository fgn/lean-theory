"""Replay the two blind predictions on small finite instances. No Lean dependency."""
from itertools import combinations, product

STATUSES = ("running","proof","cancelled","crashed","refuted")


def decision(xs):
    return "proof" in xs and all(x in ("proof","cancelled") for x in xs)


def packed(xs):
    blockers = sum(x not in ("proof","cancelled") for x in xs)
    return "proof" in xs, blockers % len(xs)


def terminal(state,report,n):
    flag,b = state
    return flag or report == "proof", (b - int(report in ("proof","cancelled")))%n


def check(n):
    states = set()
    edges = 0
    for xs in product(STATUSES,repeat=n):
        state=packed(xs)
        states.add(state)
        assert decision(xs)==(state==(True,0))
        for i,x in enumerate(xs):
            if x!="running":
                continue
            for y in STATUSES[1:]:
                ys=xs[:i]+(y,)+xs[i+1:]
                assert packed(ys)==terminal(state,y,n)
                edges+=1
    assert len(states)==2*n
    # In a roster the same identifiers receive the same legal suffix.
    lower = []
    for has_proof in (False,True):
        for k in range(int(not has_proof),n+1-int(has_proof)):
            xs=["running"]*k+["cancelled"]*(n-k)
            if has_proof:
                xs[-1]="proof"
            lower.append((k,xs))
    assert len(lower)==2*n
    separated=0
    for a,b in combinations(lower,2):
        (k,xs),(j,ys)=sorted([a,b])
        reports=["cancelled"]*k
        if k<j and "proof" not in xs:
            reports[0]="proof"
        assert xs[:k]==ys[:k]==["running"]*k
        assert decision(reports+xs[k:])!=decision(reports+ys[k:])
        separated+=1
    return len(states),edges,separated


def main():
    for n in range(1,7):
        states,edges,pairs=check(n)
        print(f"n={n}  states={states}  valid edges={edges}  separated pairs={pairs}")
    count=0
    for n in range(1,7):
        outcomes=set()
        for peers in product(STATUSES,repeat=n-1):
            count+=1
            assert not decision(("running",)+peers)
            outcomes.add(decision(("cancelled",)+peers))
        assert outcomes==({False,True} if n>1 else {False})
    print(f"Fixed-prefix cancellation test: {count} inputs")


if __name__=="__main__":
    main()
