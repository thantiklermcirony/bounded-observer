"""Exact finite checks for the R484 follow-up. Needs NumPy and sibling Draft-R484."""
from fractions import Fraction as Q
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Draft-R484'))
from reader import eye, newton, divide, infer


def poly(x, a):
    I = eye(len(x))
    y = I*0
    for c in a:
        y = y@x+c*I
    return y


def deflate(x, root):
    h = eye(len(x))
    scores = []
    for _ in range(len(x)):
        h = h@x
        scores.append(Q(np.trace(h)))
    a = newton(scores)
    while True:
        b,r = divide(a,root)
        if r: return a
        a = b


def interpolant(nodes, fn):
    # descending coefficients with exact arithmetic
    a = [Q(0)]*len(nodes)
    for v in nodes:
        y = [fn(v)]
        for w in nodes:
            if w==v: continue
            y = [(c-w*e)/(v-w) for c,e in zip(y+[0],[0]+y)]
        a = [b+c for b,c in zip(a,y)]
    return a


def same(a,b):
    assert np.array_equal(a,b)


def recover(M, eig, blocks, target):
    # eig supplies proposed roots only. Exact division verifies each one.
    D = len(eig)
    I = eye(D)
    J = eye(D*D)
    a = deflate(M,1)
    E = poly(M,[x/sum(a) for x in a])
    same(E@E,E)
    same(E@M,E)
    same(E,M@E)
    same(I.ravel()@M,I.ravel())
    sigma = (E@I.ravel()).reshape(D,D)*Q(1,D)
    S = (np.kron(sigma,I)+np.kron(I,sigma.T))*Q(1,2)
    v = I.ravel()
    traces = []
    for _ in range(D):
        v = S@v
        traces.append(sum(v[i*D+i] for i in range(D)))
    a = newton(traces)
    for r in eig:
        a,b = divide(a,r)
        assert b==0
    assert a==[1]
    d = sum(x>0 for x in eig)
    R = (poly(S,interpolant(set(eig)|{Q(0)},lambda x:Q(x>0)))@I.ravel()).reshape(D,D)
    same(R@R,R)
    assert np.trace(R)==d
    vals = {(x+y)/2 for x in eig for y in eig}|{Q(0)}
    inv = poly(S,interpolant(vals,lambda x:1/x if x else Q(0)))
    T = inv@E
    a = deflate(T,0)
    H = J-poly(T,[v/a[-1] for v in a])
    same(H@H,H)
    same(H@np.kron(R,R.T),target)
    assert np.trace(H)==sum(m*m for n,m in blocks)
    # Physical swaps on the full space. Signed preparations use the recurrent support.
    def sign(x):
        return (x.swapaxes(0,1)+x.swapaxes(2,3))*Q(1,2)

    def sweep(x):
        u = x.transpose(0,2,1,3).reshape(D*D,-1)
        return (H@u).reshape((D,)*4).transpose(0,2,1,3)

    state = R*Q(1,d)
    w = state
    means = []
    for _ in range(d):
        y = sign(sweep(sign(np.kron(w,state).reshape((D,)*4))))
        f = y.trace(axis1=1,axis2=3)
        c = sign(sweep(y)).trace(axis1=1,axis2=3)
        w = ((d*d+1)*f+c)*Q(1,d*d+2)
        means.append(np.trace(w))
    assert infer(d,means)==sorted(blocks)
    from clock import operator, contract, threshold
    for k in range(2, min(3 if D<=3 else 2,D)+1):
        A = operator(D,k)
        for channel in [J,M,M@M,E]:
            q = np.asarray(channel,dtype=float)
            # The adjoint norm has Q Q^dagger in the contraction, reversing R484.
            w = contract(A,q@q.T,True)
            assert w >= -1e-9
            if max(m for n,m in blocks)>=k:
                assert w+1e-9>=float(threshold(D,k))
            elif channel is E:
                assert abs(w)<1e-9
    print('D',D,'| supported',d,'| recovered',infer(d,means),'| protected',max(m for n,m in blocks))


def case(config,extra):
    # Each block lists a stationary distribution on A and multiplicity m.
    # Each extra level drains with certainty into one indicated basis state.
    d = sum(len(p)*m for p,m in config)
    D = d+len(extra)
    I = eye(D)
    reset = eye(D*D)*0
    target = reset.copy()
    k = 0
    for p,m in config:
        n = len(p)
        for i,a in enumerate(p):
            for j in range(n):
                op = I*0
                op[k+i*m:k+(i+1)*m,k+j*m:k+(j+1)*m] = eye(m)
                z = np.kron(op,op)
                reset += a*z
                target += Q(1,n)*z
        k += n*m
    for j,x in enumerate(extra):
        op = I*0
        op[x,d+j] = 1
        reset += np.kron(op,op)
    # The example channels settle after two resets. Calibration uses the lazy channel.
    true = reset@reset
    same(true@reset,true)
    eig = [Q(x,D) for x in (true@I.ravel()).reshape(D,D).diagonal()]
    recover((eye(D*D)+reset)*Q(1,2),eig,[(len(p),m) for p,m in config],target)


if __name__=='__main__':
    case([([Q(1)],2)],[0])
    case([([Q(1,3),Q(2,3)],2)],[0])
    case([([Q(1)],1),([Q(1)],2)],[1])
    case([([Q(1)],1)],[0,0])
    case([([Q(1,3),Q(2,3)],1)],[])
    print('Five exact support, projection and memory reconstructions passed.')
    print('Floating-point alternating tests passed at steps zero, one, two and full projection.')
