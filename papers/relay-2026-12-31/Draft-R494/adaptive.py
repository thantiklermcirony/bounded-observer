"""History-dependent binary experiments, using randomized rotations and phases."""
from math import sqrt
from schedule import solve
from physical import plus,msgs
import numpy as np
rng=np.random.default_rng(49414)
count=0
def F(l):
    x=min(.4,max(0.,1-l*l))
    return sqrt(x*(1-1.25*x))
def weight(R):return 2*abs(R[0,1])
def turn(R,g):
    global count
    count+=1
    # A new conserving isometry per history. Signal, reference, pointer.
    E=np.array([x+g*j for x in (0.,1.,sqrt(5),1+sqrt(5)) for j in [0,1]])
    V=np.zeros((16,8),complex)
    for value in np.unique(E.round(9)):
        cols=np.where(abs(E-value)<1e-8)[0]
        rows=np.where(abs(E.repeat(2)-value)<1e-8)[0]
        shape=(len(rows),len(cols))
        M=rng.normal(size=shape)+1j*rng.normal(size=shape)
        M[::2]+=np.eye(len(cols))*10**rng.uniform(-1,3)
        V[np.ix_(rows,cols)]=np.linalg.qr(M)[0]
    assert np.linalg.norm(V*(E.repeat(2)[:,None]-E[None,:]))<1e-12
    U=V@np.kron(np.eye(4),np.diag([1,np.exp(1j*rng.uniform(0,6.28))]))
    states=[]
    for m in msgs:
        pair=[]
        full=U@np.kron(np.outer(m,m),R)@U.conj().T
        for y in (1,-1):
            proj=np.kron(np.eye(8),(plus*[1,y])[:,None])
            pair.append(np.trace((proj.T@full@proj).reshape(4,2,4,2),axis1=0,axis2=2))
        states.append(pair)
    D=abs(np.trace(states[0][0]-states[1][0]))
    children=np.mean(states,axis=0)
    assert abs(np.trace(children.sum(axis=0)-R))<1e-10
    u=weight(R);v=sum(weight(r) for r in children)
    assert v<=u+1e-10
    assert D<=(u*F(v/u) if u else 0.)+1e-9
    return D,children
for g in (1.,sqrt(5)-1,1+sqrt(5)):
    totals=[]
    for j in range(12):
        states=[np.outer(plus,plus)]
        total=0.
        for n in range(1,7):
            W=sum(weight(R) for R in states)
            data=[turn(R,g) for R in states]
            states=[c for d,pair in data for c in pair]
            d=sum(d for d,_ in data)
            w=sum(weight(R) for R in states)
            assert d<=W*F(w/W)+1.e-9
            total+=d
            assert total<=solve(n)[1]+1.e-9
            assert total**2<=n*(1-w*w)+1e-9
        totals.append(total)
    print("%.6f  12 trees, 6 turns, largest observed sum of contrasts %.7f"%(g,max(totals)))
assert count==2268
print(count,"history-dependent isometries. Branch and aggregate bounds passed.")
