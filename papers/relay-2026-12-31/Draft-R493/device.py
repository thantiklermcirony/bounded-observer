"""The saturating device, including the unmeasured returned qubit."""
import numpy as np
from math import sqrt,acos,cos,sin,atan2
p=(5-sqrt(5))/10
q=1-p
cut=(1-sqrt(3/5))/2
energy=np.array([0.,1.,sqrt(5),1+sqrt(5)])
A,B=np.sqrt([[p,0,q,0],[0,q,0,p]])
msgs=[(A+B)/sqrt(2),(A-B)/sqrt(2)]
plus=np.ones(2)/sqrt(2)
X=np.array([[0.,1.],[1.,0.]])
def optimal(e):
    h=min(e,cut)
    u=h*(1-h)
    return .5+sqrt(u*(1-5*u))
def device(e):
    h=min(e,cut)
    s=acos(max(0,1-2*h*(1-h)/(p*q)))
    U=np.eye(16)
    for i,P,Q in [(0,p,q),(2,q,p)]:
        alpha=atan2(Q*sin(s),P+Q*cos(s))
        beta=s-alpha
        a=4*i+2
        b=4*(i+1)
        for left,right,t in [(a,b+1,alpha),(b,a+1,beta)]:
            U[np.ix_([left,right],[left,right])]=[[cos(t),-sin(t)],[sin(t),cos(t)]]
    return U
def observe(U):
    H=np.array([e+j for e in energy for j in range(2) for _ in range(2)])
    assert np.max(abs((H[:,None]-H[None,:])*U))<1e-12
    assert np.max(abs(U.T@U-np.eye(16)))<1e-12
    states=[]; probs=[]; condition=[]
    for x in msgs:
        o=(U@np.kron(np.kron(x,plus),[1.,0.])).reshape(4,2,2)
        M=o.transpose(1,0,2).reshape(2,8)
        states.append(M@M.T)
        yes=o@plus
        prob=np.sum(yes**2)
        probs.append(prob)
        condition.append(yes.T@yes/prob)
    assert np.max(abs(states[0]-states[1]))<2e-13
    dist=lambda m:np.sum(abs(np.linalg.eigvalsh(m-np.outer(plus,plus))))/2
    assert abs(dist(states[0])-dist(states[1]))<1e-13
    return (1+probs[0]-probs[1])/2,dist(states[0]),dist(condition[1])
if __name__=='__main__':
    grid=np.unique(np.r_[0,np.geomspace(1e-11,.1,513),np.linspace(.0001,1,1001),cut])
    for e in grid:
        score,d,_=observe(device(e))
        assert abs(d-min(e,cut))<2e-14 and abs(score-optimal(e))<2e-10
    print(len(grid),"budgets. Unitarity, conservation, scores and both per-label marginal distances checked.")
    print("   allowed    returned      accuracy   distance given plus answer on minus input")
    for e in [0,1e-6,1e-4,.001,.01,.1,cut,.5,1.]:
        score,d,c=observe(device(e))
        print("%11.8f %11.8f %13.9f %11.8f"%(e,d,score,c))
    assert observe(device(.01))[2]>.01
