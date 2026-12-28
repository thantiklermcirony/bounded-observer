"""R359 mixed-input route witness. Model calculations only. NumPy."""
from math import sqrt, log2, comb
from fractions import Fraction as F
import numpy as np
from slots import S, I, P, bank, check


def binary(x):
    return -sum(p*log2(p) for p in [x,1-x] if p>0)


def block(a,wrong):
    # First axis reflection. Block 1 reads the first coordinate backwards.
    ops = []
    for sector in range(2):
        good = (sector==int(wrong))
        w = a if good else 1-a
        rows = bank(1) if good else [P[0] @ u for u in bank(-1/3)]
        for row in rows:
            v = np.zeros((4,2),complex)
            v[2*sector:2*sector+2] = row*sqrt(w/4)
            ops.append(v)
    check(sum(v.conj().T @ v for v in ops),I)
    return lambda rho: sum(v @ rho @ v.conj().T for v in ops)


def panel(error):
    a = 1-3*sqrt(3)*error
    copies = np.array([np.kron(np.diag([1,-1]),P[0]),
                       np.kron(I,P[1]),np.kron(I,P[2])])
    marks = np.diag([1,1,0,0])
    gap = []
    for j in range(2):
        states = []
        for i in range(2):
            wrong = bool(i*j)
            chan = block(a,wrong)
            states.append(chan(I/2))
            for s in S.T:
                x = s/sqrt(3)
                rho = (I+sum(f*g for f,g in zip(x,P)))/2
                out = chan(rho)
                ideal = x*np.array([-1 if wrong else 1,1,1])
                ans = np.array([np.trace(e @ out) for e in copies])
                check(abs(ans-ideal)/2,error)
            check([np.trace(e @ states[-1]) for e in copies],np.zeros(3))
        delta = states[0]-states[1]
        dist = np.linalg.norm(delta,ord='nuc')/2
        gap.append(dist)
        check(np.trace(marks @ delta),dist)
    check(gap,np.array([0,2*a-1]))
    return a,1-binary(a)


def tail(n,k,r):
    den = 1000
    term = comb(n,k)*r**k*(den-r)**(n-k)
    value = term
    for i in range(k,n):
        term,rem = divmod(term*(n-i)*r,(i+1)*(den-r))
        assert rem == 0
        value += term
    return F(value,den**n)


def score(rows):
    if len(rows)!=48 or not all(type(k) is int and 0<=k<=1200 for k in rows):
        raise ValueError('Use 48 preselected signed-match counts out of 1200.')
    return all(882<=k<=1010 for k in rows)


def test():
    assert 3*(2*F(7886,10000)-1)**2<1<3*(2*F(7887,10000)-1)**2
    assert 108*F(962,10000)**2<1
    assert 7887-962+50<=6980 and 7886+962-50>=8770
    bad = max(tail(1200,882,698),tail(1200,190,123))
    miss = 48*(tail(1200,319,217)+tail(1200,1011,794))
    assert bad<F(264,100000) and miss<F(221,100000)
    assert score([882,1010]+[946]*46)
    assert not score([881]+[946]*47) and not score([1011]+[946]*47)
    print('57600 trials. Error upper bounds',float(bad),float(miss))


if __name__=='__main__':
    for x in np.linspace(0.,1/(6*sqrt(3)),101):
        panel(x)
    print('101 visibility levels. Each has four CPTP channels and 48 target comparisons.')
    for eta in [0.,.01,.02,.05,1/(6*sqrt(3))]:
        a,b = panel(eta)
        print(f'error {eta:.7f}  mixed guess {a:.7f}  bits {b:.7f}')
    test()
