"""Audit two frozen offer rules using aggregate outcomes. No action or network access."""
import argparse
import csv
from collections import Counter
from fractions import Fraction
from io import StringIO
from math import comb, fsum
from pathlib import Path

HEADER = ['id', 'allowed', 'signal', 'basic', 'extra', 'arm']
OUT = ['id', 'assigned', 'ease', 'status']
HERE = Path(__file__).resolve().parent
TAIL = .0125  # four one-sided limits, total error budget .05
TARGET = .10  # illustrative all-occasion margin

def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def tail(n, k, p):
    """P(Bin(n,p) >= k). Recur away from the mode, then normalize."""
    m = int((n+1)*p)
    a = [0.]*(n+1)
    a[m] = 1.
    for i in range(m, n):
        a[i+1] = a[i]*((n-i)/(i+1))*(p/(1-p))
    for i in range(m, 0, -1):
        a[i-1] = a[i]*(i/(n-i+1))*((1-p)/p)
    return fsum(a[k:])/fsum(a)


def lower(n, k):
    if not k:
        return 0.
    lo, hi = 0., 1.
    for _ in range(40):
        p = (lo+hi)/2
        if tail(n, k, p) < TAIL:
            lo = p
        else:
            hi = p
    return max(0., lo-1e-9)  # outward buffer for floating-point inversion


def limits(n, d, wins, missing):
    require(all(type(v) is int and v >= 0 for v in (n, d, wins, missing))
            and 1 <= n <= 100000 and wins+missing <= d <= n, 'invalid counts')
    q = lower(n, d), 1-lower(n, n-d)
    diff = 2*lower(d, wins)-1, 1-2*lower(d, d-wins-missing)
    corners = [v*w for v in q for w in diff]
    return q, diff, (min(corners), max(corners))


def table(f, header, n):
    rows = csv.reader(f, strict=True)
    require(next(rows, None) == header, 'wrong header')
    data = []
    for i, row in enumerate(rows, 1):
        require(i <= n and len(row) == len(header) and row[0] == str(i),
                'expected one row per ordered ID, no extras')
        data.append(row[1:])
    require(len(data) == n, 'missing record')
    return data


def direction(allowed, signal, b, e, why):
    require(allowed in ('yes','no') and signal in ('ok','fail'), why)
    require(b in ('offer','quiet') and e in ('offer','quiet'), why)
    require(allowed == 'yes' or b == e == 'quiet', why)
    require(signal == 'ok' or b == e, why)
    return b != e


def shadow(log, n):
    require(type(n) is int and 1 <= n <= 100000, 'invalid fixed denominator')
    ledger = table(log, HEADER[:-1], n)
    d = sum(direction(*row, f'inconsistent record {i}') for i,row in enumerate(ledger,1))
    upper = 1-lower(n,n-d)
    return d, upper


def audit(assignments, reports, n):
    require(type(n) is int and 1 <= n <= 100000, 'invalid fixed denominator')
    ledger = table(assignments, HEADER, n)
    results = table(reports, OUT, n)
    count = Counter()
    for i, ((allowed, signal, b, e, arm), (assigned, y, status)) in enumerate(
            zip(ledger, results, strict=True), 1):
        why = f'inconsistent record {i}'
        direction(allowed,signal,b,e,why)
        require(arm == 'same' if b == e else arm in ('extra','basic'), why)
        require(assigned == (e if arm == 'extra' else b), why)
        require(y in ('yes','no','?') and status in ('clear','stop','concern','?'), why)
        count['fail'] += signal == 'fail'
        count['no_offer'] += allowed == 'no'
        count['flag'] += status != 'clear'
        count[arm,y] += 1
        if b != e:
            count[e] += 1
    return count


def summary(c, n):
    d = c['offer']+c['quiet']
    wins = c['extra','yes']+c['basic','no']
    m = c['extra','?']+c['basic','?']
    q, diff, gain = limits(n, d, wins, m)
    print(f"All {n} | signal failed {c['fail']} | offer excluded {c['no_offer']} | status flags {c['flag']}")
    print(f"Disagree {d} | extra alone offers {c['offer']} | basic alone offers {c['quiet']}")
    for arm in ('extra','basic','same'):
        print(f"{arm} yes/no/unknown", *(c[arm,y] for y in ('yes','no','?')))
    print(f"Score among disagreements {wins} to {wins+m} of {d}")
    print(f"All-occasion score estimate range {(2*wins-d)/n:+.5f} to {(2*(wins+m)-d)/n:+.5f}")
    for title, (lo,hi) in [('Disagreement share', q), ('Conditional gain', diff), ('Overall gain', gain)]:
        print(f"{title} [{lo:.5f}, {hi:.5f}]")
    if c['flag']:
        print('Withheld. Stop, concern or unresolved status requires independent review.')
    elif gain[0] > TARGET:
        print('Above illustrative +0.10 on this outcome alone.')
    elif gain[1] < TARGET:
        print('Below illustrative +0.10 on this outcome.')
    else:
        print('Inconclusive at illustrative +0.10.')
    print('Assumes fixed independent visits, fair assignment and identical burden.')
    print('No treatment, recommendation or human validation.')


def test():
    for p in (Fraction(1,10), Fraction(1,2), Fraction(9,10)):
        for n in range(1,21):
            exact = Fraction()
            for k in range(n,-1,-1):
                exact += comb(n,k)*p**k*(1-p)**(n-k)
                assert abs(tail(n,k,float(p))-float(exact)) < 2e-14
    for n in range(1,31):
        for k in range(1,n+1):
            x = lower(n,k)
            assert tail(n,k,x) <= TAIL <= tail(n,k,x+2e-9)
    q, diff, gain = limits(100, 0, 0, 0)
    assert q[0] == 0 and .0428 < q[1] < .043 and diff == (-1,1) and gain[1] < TARGET
    assert limits(100,100,100,0)[2][0] > TARGET
    assert limits(100,100,0,100)[2] == (-1,1)
    # All yes/no potential outcomes, across both equally likely assignments.
    for extra in (0,1):
        for basic in (0,1):
            assert 2*((extra+(1-basic))/2)-1 == extra-basic
    a, r = [(HERE/name).read_text(encoding='utf8') for name in ('assignments.csv','reports.csv')]
    c = audit(StringIO(a),StringIO(r),20)
    assert (c['offer'], c['quiet'], c['extra','yes'], c['basic','no'], c['extra','?']) == (4,4,3,3,1)
    bad = [(a, r, 19), (a, r, 21), (a, r+'\n', 20),
           (a.replace('2,yes,ok','1,yes,ok'), r, 20),
           (a, r.replace('1,offer','1,quiet'), 20),
           (a.replace('1,yes,ok','1,no,ok'), r, 20),
           (a.replace('1,yes,ok','1,yes,fail'), r, 20),
           (a.replace('offer,extra','offer,same'), r, 20),
           (a.replace('offer,same','offer,basic'), r, 20),
           (a, r.replace('?,clear',',clear'), 20),
           (a, r.replace('1,offer','2,offer'), 20)]
    for x,y,n in bad:
        try:
            audit(StringIO(x),StringIO(y),n)
        except ValueError:
            continue
        raise AssertionError('invalid logs accepted')
    assert audit(StringIO(a),StringIO(r.replace('?,clear','?,stop')),20)['flag'] == 2
    with (HERE/'shadow.csv').open(encoding='utf8',newline='') as f:
        d, u = shadow(f,100)
    assert d == 0 and u == gain[1]
    print('Rational tails, interval inversion, edge cases and 11 invalid log pairs checked.')
    print('Synthetic example only.')
    summary(c, 20)
    print(f'Zero disagreements in 100 gives an overall upper limit of {gain[1]:.5f}.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument('--shadow',type=Path)
    source.add_argument('--logs', nargs=2, type=Path, metavar=('ASSIGNMENTS','REPORTS'))
    parser.add_argument('--n', type=int)
    args = parser.parse_args()
    if args.logs is None and args.shadow is None and args.n is None:
        test()
    elif (args.logs is None and args.shadow is None) or args.n is None:
        parser.error('provide a log source and a predetermined denominator')
    elif args.shadow is not None:
        try:
            with args.shadow.open(encoding='utf-8-sig',newline='') as f:
                d,u = shadow(f,args.n)
            print(f'Rule differences {d} of {args.n}, upper limit {u:.5f}.')
            print('Information only. Assumes independent records and identical burden.')
            print('No outcomes. No treatment, recommendation or human validation.')
        except (ValueError, csv.Error, OSError) as exc:
            parser.error(str(exc))
    else:
        try:
            with (args.logs[0].open(encoding='utf-8-sig',newline='') as a,
                  args.logs[1].open(encoding='utf-8-sig',newline='') as r):
                summary(audit(a,r,args.n),args.n)
        except (ValueError, csv.Error, OSError) as exc:
            parser.error(str(exc))
