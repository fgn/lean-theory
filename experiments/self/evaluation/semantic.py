"""Small direct comparisons, independent of evals.calibrate and the oracle code."""
from fractions import Fraction
from itertools import product
from math import floor
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))

from evals.harness import CARDS, DEFAULT_SEED, DEFAULT_SAMPLES, rows, score


def mailbox(events):
    # Three waiting states and four settled states. A bare return can still be cleared.
    state = "empty"
    for event in events:
        if event == "crashed" or state == "blocked":
            state = "blocked"
        elif event == "refuted":
            state = "denied" if state in ("empty","valid","denied") else "blocked"
        elif event == "validated":
            state = {"empty":"valid","bare":"proof","cancelled":"proof"}.get(state,state)
        elif event in ("returned","ack"):
            state = {"empty":"bare","valid":"proof","denied":"blocked"}.get(state,state)
            if event == "ack" and state == "bare":
                state = "cancelled"
    return state


def paths(x):
    def visit(path):
        yield path
        for v in x['edges'][path[-1]]:
            if v not in path:
                yield from visit(path+[v])
    for start in x.get("initial",[0]):
        yield from visit([start])


def solve(name,x,change):
    if name == 'release':
        ws = x['workers']
        ok = len(ws)>ws.count('cancelled') and ws.count('proof')+ws.count('cancelled')==len(ws)
        return [ok,ws.count('running')>0] if change else ok
    if name == 'updates':
        mask = (1<<x['n']) - 1
        answers = [not mask]
        for worker in x['acks']:
            mask &= ~(1<<worker)
            answers.append(not mask)
        return answers
    if name == 'delivery':
        left = mailbox(x['events'])
        if change:
            return left==mailbox(x['other'])
        return dict(proof='proof',cancelled='cancelled',bare='veto',blocked='veto').get(left,'waiting')
    if name == 'arithmetic':
        if change:
            if x['plan']=='table' and x['rows']>=4097:
                return 'unsupported'
            if x['budget']-1 < (1 if x['plan']=='direct' else x['rows']):
                return 'exhausted'
        if not x['take']:
            return x['fallback']
        a,b = x['a'],x['b']
        if x['op']=='mul':
            y = a*b
        elif b==0 or (b<0 and x['op']=='mod'):
            return 'undefined'
        else:
            q = floor(Fraction(a,b))
            y = q if x['op']=='div' else a-b*q
        return y if 0 <= y+(1<<63) < (1<<64) else 'overflow'
    if name == 'coverage':
        records = x['records']
        hits = [records.index(t)+1 if t in records else None for t in x['need']]
        return hits if change else all(hits)
    if name == 'preparation':
        costs = {0:0}
        for i,(setup,direct,fast,count) in enumerate(x['ops']):
            size = x['sizes'][i] if change else 1
            new = {}
            for used,cost in costs.items():
                for add,charge in [(0,direct*count),(size,setup+fast*count)]:
                    k = used+add
                    if k<=x['slots']:
                        new[k] = min(new.get(k,cost+charge),cost+charge)
            costs = new
        return min(costs.values())
    if name == 'verdict':
        result = 'incomplete'
        if x['report']=='unsupported':
            result='unsupported'
        if x['checked'] and x['report']=='violation' and x['property'] in x['request'] and x['property'] in x['scope']:
            result='refuted'
        if x['checked'] and x['report']=='safe' and all(p in x['scope'] for p in x['request']):
            result='safe'
        if change and (x['requestedRun']!=x['messageRun'] or not x['authorized']):
            result='incomplete'
        return 'failure' if x['exit']!=0 else result
    if name == 'fairness':
        # Repeated disabled positions break continuity. A recurrent take discharges both rules.
        enabled = sum(e for e,t in x['loop'])
        threshold = 1 if x['kind']=='strong' else len(x['loop'])
        fair = enabled<threshold or sum(t for e,t in x['loop'])>0
        return fair and (not change or all(x[k] for k in ('accepted','violated','closed')))
    if name in ('quotient','spill','certificate'):
        walks = list(paths(x))
        reached = {p[-1] for p in walks}
        witness = min((p for p in walks if p[-1] in x['bad']),key=lambda p:(len(p),p),default=None)
        distance = len(witness)-1 if witness else None
        if name=='quotient':
            return [len(reached),len({x['view'][v] for v in reached}),distance] if change else bool(witness)
        if name=='spill':
            return witness if change else [len(reached),distance]
        region = set(x['region'])
        needed = set(x['initial']).union(*(x['edges'][i] for i in region))
        ok = not (needed-region or region.intersection(x['bad']) or x['binding']!=x['request'])
        return [ok,not witness] if change else ok
    if name == 'intervals':
        # Enumerate feasible schedules by choosing the next offer in time order.
        def values(t):
            yield 0
            for a,b,w in x['jobs']:
                if a>=t:
                    for tail in values(b):
                        yield w+tail
        vals = list(values(0))
        return [max(vals),vals.count(max(vals))] if change else max(vals)
    raise ValueError(name)


if __name__ == '__main__':
    total = 0
    for name in CARDS:
        counts = []
        for change in (False,True):
            inputs = list(rows(name,change,DEFAULT_SEED,DEFAULT_SAMPLES))
            predictions = {r['id']:solve(name,r['input'],change) for r in inputs}
            assert len(inputs)==len(predictions)
            check = score(name,change,DEFAULT_SEED,DEFAULT_SAMPLES,predictions)
            assert check['all_passed'],check
            counts.append(check['total'])
        print(name,*counts)
        total += sum(counts)
    print(total,'answers agreed, use then extension')
    from evals.oracles import ORACLES
    events = ('ack','returned','proposed','validated','crashed','refuted')
    histories = [[e for e,keep in zip(events,bits) if keep] for bits in product((False,True),repeat=6)]
    assert len(set(map(mailbox,histories)))==7
    for left,right in product(histories,repeat=2):
        x = dict(events=left,other=right)
        assert ORACLES['delivery'](x,True)==solve('delivery',x,True),x
    print('4096 mailbox subset pairs agreed, 7 retained states')
