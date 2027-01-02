"""Synthetic finite-table checks for Split.md. Only numpy, no data or network."""
from math import pi,sqrt
from itertools import combinations
import numpy as np
I=np.eye(2)
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1,-1])
P=(I-Z)/2
def site(n,i,a):
    return np.kron(np.eye(2**(n-1-i)),np.kron(a,np.eye(2**i)))
def unitary(H,t):
    w,V=np.linalg.eigh(H)
    return (V*np.exp(-1j*t*w))@V.conj().T
def grid(d):
    return np.array([i*.35+j*sqrt(2)*.35 for i in range(d*d) for j in range(d*d-i)])
def table(H,signs,R,ts):
    val,V=np.linalg.eigh(H)
    dif=(val[:,None]-val[None,:]).reshape(-1)
    waves=np.exp(-1j*ts[:,None]*dif)
    def tr(A):return V.conj().T@A@V
    present=set()
    for i,j in combinations(range(len(signs)),2):
        A,B=signs[i],signs[j]
        base=tr((A@R+R@A)/2)
        forward=(waves*base.flatten()).reshape((-1,len(H),len(H)))
        backward=waves.conj()*tr(A).flatten()
        U=tr(B)
        mid=((forward-U@forward@U)/2).reshape(backward.shape)
        # Max over a full table on d<=4. For larger d a Gram identity checks the
        # sum of squared entries of the same table without materialising it.
        if len(H)<=4:
            score=np.linalg.norm(mid@backward.conj().T)/len(ts)
        else:
            # Orthogonal factorization avoids the roundoff from trace(G1 G2)
            _,r=np.linalg.qr(mid,mode='reduced')
            _,s=np.linalg.qr(backward,mode='reduced')
            score=np.linalg.norm(r@s.conj().T)/len(ts)
        if score>1.e-8:present.add((i,j))
        else:assert score<1.e-11
    return present
def components(n,pairs):
    rem=set(range(n));parts=[]
    while rem:
        c={min(rem)}
        while True:
            add={v for e in pairs if set(e)&c for v in e}-c
            if not add:break
            c|=add
        rem-=c
        parts.append(sorted(c))
    return parts
def check(name,H,Q,R,truth,times=None):
    ts=grid(len(H)) if times is None else times
    edges=table(H,Q,R,ts)
    result=components(len(Q),edges)
    print(name,'pairs of waits',len(ts)**2,'parts',result)
    assert result==truth
def main():
    x,y,z,w=[site(2,i,a) for a in [X,Z] for i in [0,1]]
    R=np.eye(4)/4
    Q=[z,w]
    check('diagonal sectors',z@w,Q,R,[[0],[1]])
    check('conditional sector',np.kron(X,P),Q,R,[[0],[1]])
    check('single grid alias',x@y,Q,R,[[0],[1]],np.arange(30)*pi)
    check('second delay',x@y,Q,R,[[0,1]])
    check('no drift, incompatible questions',0*x,[z,x,w,y],R,[[0,1],[2,3]])
    # A connected two-bit system with only multi-flips and one single direction.
    H=x@y+.63*x+.19*w+.34*z
    H3=np.kron(I,H)+.74*np.kron(X,np.eye(4))
    Q3=[site(3,i,Z) for i in range(3)]
    rng=np.random.default_rng(587)
    A=rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
    R=A@A.conj().T;R=R/R.trace()
    check('simultaneous',H3,Q3,R,[[0,1],[2]])
    phase=np.diag(np.exp(1j*rng.normal(size=8)))
    M=phase@H3@phase.conj().T
    check('nonlocal rephasing',M,Q3,R,[[0,1],[2]])
    assert abs(M[1,0]-M[5,4])>.01
    # Construct a reachable faithful reset on the whole 8-level example.
    R=np.zeros((8,8));R[0,0]=1
    U,V=unitary(M,.35),unitary(M,.35*sqrt(2))
    ranks=[1]
    for _ in range(7):
        R=(R+U@R@U.conj().T+V@R@V.conj().T+sum((R+z@R@z)/2 for z in Q3))/6
        ranks.append(int(np.linalg.matrix_rank(R,tol=1e-12)))
    print('ranks after randomizing',ranks)
    assert ranks[-1]==8
    check('mixed from a point',M,Q3,R,[[0,1],[2]])
    # Silent sector where the full-register conclusion would be false.
    silent=np.kron(P,x@y)
    check('unreached sector',silent,Q3,np.kron(I-P,np.eye(4))/4,[[0],[1],[2]])
    check('both sectors',silent,Q3,np.eye(8)/8,[[0,1],[2]])
if __name__=='__main__':main()
