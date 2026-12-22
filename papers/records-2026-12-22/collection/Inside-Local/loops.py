"""Packet loops that saturate the two-orbit distance bound.
Exact on the one-packet per side sector, with general occupation controls.
"""
from fractions import Fraction as F
import numpy as np

def sites(r,d):
    assert r>=1 and d>=r
    return [min(k,r-k) for k in range(r)]+[d-min(k,r-k) for k in range(r)]

def schedule(r,d):
    # Two shift permutations followed by a controlled phase. For odd r,
    # act on the adjacent, motionless pair immediately after its idle hop.
    pos=sites(r,d)
    perm=[(k//r)*r+(k+1)%r for k in range(2*r)]
    mid=((r+1)//2)%r
    c=[mid,r+mid]
    if d>r:c=[]
    assert sorted(perm)==list(range(2*r))
    assert all(abs(pos[i]-pos[perm[i]])<=1 for i in range(2*r))
    for k in c:
        src=perm.index(k)
        for j in c:
            assert abs(pos[j]-pos[src])<=1
            assert abs(pos[perm.index(j)]-pos[k])<=1
    return perm,c

def step(r,d,w):
    perm,c=schedule(r,d)
    out=sum(1<<perm[i] for i in range(2*r) if w & (1<<i))
    return out,(-1 if c and all(out & (1<<j) for j in c) else 1)

def rank_by_returns(g,r):
    # Verify the exact Gram entries before the numerical cross-check.
    assert g[0]==g[r]==1
    assert all(g[j]==g[1] for j in range(1,r))
    assert r==1 or g[1] in (0,F(1,2))
    k=np.arange(r+1)
    M=np.array(g,dtype=float)[np.abs(k[:,None]-k[None,:])]
    assert np.linalg.matrix_rank(M)==r and np.linalg.matrix_rank(M[:r,:r])==r
    assert np.max(abs(M[:,-1]-M[:,0]))==0
    return r

def run(r,d):
    clean=[0,1<<r,1,(1<<r)+1]
    logs={}
    for w in clean:
        z,sgn=w,1
        trace=[]
        for t in range(2*r+1):
            trace.append((z,sgn))
            z,a=step(r,d,z)
            sgn*=a
        logs[w]=trace
    g,h=[],[]
    wins=[]
    for t in range(2*r+1):
        g.append(int(logs[1][t][0]==1)*logs[1][t][1])
        h.append(F(1+int(logs[1<<r][t][0]==(1<<r))*logs[1<<r][t][1],2))
        row=[]
        for i in (0,1):
            x,y=logs[clean[2*i]][t],logs[clean[2*i+1]][t]
            # Final Bob sign expectation conditioned on initial +, summing over
            # unobserved wires. Initial - gives its negative.
            row.append((x[1]*y[1]) if x[0]^y[0]==(1<<r) else 0)
        # Guess 1 if the receiver sign changed.
        wins.append(F(1,2)+F(row[0]-row[1],4))
    assert all(z==F(1,2) for z in wins[:r])
    assert wins[r]==(1 if d==r else F(1,2)) and wins[2*r]==F(1,2)
    assert rank_by_returns(g,r)==rank_by_returns(h,r)==r
    return wins[r]

def varied():
    # Independent random finite unitaries. Check the recurrence and its
    # centered version with a Gram matrix built from the evolved columns.
    rng=np.random.default_rng(20261222)
    count=0
    for r in range(1,10):
        for s in range(1,10):
            def unit(k):
                return np.linalg.qr(rng.normal(size=(k,k))+1j*rng.normal(size=(k,k)))[0]
            A,B=unit(r),unit(s)
            x,y=A[:,0],B[:,0]
            for U,v in ((A,x),(B,y)):
                k=len(v)
                O=np.column_stack([np.linalg.matrix_power(U,t)@v for t in range(k+1)])
                c=np.linalg.solve(O[:,:k],O[:,k])
                K=O.conj().T@O
                assert np.max(abs(K[:,:k]@c-K[:,k]))<1e-10
                L=np.linalg.matrix_power(U,-(k//2))@O
                assert np.max(abs(L[:,:k]@c-L[:,k]))<1e-10
            count+=1
    print(count,'complex orbit and centered-window checks passed at 1e-10.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    for r in range(1,33):
        if r<=5:
            out=[step(r,r,x)[0] for x in range(4**r)]
            assert sorted(out)==list(range(4**r))
        p=run(r,r)
        q=run(r,r+1)
        if r in [1,2,3,4,7,12,21,32]:
            print('r=s=%2d   d=%2d   first signal at %2d   score %s   control d+1 %s'%(r,r,r,p,q))
    print('All 32 loop sizes and 32 separated controls passed.')
    print('The control adds one empty site and removes the out-of-range interaction.')
    varied()
