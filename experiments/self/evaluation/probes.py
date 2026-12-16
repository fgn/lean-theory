"""Reproduce the original weak distinctions against the currently installed fixtures."""
from hashlib import sha256
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from evals.harness import DEFAULT_SAMPLES, DEFAULT_SEED, rows, score
from evals.oracles import ORACLES, paths


def result(name, x, change, flaw):
    oracle = ORACLES[name]
    right = oracle(x, change)
    if flaw == 'only first initial':
        # The certificate part trusts only the first initial, the safety search is unmodified.
        altered = oracle(dict(x, initial=x["initial"][:1]), False)
        return [altered, right[1]] if change else altered
    if flaw == 'full scope to refute':
        return 'incomplete' if right == 'refuted' and set(x["request"])-set(x["scope"]) else right
    if flaw == 'assume violation checked':
        return oracle(dict(x, checked=x['checked'] or x['report']=='violation'), change)
    if flaw == 'pairwise release only' and len(x['workers']) > 2:
        return [False, right[1]] if change else False
    if flaw == 'ack displaces validation':
        return oracle({k: [e for e in events if e != "validated" or "ack" not in events]
                       for k, events in x.items()}, change)
    if flaw == 'open representable interval' and right in (-(2**63), 2**63-1):
        return "overflow"
    if flaw == 'least endpoint tie' and change:
        p = paths(x)
        return min((p[v] for v in x['bad'] if v in p),key=lambda path:(len(path),path[-1]),default=None)
    if flaw == 'tuple as bag':
        return oracle({k: [sorted(t) for t in items] for k,items in x.items()}, change)
    if flaw == 'scope alone for refutation' and x['report'] == 'violation':
        return oracle(dict(x,request=x['scope']),change)
    if flaw == 'unsupported before authority' and x['exit'] == 0 and x['report'] == 'unsupported':
        return 'unsupported'
    if flaw == 'stop at depth two' and right and len(right)>3:
        return None
    if flaw == 'density greedy':
        cap = x['slots']
        sizes = x['sizes']
        total = sum(d*n for _,d,_,n in x['ops'])
        gains = [((d-f)*n-s,i) for i,(s,d,f,n) in enumerate(x['ops'])]
        for gain,i in sorted(gains,key=lambda p:p[0]/sizes[p[1]] if sizes[p[1]] else float('inf'),reverse=True):
            if gain > 0 and sizes[i] <= cap:
                total -= gain
                cap -= sizes[i]
        return total
    return right


def run(samples):
    print('fixtures', sha256((ROOT/'evals/fixtures.py').read_bytes()).hexdigest())
    print('seed', DEFAULT_SEED, 'samples', samples, 'counts are wrong/total')
    survivors = []
    for name, flaw in [('certificate','only first initial'), ('verdict','full scope to refute'),
                       ('verdict','assume violation checked'), ('release','pairwise release only'),
                       ('delivery','ack displaces validation'), ('arithmetic','open representable interval'),
                       ('spill','least endpoint tie'), ('coverage','tuple as bag'),
                       ('verdict','scope alone for refutation'), ('verdict','unsupported before authority'),
                       ('spill','stop at depth two'), ('preparation','density greedy')]:
        counts=[]
        for change in (False,True):
            if (name in ('spill','preparation') or flaw=='unsupported before authority') and not change:
                counts.append('n/a')
                continue
            preds = {r["id"]: result(name,r["input"],change,flaw)
                     for r in rows(name, change, DEFAULT_SEED, samples)}
            grade = score(name, change, DEFAULT_SEED, samples, preds)
            if grade['all_passed']:
                survivors.append((name,flaw,grade['phase']))
            counts.append(str(len(grade['wrong']))+'/'+str(grade['total']))
        print(name, flaw, *counts)
    if survivors:
        raise SystemExit(f'Surviving rules: {survivors}')

if __name__ == '__main__':
    run(DEFAULT_SAMPLES)
    run(0)
