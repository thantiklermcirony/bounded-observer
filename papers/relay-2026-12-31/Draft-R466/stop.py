"""R466. Synthetic six-ray adaptive stopping with actual binomial sampling."""
import numpy as np
from wave import tensor,prob,V,A

I=np.eye(2)
D=np.eye(3)
rays=np.array([D[i]+s*D[j] for i,j in [(0,1),(0,2),(1,2)] for s in [1,-1]])
u=np.array([[1,0],[0,1],[2**-.5,2**-.5]])
# The coefficient on each ray w is p^T H(w) p.
H=np.array([(np.outer(w,w)-np.diag(1-w**2))/4 for w in rays])
rng=np.random.default_rng(4662)
eps=.25
beta=.05
d=2
r=eps/(12*d)
a=r/(2*d)
rep=96

def run(m):
    v=V.copy()
    F=A.copy()
    v[3]*=m
    F[3]/=m**2
    T=tensor(v,F)
    B=np.trace(T)
    assert np.linalg.norm(T-tensor())<1.e-12
    trials=0
    todo=np.ones(rep,dtype=bool)
    err=[]
    stops=[]
    for n in range(1,25):
        h=2*np.pi/2**n
        alpha=beta*15*16.**(-n)
        count=int(np.ceil(2*(2*B+a/3)*np.log(36/alpha)/(h*h*a*a)))
        P=prob(h*rays,v,F)
        mu=np.einsum("ia,wab,ib->wi",u,P,u)
        x=rng.binomial(count,mu,size=(todo.sum(),6,3))/(count*h*h)
        low=np.zeros((todo.sum(),6,2,2))
        low[:,:,0,0]=x[:,:,0]-r
        low[:,:,1,1]=x[:,:,1]-r
        low[:,:,0,1]=low[:,:,1,0]=x[:,:,2]-(x[:,:,0]+x[:,:,1])/2
        delta=B-np.trace(low,axis1=2,axis2=3).sum(1)/4
        finish=(delta>=0)&(delta<=2*eps/3)
        trials+=18*count
        for i in np.flatnonzero(finish):
            est=sum(np.kron(w,z) for w,z in zip(H,low[i]))+np.eye(6)*delta[i]/2
            e=np.linalg.norm(est-T,2)
            # Full matrix norm dominates the required product-vector error.
            assert e<=eps
            err.append(e)
            stops.append(n)
        todo[np.flatnonzero(todo)[finish]]=False
        if not todo.any(): break
    assert len(err)==rep
    print("path multiplier",m,"stage range",min(stops),max(stops),
          "max tensor error %.6f"%max(err),"largest tick count %d"%trials)

print("Synthetic binomial batches. L=%.4f, error %.2f, confidence %.2f"%(np.trace(tensor()),eps,1-beta))
for m in [1,2,8,32]: run(m)
print(4*rep,"adaptive trials passed. Counts are simulated, not hardware uses.")
