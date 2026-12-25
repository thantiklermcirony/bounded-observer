"""One fixed primary comparison, no early stopping for efficacy. Binary reports."""
from argparse import ArgumentParser
from math import comb, isclose
from fractions import Fraction


def right_tail(n, p):
    """Return P(X>=k) indexed from 0 to n+1. Recur away from the mode."""
    if not (0 < p < 1 and 1 <= n <= 100000):
        raise ValueError("Expect 1..100000 assignments and probability strictly inside (0,1)")
    m = int((n+1)*p)
    relative = [0.0]*(n+2)
    relative[m] = 1.0
    for i in range(m, n):
        relative[i+1] = relative[i]*((n-i)/(i+1))*(p/(1-p))
    for i in range(m, 0, -1):
        relative[i-1] = relative[i]*(i/(n-i+1))*((1-p)/p)
    for i in range(n-1, -1, -1):
        relative[i] += relative[i+1]
    return [x/relative[0] for x in relative]


def thresholds(n):
    high = right_tail(n, .55)
    low = right_tail(n, .45)
    reject = max(k for k in range(-1,n+1) if low[n-k] <= .025)
    support = next(k for k in range(n+2) if high[k] <= .025)
    return reject, support


def analyze(n, yes_early, no_early, yes_wait, no_wait, missing):
    cells = (yes_early,no_early,yes_wait,no_wait,missing)
    if any(type(k) is not int or k<0 for k in cells) or sum(cells)!=n:
        raise ValueError("Keep every randomized person's assigned outcome, including unknowns")
    lo, hi = thresholds(n)
    wins = yes_early + no_wait
    if wins >= hi:
        return 'above proposed margin on this outcome only'
    if wins+missing <= lo:
        return 'below proposed margin'
    return 'inconclusive'


def test():
    for p in (Fraction(45,100),Fraction(55,100),Fraction(3,5)):
        for n in range(1,41):
            tail = right_tail(n,float(p))
            exact = Fraction()
            for k in range(n,-1,-1):
                exact += comb(n,k)*p**k*(1-p)**(n-k)
                assert isclose(tail[k],float(exact),rel_tol=1e-12)
    print('Small tails verified against exact rational sums.')
    print('n | below if <= | above if >= | chance below if zero effect | chance above if +20pp')
    for n in (50,100,200,400,800,1000):
        lo,hi = thresholds(n)
        print(n,lo,hi,round(right_tail(n,.50)[n-lo],4),round(right_tail(n,.60)[hi],4))
        assert 'above' in analyze(n,hi,0,0,0,n-hi)
        assert 'below' in analyze(n,0,n-lo,0,0,lo)
        assert analyze(n,hi-1,0,0,0,n-hi+1) == 'inconclusive'
        assert analyze(n,0,0,0,0,n) == 'inconclusive'
    try:
        analyze(100,50,0,49,0,0)
        raise AssertionError('Incomplete denominator accepted')
    except ValueError:
        pass
    print('Assignment counts and unknown reports checked. No human IDA observations.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser()
    parser.add_argument('--counts', type=int, nargs=6,
                        metavar=('N','EARLY_YES','EARLY_NO','WAIT_YES','WAIT_NO','UNKNOWN'))
    c = parser.parse_args().counts
    if c is None:
        test()
    else:
        print(analyze(*c))
        print('Assumes one fixed sample size, independent people and independent fair allocation.')
        print('Review both actual group counts, missingness, harm and later return separately.')
