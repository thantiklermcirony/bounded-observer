"""Test the squared transverse potential on random conserving instruments."""
from math import sqrt
import numpy as np
p=(5-np.sqrt(5))/10;q=1-p
A,B=np.sqrt([[p,0.,q,0.],[0.,q,0.,p]])
plus=np.array([1.,1.])/np.sqrt(2)
msgs=[(A+B)/np.sqrt(2),(A-B)/np.sqrt(2)]
rng=np.random.default_rng(49915)
count=0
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
    def pot(M):
        z=np.trace(M).real
        return weight(M)**2/z if z>0 else 0.
    hidden=sum(pot(M) for M in children)
    assert D**2 <= 2*(pot(R)-hidden)+1e-10
    for k in (0.,.1,.8,1.):
        # Asymmetric report, binary outputs. Row order matches msgs.
        K=np.array([[k,1-k],[0.,1.]])
        tau=sum((a-b)**2/(2*(a+b)) for a,b in K.T if a+b)
        informed=sum(pot((a*x+b*y)/2) for x,y in zip(*states) for a,b in K.T)
        assert -1e-10<=informed-hidden<=32*tau/27+1e-10
        assert D**2 <= 2*(pot(R)-informed+32*tau/27)+1e-10
for g in (1.,sqrt(5)-1,1+sqrt(5)):
    for s in (0.,1e-6,.02,.24,.5,.91,.999999,1.):
        for w in (0.,.4,1.):
            z=w*sqrt(s*(1-s))
            for _ in range(24):
                turn(np.array([[s,z],[z,1-s]]),g)
print(count,"conserving devices on all three useful gaps")
print(count*4,"report channels, including deterministic and uninformative limits")
