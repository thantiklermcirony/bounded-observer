"""R358. Independent single-pulse calibration and paired-pulse check.
Run from this folder with python -B reference.py. No data or third-party modules.
"""
from fractions import Fraction as F
from math import comb, factorial


def tail(n, k, p):
    """Exact P(X >= k) for Bin(n,p)."""
    a, b = p.numerator, p.denominator
    q = b-a
    # Generate the numerator recursively with integer arithmetic.
    term = comb(n, k)*a**k*q**(n-k)
    acc = term
    for j in range(k, n):
        term, rem = divmod(term*(n-j)*a, (j+1)*q)
        assert not rem
        acc += term
    return F(acc, b**n)


def score(cal, joint, phase):
    if [len(x) for x in (cal, joint, phase)] != [3, 4, 3]:
        raise ValueError('Three calibration, four joint and three phase counts required.')
    for counts, n in ((cal, 1000), (joint, 700), (phase, 700)):
        if any(type(k) is not int or k < 0 or k > n for k in counts):
            raise ValueError('Supply integer counts within the trial budget.')
    if sum(joint) != 700:
        raise ValueError('The four joint counts must add to 700.')
    if max(cal[:2]) > 560 or cal[2] < 980:
        return 'calibration inconclusive'
    if min(joint) < 130 or min(phase) < 304 or max(phase) > 396:
        return 'main test inconclusive'
    return 'reject small class'


def single():
    assert F(7,10)**2*(F(1,4)-F(12,100)) > 4*F(12,100)**2
    bad_cal = max(tail(1000, 980, F(965,1000)), tail(1000, 440, F(395,1000)))
    bad_main = max(tail(700, 130, F(135,1000)), tail(700, 304, F(385,1000)))
    target_cal = 2*tail(1000, 561, F(505,1000)) + tail(1000, 21, F(5,1000))
    target_main = 4*tail(700, 571, F(755,1000)) + 6*tail(700, 397, F(505,1000))
    assert max(bad_cal, bad_main) < F(433,100000)
    assert target_cal+target_main < F(413,100000)
    print('5800 launches. Single pulse, unknown reference state and readout.')
    print('Pass bounds for small class (two cases)',float(bad_cal),float(bad_main))
    print('Failure bounds for target (sum)',float(target_cal),float(target_main),
          float(target_cal+target_main))
    yes = ([560, 560, 980], [130, 130, 130, 310], [304, 396, 350])
    assert score(*yes) == 'reject small class'
    for row, column, step in [(0,0,1), (0,1,1), (0,2,-1), (1,0,-1), (2,0,-1), (2,1,1)]:
        test = [x.copy() for x in yes]
        test[row][column] += step
        if row == 1:
            test[1][3] -= step
        assert score(*test).endswith('inconclusive')


def double():
    # At most twenty errors in 2000 calibration trials.
    # Bound P(S<=20) by E[u^S]/u^20 <= exp(-(1-u)M)/u^20.
    M = 1000*(1-(1+F(19,20)**2)/2-F(1,100))
    u = 20/M
    x = (1-u)*M
    exp_lower = sum(x**j/factorial(j) for j in range(90))
    weak = 1/(u**20*exp_lower)
    target = tail(2000, 21, F(5,1000))
    assert weak < F(4,1000) and target < F(1542,10**6)
    print('2000 additional calibration shots for the 1600-shot design.')
    print('Independent pair pass, weak orientation. Upper bound',float(weak))
    print('Perfect reference calibration fail with drift. Upper bound',float(target))
    # A shared random sign evades the square-of-mean assumption.
    z = (1j,-1j)
    assert sum(z)/2 == 0 and sum(x*x for x in z)/2 == -1
    assert sum(x*y for x in z for y in z)/4 == 0


if __name__ == '__main__':
    single()
    double()
