"""Exact simulation with unnormalized signed updates. Requires NumPy."""
from fractions import Fraction as Q
from math import prod
import numpy as np


def eye(d):
    return np.eye(d, dtype=object)


def newton(powers):
    a = [Q(1)]
    for k in range(1, len(powers)+1):
        a.append(-sum(a[k-j]*powers[j-1] for j in range(1, k+1))/k)
    return a  # descending


def divide(a, x):
    b = [a[0]]
    for y in a[1:]:
        b.append(y+x*b[-1])
    return b[:-1], b[-1]


def design(d, pair_scores):
    a = newton([d*d*p for p in pair_scores])
    c = 0
    while True:
        h, r = divide(a, 1)
        if r: break
        c += 1
        a = h
    assert c >= 1
    return [x/sum(a) for x in a[::-1]], c


def infer(d, readings):
    b = d*d+1
    a = newton([d*(d*(b+1))**k*v for k,v in enumerate(readings,1)])
    labels = []
    for n in range(1,d+1):
        for m in range(1,d//n+1):
            t = b*Q(m,n)+Q(1,n*n)
            count = 0
            while True:
                h,r = divide(a,t)
                if r: break
                count += 1
                a = h
            assert count % (m*n) == 0
            labels.extend([(n,m)]*(count//(m*n)))
    assert a == [1]
    return labels


def simulate(name, gates, expected, denominator=None):
    d = len(gates[0])
    I = eye(d)
    if denominator is None:
        assert all(np.array_equal(g.T@g, I) for g in gates)
        denominator = len(gates)
    assert np.array_equal(sum(g.T@g for g in gates), denominator*I)
    assert np.array_equal(sum(g@g.T for g in gates), denominator*I)
    U = sum(np.kron(g,g) for g in gates)  # real examples, row-major
    nonnormal = not np.array_equal(U.T@U,U@U.T)
    # Average over all histories without enumerating the tree
    p = [eye(d*d)]
    for _ in range(d*d):
        p.append(U@p[-1])
    scores = [Q(np.trace(v),d*d*denominator**j) for j,v in enumerate(p) if j]
    coefs, mult = design(d,scores)
    P = sum(w*mat for w,mat in zip((c/denominator**t for t,c in enumerate(coefs)),p))
    assert np.array_equal(P.T,P) and np.array_equal(P@P,P)
    assert np.trace(P) == mult and np.array_equal(U@P,denominator*P)
    # Only a sparse implementation of P, no sector decomposition.
    rows = [(a//d,a%d,b//d,b%d,P[a,b]) for a,b in zip(*np.nonzero(P))]

    def sweep(x):
        y = np.zeros_like(x)
        for a,b,c,e,w in rows:
            y[a,:,b,:] += w*x[c,:,e,:]
        return y

    def sign(x):
        return (x.swapaxes(0,1)+x.swapaxes(2,3))*Q(1,2)

    def both(v):
        y = sign(sweep(sign(np.kron(v,I*Q(1,d)).reshape((d,)*4))))
        return y.trace(axis1=1,axis2=3), sign(sweep(y)).trace(axis1=1,axis2=3)

    init = I*Q(1,d)
    b = d*d+1
    v = init
    readings = []
    for _ in range(d):
        f,c = both(v)
        v = (b*f+c)*Q(1,b+1)
        readings.append(np.trace(v))
    labels = infer(d,readings)
    assert sorted(expected) == labels
    assert mult == sum(m*m for n,m in labels)
    v = init
    signals = []
    for j in range(1,d):
        f,c = both(v)
        v = d*d*both(f)[0]-j*j*d*c
        w = d*np.trace(v)
        assert w == sum(n*m*prod(Q(m*m-i*i,n*n) for i in range(1,j+1)) for n,m in labels)
        assert (w>0) == (max(m for n,m in labels)>j)
        signals.append(w/prod([d]+[d*d-i*i for i in range(1,j+1)]))
    print(name, '| D',d,'| nonnormal',nonnormal,'| fixed',mult,'| filter degree',len(coefs)-1)
    print('  recovered', labels,'| normalized signals', ', '.join(map(str,signals)))
    return scores, readings, signals


if __name__ == '__main__':
    Z = np.diag([1,-1]).astype(object)
    X = eye(2)[::-1]
    I = eye(2)
    A = simulate('separate flips',[np.kron(Z,I),np.kron(I,Z)],[(1,1)]*4)
    B = simulate('shared factor',[np.kron(Z,I),np.kron(X,I)],[(2,2)])
    assert A[0] == B[0] and A[1] != B[1] and B[2][0] == Q(1,20)
    s = eye(3)[[1,2,0]]
    t = eye(3)[[1,0,2]]
    simulate('three-cycle and reflection',[s,t],[(1,1),(2,1)])
    simulate('repeated permutation action',[np.kron(s,I),np.kron(t,I)],[(1,2),(2,2)])
    simulate('everything still',[eye(4)],[(1,4)])
    simulate('unequal copies',[np.diag([1,1,1,-1,-1]).astype(object)],[(1,3),(1,2)])
    simulate('periodic rotation',[s],[(1,1)]*3)
    H = (eye(4)*2-np.ones((4,4),dtype=object))*Q(1,2)
    g = np.diag([1,1,1,-1]).astype(object)
    h = eye(4)[[0,1,3,2]]
    simulate('hidden basis',[H@g@H,H@h@H],[(1,2),(2,1)])
    print('Exact calibration, two-carrier reconstruction and all memory thresholds passed.')
