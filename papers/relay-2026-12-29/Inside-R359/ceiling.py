"""R359. Two supply bounds and a hidden common cause. Synthetic examples.
Requires NumPy and SciPy. Exact rationals apart from matrix and LP tests.
"""
from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.optimize import linprog
from slots import I,P,S,check

states = ((1,1),(1,-1),(0,0),(0,-2))
joint = list(product(states,repeat=2))


def exact(w,r,H):
    # r = 9/K including zero for no ratio bound. H = D/16.
    assert F(7,10)<=w<=F(3,4) and 0<=r<=F(3,11)
    low = (2*w-1)/(1-r)
    if H<low:
        return None
    if low>=w*w:
        h = low
        n = 1+h-2*w
        z = F(0)
    else:
        root = max((5*w*w+8*w-4)/9,(w*w+2*w-1)/(2-r))
        h = min(H,root)
        n = max(r*h,(1+h-2*w)/5)
        z = (1+h-2*w-n)/4
    p = (1-h-n)/2
    assert h>=p/3>=n/9 and n>=r*h and 0<=z<=n and h<=H
    assert h+p-2*z==w
    gap = h+4*z-w*w
    assert abs(gap)==max(0,low-w*w,w*w-H-F(4,5)*(1+H-2*w),
                         w*w+2*w-1-(2-r)*H)
    return h,p,n,z,gap


def compare_lp(w,r,H,expected):
    # Relaxation in the commuting Choi eigenbasis. No assumed symmetry.
    poses = list(product((0,1),repeat=2))
    counts = [9,3,3,1]
    flags = np.array([[int((a,b)==(f,g)) for ((f,x),(g,y)) in joint]
                      for (a,b) in poses],float)
    cols = flags/np.array(counts,float)[:,None]
    A = list(cols)
    b = [H]*4
    for i,j in product(range(4),repeat=2):
        if i!=j:
            A.append(float(r)/9*cols[i]-cols[j])
            b.append(0.)
    feat = np.array([[1,x,y,x*y] for ((f,x),(g,y)) in joint],float).T
    fun = feat[-1]
    scores = []
    for sign in (1,-1):
        res = linprog(sign*fun,A_ub=np.array(A),b_ub=np.array(b,float),
                      A_eq=feat[:3],b_eq=[1,float(w),float(w)],method='highs')
        if expected is None:
            assert res.status==2
            return
        assert res.success
        scores.append(sign*res.fun-float(w*w))
    nearest = max(scores[0],0)+min(scores[1],0)
    assert abs(nearest-float(expected[-1]))<1e-8


def rotated():
    # First axis reflection. The three ordinary rotations are the three
    # single errors in the corrected axes. X gives full inversion instead.
    return [I,P[2],P[1]],P[0]


def pairmaps(a):
    normal,minus = rotated()
    A = np.kron(minus,minus)
    ans = []
    for U,V in product(normal,repeat=2):
        B = np.kron(U,V)
        phase = 1j if np.allclose(A @ B,B @ A) else 1.
        check(phase*(A @ B)+np.conj(phase)*(B @ A),0.)
        for s in (1,-1):
            T = np.sqrt(a)*A+phase*s*np.sqrt(1-a)*B
            check(T.conj().T @ T,np.eye(4))
            ans.append(T)
    return ans


def tables(sol,w):
    h,p,n,z,gap = map(float,sol)
    good = [-P[0],P[1],P[2]]
    bad = P
    inputs = [(I+sum(s*v for s,v in zip(col,P))/np.sqrt(3))/2 for col in S.T]
    normal,_ = rotated()
    channels = [(h,good,good,[np.eye(4)]),
                (p,good,bad,[np.kron(I,v) for v in normal]),
                (p,bad,good,[np.kron(v,I) for v in normal])]
    if n:
        channels.append((n,bad,bad,pairmaps(z/n)))
    q = (1+2*float(w))/3
    expect = .5 + q/(2*np.sqrt(3))
    for i,j in product(range(4),repeat=2):
        inp = np.kron(inputs[i],inputs[j])
        prob = np.zeros((3,3,3))
        for mass,g1,g2,rows in channels:
            out = sum(U @ inp @ U.conj().T for U in rows)/len(rows)
            for a,b in product(range(3),repeat=2):
                sign1 = (-1 if a==0 else 1)*S[a,i]
                sign2 = (-1 if b==0 else 1)*S[b,j]
                M = (I+sign1*g1[a])/2
                N = (I+sign2*g2[b])/2
                prob[a,b] += mass*np.array([np.trace(out @ np.kron(v,t)).real
                                      for v,t in [(M,I),(I,N),(M,N)]])
        check(prob[:,:,:2],expect)
        check(prob[:,:,2]-expect**2,gap/27)


if __name__=='__main__':
    for ((f,x),(g,y)) in joint:
        d = f+g-x-y
        assert x*y-f*g<=d and 2*(x*y-f*g)<=d+4*(1-f)*(1-g)
    checks = 0
    for w,K,D in product([F(29,40),F(37,50),F(3,4)], [33,45,60,81,100,180,297,693,900,None],
                         [F(31,4),F(8),F(33,4),F(17,2),F(77,9),F(9),F(10),F(11)]):
        r = F(9,K) if K else F(0)
        sol = exact(w,r,D/16)
        compare_lp(w,r,D/16,sol)
        checks += 1
    print('16 joint eigenvalue cases. Independent LP comparisons:',checks)
    print('  K     D      both   single-each    neither    both-invert    visible covariance')
    for K,D in [(33,11),(81,9),(693,F(77,9)),(297,F(33,4)),(None,8)]:
        w = F(3,4)
        sol = exact(w,F(9,K) if K else F(0),F(D)/16)
        h,p,n,z,gap = sol
        tables(sol,w)
        print('%4s %6s %10s %10s %12s %12s %16s'%(K or 'free',D,h,p,n,z,gap/27))
    tables(exact(F(29,40),F(9,500),F(15,32)),F(29,40))
    print('Six two-qubit constructions, 864 conditional cells, both marginals and joint checked.')
