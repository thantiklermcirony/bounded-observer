"""R359. A visible witness under unknown preparations. Synthetic, NumPy only."""
from fractions import Fraction as F
from math import sqrt
import numpy as np
from slots import S, P, I, check
from batch import pair


def rms(c):
    return np.linalg.norm(c)/12


def bound(K,error=0.):
    if not 33<=K<=81 or not 0<=error<=1/180:
        raise ValueError('Outside the proven parameter interval.')
    w = .75-3*sqrt(3)*error
    return max(0.,(9*(2*w-1)/(K-9)-(1-w)**2)/27)


def observable(plus1,plus2,joint):
    # Matrices indexed by local questions and signal labels (question first).
    # This is a population diagnostic, not a test on raw frequencies.
    a,b,j = map(np.asarray,(plus1,plus2,joint))
    if a.shape!=(12,) or b.shape!=(12,) or j.shape!=(12,12):
        raise ValueError('Expected 12, 12 and 12 x 12 probabilities.')
    if not all(np.isfinite(t).all() for t in (a,b,j)):
        raise ValueError('Incomplete input.')
    if any(np.min(t)<-1e-12 for t in (j, a[:,None]-j, b-j, 1-a[:,None]-b+j)):
        raise ValueError('Inconsistent binary distribution.')
    return rms(j-np.outer(a,b))


def unitary_basis(rng):
    return np.linalg.qr(rng.normal(size=(3,3)))[0] @ np.diag([rng.choice([-1,1]),1,1])


def check_basis(rng):
    # Check the change of coordinates as a matrix identity, not just on one channel.
    A = unitary_basis(rng) @ np.diag(rng.uniform(.45,.88,3)) @ unitary_basis(rng)
    offset = rng.uniform(-.04,.04,(3,1))
    W = unitary_basis(rng)
    R = A @ S/sqrt(3)+offset
    c = sqrt(3)/4 * W @ np.linalg.inv(A).T @ S
    check(c @ R.T,W)
    check(c.sum(axis=1),0.)
    check(np.linalg.norm(c),sqrt(3)/2*np.linalg.norm(np.linalg.inv(A)))
    inputs = [I+sum(a*p.T for a,p in zip(r,P)) for r in R.T]
    Xs = []
    for sign in (1,-1):
        ops = [sign*P[0],P[1],P[2]]
        raw = np.array([np.kron(u,op/2) for op in ops for u in inputs])
        X = sum(w*x for w,x in zip(c.flat,raw))-.5*np.eye(4)
        ideal = (sum(W[i,j]*np.kron(P[j].T,ops[i]) for i,j in np.ndindex(3,3))-np.eye(4))/2
        check(X,ideal)
        good = sign*np.linalg.det(W)>0
        check(np.linalg.eigvalsh(X),[-1,-1,-1,1] if good else [-2,0,0,0])
        Xs.append(X)
    return Xs


def construction(K):
    h = K/(2*(K-9))
    probs = np.array([[h-1/2,.75-h],[.75-h,h]])
    # Local response arrays on either group. Both target signs are allowed.
    for first in (-1,1):
        for second in (-1,1):
            def conditional(sign):
                table = np.diag([sign,1,1]) @ S
                return np.array([.5+q*table.flatten()/(2*sqrt(3)) for q in (1/3,1)])
            a,b = conditional(first),conditional(second)
            left,right = probs.sum(axis=1) @ a,probs.sum(axis=0) @ b
            correlation = observable(left,right,a.T @ probs @ b)
            check(correlation,bound(K))
            check(correlation,float(pair(F(K)))/27)


def finite_error(K,err):
    w = .75-3*sqrt(3)*err
    h = max(w*w,K*(2*w-1)/(K-9))
    n = h-2*w+1
    levels = np.array([h,(w-h)/3,n/9])
    assert np.all(np.diff(levels)<1e-13)
    assert levels[0]/levels[-1]<=K+1e-11
    pr = np.array([[n,w-h],[w-h,h]])
    ans = np.array([.5+a*S.flatten()/(2*sqrt(3)) for a in (1/3,1)])
    p = pr.sum(axis=0) @ ans
    check(abs(p-(.5+5*S.flatten()/(12*sqrt(3)))),err)
    check(observable(p,p,ans.T @ pr @ ans),bound(K,err))


def sharper(rng):
    # Test the sign-preserving step under arbitrary cell errors.
    B = unitary_basis(rng)
    B = B @ np.diag(rng.uniform(.5,1.25,3)) @ B.T
    check(np.sign(B @ S),S)
    check(np.sum(abs(B @ S)),4*np.trace(B))
    err = rng.uniform(0,1/180)
    E = rng.uniform(-2*err,2*err,(3,4))
    T = (5/6*np.eye(3)+sqrt(3)/4*E @ S.T) @ B
    assert np.linalg.norm(T,ord='nuc')+1e-12 >= (5/6-2*sqrt(3)*err)*np.trace(B)


def failure_of_averaging():
    # Exact rational counterexample, corrected axes. State r is stretched by A.
    a = [F(99,100),F(10049,10000),F(10049,10000)]
    assert sum(t*t for t in a)<3
    p = [(1-F(5,6)/t)/2 for t in a]
    s = 1-sum(p)
    K = F(80)
    h = K*(2*s-1)/(K-9)
    n = 1-2*s+h
    assert 0<n<p[0] and h>= (s-h)/3 >= n/9 and h==K*n/9
    def entries(i,j):
        # Mismatches on coordinate i and j only coincide at i=j=0.
        same = n if i==j==0 else F(0)
        return a[i]*a[j]*(same-p[i]*p[j])/3
    cov = [[entries(i,j) for j in range(3)] for i in range(3)]
    mean = sum(map(sum,cov))/9
    square = sum(x*x for row in cov for x in row)/9
    limit = (81-K)/(432*(K-9))
    assert mean<0<limit and square>limit**2
    sign = (np.diag([-1,1,1]) @ S).flatten()
    plus = .5+5*sign/(12*sqrt(3))
    C = np.kron(np.array(cov,dtype=float),np.ones((4,4)))*np.outer(sign,sign)
    z = observable(plus,plus,C+np.outer(plus,plus))
    check(z,sqrt(float(square)))
    print('Anisotropic K=80. Pooled covariance %.9f, lower bound %.9f, RMS %.9f.'
          %(float(mean),float(limit),z))


if __name__=='__main__':
    rng = np.random.default_rng(359)
    for i in range(120):
        a,b = check_basis(rng),check_basis(rng)
        for j,k in np.ndindex(2,2):
            lhs = np.kron(np.eye(4)-a[j],np.eye(4)-b[k])
            # Zero is an upper eigenvalue exactly on the unfavourable block.
            rhs = int(np.linalg.eigvalsh(a[j])[-1]<.1 and np.linalg.eigvalsh(b[k])[-1]<.1)
            assert np.linalg.eigvalsh(lhs)[0] >= rhs-1e-11
    print('240 unknown frames. 480 two-reader operator comparisons passed.')
    for k in range(33,82):
        construction(k)
    print('196 complete paired tables attain the proposed RMS bound.')
    for K in range(33,82):
        for j in range(21):
            finite_error(K,j/3600)
            sharper(rng)
    print('1029 perturbations and 1029 finite-error attaining tables passed.')
    failure_of_averaging()
    for K in (33,45,65,80,81):
        print('K',K,'RMS floor exact %.9f   with .005 error %.9f'%(bound(K),bound(K,.005)))
