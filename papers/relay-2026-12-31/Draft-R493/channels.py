"""Independent search over conserved isometries, mixed states and optimal readouts."""
import numpy as np
from device import optimal,msgs
from math import sqrt
rng=np.random.default_rng(49304)
def gaussian(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
energies=[0.,1.,sqrt(5),1.+sqrt(5)]
def trial(g,kind,angle):
    # Give every residual energy a four-dimensional space.
    # Round to identify exact coincidences for these seven fixed gaps only.
    total=np.array([e+j*g for e in energies for j in range(2)])
    levels=np.unique(total.round(10))
    rest=np.unique(np.round(np.r_[total,total-g],10))
    n=4*len(rest)
    V=np.zeros((2*n,8),dtype=complex)
    for E in levels:
        loc=np.nonzero(abs(total-E)<1e-8)[0]
        rows=np.array([j*n+4*i+z for j in range(2)
                       for i,R in enumerate(rest) if abs(E-R-j*g)<1e-8 for z in range(4)])
        W=angle*gaussian(len(rows),len(loc))
        for j,k in enumerate(loc):
            row=(k%2)*n+4*np.argmin(abs(rest-energies[k//2]))
            W[np.where(rows==row)[0][0],j]+=1
        V[np.ix_(rows,loc)]=np.linalg.qr(W)[0]
    assert np.linalg.norm(V.conj().T@V-np.eye(8))<1e-11
    assert np.linalg.norm(V*(np.repeat(np.r_[rest,rest+g],4)[:,None]-total[None,:]))<1e-8
    if kind=='equal':c=np.full((2,2),.5)
    elif kind=='stationary':c=np.diag([.6,.4])
    else:
        M=gaussian(2,1 if kind=='pure' else 2)
        c=M@M.conj().T
        c/=np.trace(c)
    outputs=[]
    for m in msgs:
        R=V@np.kron(np.outer(m,m),c)@V.conj().T
        outputs.append(R.reshape(2,n,2,n))
    plus,minus=outputs
    returned=np.trace((plus+minus)/2,axis1=1,axis2=3)
    dist=np.linalg.norm(returned-c,ord='nuc')/2
    delta=np.trace(plus-minus,axis1=0,axis2=2)
    blocks=np.array([delta[i:i+4,i:i+4] for i in range(0,n,4)])
    # Optimize over all binary invariant readouts via positive eigenspaces.
    score=.5+np.sum(abs(np.linalg.eigvalsh(blocks)))/4
    assert score<=optimal(dist)+1e-8
    if g in [0,2,sqrt(5),.5] or kind=='stationary':assert score<.500000001
    return score,dist
labels=['zero','one','sqrt5-1','sqrt5+1','two','sqrt5','half']
for name,g in zip(labels,[0.,1.,sqrt(5)-1,sqrt(5)+1,2.,sqrt(5),.5]):
    rows=[trial(g,k,t) for k in ('pure','mixed','equal','stationary')
          for t in (1e-5,.001,.01,.1,1.,10.) for _ in range(8)]
    print("%8s %d trials   highest observed accuracy %.6f"%(name,len(rows),max(x for x,y in rows)))
print("All 1344 mean distances and optimal invariant readout scores passed.")
