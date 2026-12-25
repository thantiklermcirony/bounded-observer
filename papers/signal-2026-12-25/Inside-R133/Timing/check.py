"""Offline timing audit for one ordered sequence. No intervention or device control.
Use no arguments for synthetic checks. See README.md for the study assumptions.
"""
from argparse import ArgumentParser
import csv
from itertools import product
from math import log, log1p, sqrt, ceil
from random import Random

HEADER = 'visit,timing,access,before,declined,expect,ease,activity,changed,intrusive,worse,retrieved,status'.split(',')
# Scores point toward greater ease, completion and retrieval, lower adverse rates.
# Expectation and changed plans are descriptive. Their signs imply no preference.
SCALE = dict(expect=10, ease=10, activity=1, changed=1, intrusive=1, worse=1, retrieved=1)
CELLS = tuple(product(('early', 'late'), ('H', 'L')))
LABELS = ('mean', 'H', 'L', 'difference', 'late')
TESTS = [(k, t) for k in SCALE for t in LABELS if not (k == 'retrieved' and t == 'late')]
RHO, ALPHA, ZERO_ALPHA = 64, .04, .01


def require(ok, message):
    if not ok:
        raise ValueError(message)


def weights(timing, access):
    a = 1 if timing == 'early' else -1
    g = 1 if access == 'H' else -1
    return dict(mean=a, H=2*a if g == 1 else 0, L=2*a if g == -1 else 0,
                difference=2*a*g, late=2*g if a == -1 else 0)


def width(n):
    """Two-sided radius in units of the maximum absolute per-visit score."""
    return sqrt((n+RHO)*(2*log(len(TESTS)/ALPHA)+log1p(n/RHO)))/n


def first_resolution(target):
    lo, hi = 0, 1
    while width(hi) > target:
        hi *= 2
    while hi-lo > 1:
        m = (lo+hi)//2
        if width(m) <= target:
            hi = m
        else:
            lo = m
    assert width(hi) <= target and (hi == 1 or width(hi-1) > target)
    return hi


def validate(rows, n):
    require(type(n) is int and n > 0 and len(rows) == n, 'Supply every assigned visit in this prefix')
    for i, r in enumerate(rows, 1):
        require(set(r) == set(HEADER) and all(type(x) is str for x in r.values()), 'Invalid row')
        require(r['visit'] == str(i), 'Require visits 1..n in order')
        require((r['timing'], r['access']) in CELLS, 'Unknown assignment')
        require(r['status'] in ('clear', 'stop', 'unknown', 'concern'), 'Unknown status')
        require(r['declined'] in ('0', '1', ''), 'Invalid decline')
        for k, b in dict(before=10, **SCALE).items():
            require(r[k] in tuple(map(str, range(b+1))) + ('',), 'Invalid '+k)


def analyze(rows, n):
    validate(rows, n)
    total = dict.fromkeys(TESTS, 0)
    lost = dict.fromkeys(TESTS, 0)
    flagged = 0
    count = 0
    certificate = True
    for r in rows:
        flagged += int(r['status'] != 'clear' or r['worse'] != '0' or r['intrusive'] != '0')
        if (r['timing'], r['access']) == ('early', 'H'):
            count += 1
            certificate &= r['worse'] == '0'
        w = weights(r['timing'], r['access'])
        for k, t in TESTS:
            if r[k] == '':
                lost[k,t] += abs(w[t])*SCALE[k]
            else:
                polarity = -1 if k in ('intrusive', 'worse') else 1
                total[k,t] += w[t]*polarity*(2*int(r[k])-SCALE[k])
    bounds = {}
    for k, t in TESTS:
        limit = SCALE[k]*(2 if t == 'difference' else 1)
        rad = SCALE[k]*(1 if t == 'mean' else 2)*width(n)
        bounds[k,t] = (max(-limit, (total[k,t]-lost[k,t])/n-rad),
                       min(limit, (total[k,t]+lost[k,t])/n+rad))
    # Sole optional zero-event calculation. Never infer zero risk.
    hidden = None
    if not flagged and count and certificate:
        hidden = min(n-count, ceil(log(ZERO_ALPHA)/log(.75))-1)
    invalid = any(l > h for l,h in bounds.values())
    leak = any(t == 'late' and (l > 0 or h < 0) for (k,t),(l,h) in bounds.items())
    if flagged:
        label = 'hold for safety review'
    elif invalid:
        label = 'check assumptions and data'
    elif leak:
        label = 'check concealment'
    else:
        # Proposed directional test only. Never an approval to act.
        tests = [('ease', 'H', 1), ('ease', 'difference', 1), ('activity', 'H', .10)]
        if any(bounds[k,t][1] < goal for k,t,goal in tests):
            label = 'specified joint target excluded here'
        elif all(bounds[k,t][0] >= goal for k,t,goal in tests):
            label = 'three contrasts clear their targets only'
        else:
            label = 'inconclusive'
    return label, bounds, hidden


def display(rows, n):
    label, limits, hidden = analyze(rows, n)
    print(n, 'ordered visits |', label)
    for cell in CELLS:
        group = [r for r in rows if (r['timing'],r['access']) == cell]
        def observed(k):
            values = [int(r[k]) for r in group if r[k] != '']
            return ('%.3f/%d' % (sum(values)/len(values), len(values))) if values else '-/0'
        print(*cell, len(group), 'descriptive means/observed counts')
        print(' '.join(k+'='+observed(k) for k in ('before', 'declined', *SCALE)))
    print('Statuses', {s:sum(r['status']==s for r in rows) for s in ('clear','stop','unknown','concern')})
    print('Worst-completion simultaneous intervals. Signs as in README.md.')
    print('             '+' '.join('%17s'%t for t in LABELS))
    for k in SCALE:
        print('%12s'%k, ' '.join('[%+7.3f,%+7.3f]'%limits[k,t] if (k,t) in limits else '       n/a' for t in LABELS))
    lower = [(k,t) for k in ('ease','activity','retrieved','intrusive','worse')
             for t in ('H','L') if limits[k,t][1] < 0]
    if lower:
        print('Review adverse directions before interpretation:',lower)
    if hidden is not None:
        print('Possible early H worsening count on visited histories at most', hidden, 'of', n)
    print('No safety clearance, no treatment or long-term inference.')


def example(n, case):
    """Invented histories. No participant or sensor data."""
    rng = Random(133)
    prev = 0
    rows = []
    for i in range(1,n+1):
        early, high = rng.random() < .5, rng.random() < .5
        shift = 3*(1 if high or case == 'salience' else -1) if early else 0
        # A prior assignment can change baseline ease and the present outcome.
        before = 4+prev
        ease = before+shift
        if case == 'leak' and not early:
            ease = 9 if high else 1
        if case == 'missing' and i%2:
            ease = ''
        record = [i,'early' if early else 'late','H' if high else 'L',before,0,
                  (10 if high else 0) if early else 5, ease,
                  int(high or case == 'salience') if early else int(i%2 == 0),
                  0,0,0,1,'clear']
        rows.append(dict(zip(HEADER, map(str,record))))
        prev = int(early)
    return rows


def replay():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for vals in product((0,1), repeat=4):
        eh,el,lh,ll = vals
        want = ((eh+el-lh-ll)/2,eh-lh,el-ll,eh-lh-el+ll,lh-ll)
        for t, truth in zip(LABELS,want):
            assert sum(weights(*cell)[t]*(2*y-1) for cell,y in zip(CELLS,vals)) == 4*truth
    print('All 16 binary response tables and five contrast identities passed.')
    print(len(TESTS),'simultaneous contrasts, all prefixes.')
    for n in (20,100,1000,10000):
        print('n=%d, H ease radius %.3f, H activity radius %.4f before clipping'%(n,20*width(n),2*width(n)))
    print('First complete n with H activity radius <= 0.10 and H ease radius <= 1:',first_resolution(.05))
    print('Synthetic histories only. Ease intervals in points.')
    for case in ('opposite','salience','leak','missing'):
        rows = example(8192,case)
        label, bounds, hidden = analyze(rows,len(rows))
        print(case,'|',label)
        print(' '.join(t+' [%+.3f,%+.3f]'%bounds['ease',t] for t in LABELS))
        assert hidden == 16
        if case == 'opposite':
            assert label.startswith('three') and bounds['ease','L'][1] < -1
            assert bounds['ease','mean'][0] <= 0 <= bounds['ease','mean'][1]
            print('Warning: early L decreases ease and activity. No general advantage.')
        elif case == 'salience':
            assert label.startswith('specified') and bounds['ease','mean'][0] > 1
        elif case == 'leak':
            assert label == 'check concealment'
        else:
            assert label == 'inconclusive'
            complete = analyze(example(8192,'opposite'),8192)[1]
            assert all(bounds[t][0] <= l <= h <= bounds[t][1] for t,(l,h) in complete.items())
    assert .75**17 <= ZERO_ALPHA < .75**16
    rows = example(32,'opposite')
    for patch in (dict(status='stop'),dict(worse='1'),dict(worse=''),dict(intrusive='1')):
        label,_,hidden = analyze(rows[:-1]+[dict(rows[-1],**patch)],len(rows))
        assert label.startswith('hold') and hidden is None
    for bad in (rows[:-1], rows[::-1], rows[:-1]+[rows[0]], rows[:-1]+[dict(rows[-1],ease='11')],
                rows[:-1]+[dict(rows[-1],access='X')], rows[:-1]+[dict(rows[-1],note='')]):
        try:
            analyze(bad,len(rows))
        except ValueError:
            continue
        raise AssertionError('Invalid input accepted')
    print('Zero-event count, hold flags, missing outcomes and malformed sequence checks passed.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('file',nargs='?')
    parser.add_argument('--n',type=int,help='number of assignments so far, including missing visits')
    args = parser.parse_args()
    if args.file is None and args.n is None:
        replay()
    elif args.file is None or args.n is None:
        parser.error('supply both a CSV path and the assignment count')
    else:
        with open(args.file, encoding='utf-8-sig', newline='') as f:
            reader = csv.DictReader(f)
            require(reader.fieldnames == HEADER,'Unexpected header')
            display(list(reader),args.n)
