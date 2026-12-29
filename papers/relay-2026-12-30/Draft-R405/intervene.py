"""Control.md. Observable distances under finite control sequences."""
from math import sqrt
import numpy as np
from root import frame, herm, star, assemble, flow, close, eye, squares, kron, n2, adj

rng = np.random.default_rng(40514)


def records(H,d,hidden,psi,steps):
    # Accessible registers are the visible particle and four coherent memory
    # levels. A control may keep a record in these levels and act on it again.
    n = len(hidden)
    state = np.einsum("ij,k->ijk",psi,hidden)
    for t,ctrl in steps:
        state = (flow(H,t)@state.transpose(0,2,1).reshape(d*n,4))
        state = state.reshape(d,n,4).transpose(0,2,1).reshape(d*4,n)
        state = (ctrl@state).reshape(d,4,n)
    R = state.reshape(d*4,n)
    return R@adj(R)


def demo():
    count=0
    for d in (2,3):
        m=d*d-1
        F,T=frame(d)
        ideal=assemble(F,np.zeros((m+1,m+1)),star(m))
        for eta in (0.,.0002,.001):
            drift=kron(eye(m+1),np.diag([-.7,.3]))
            V=np.stack([kron(v,eye(2))+eta*herm(len(drift)) for v in star(m)])
            H=assemble(F,drift,V)
            X=np.zeros_like(drift)
            X[0,0],X[1,1]=sqrt(.3),sqrt(.7)
            mu,delta=squares(drift,V,T,X)
            scaled=sqrt(mu)*ideal
            r=mu/m
            distances=[]
            bounds=[]
            for trial in range(10):
                psi=rng.normal(size=(d,4))+1j*rng.normal(size=(d,4))
                psi/=sqrt(n2(psi))
                steps=[(rng.uniform(0,.5),flow(herm(4*d),1.5)) for _ in range(5)]
                actual=sum(p*records(H,d,eye(len(drift))[j],psi,steps)
                           for j,p in enumerate([.3,.7]))
                target=records(scaled,d,eye(m+1)[0],psi,steps)
                close(np.trace(target),1.)
                diff=abs(np.linalg.eigvalsh(actual-target)).sum()/2
                limit=sum(t for t,_ in steps)*sqrt(d*(m+2)*delta/r)+sqrt((1+4*m)*delta)/r
                assert diff<=limit+1e-10
                distances.append(diff)
                bounds.append(limit)
                count+=1
            print(f"d={d}, perturbation={eta:.4f}, max observed distance {max(distances):.7f}, largest bound {max(bounds):.7f}")
    print(count,"complete controlled comparisons passed. Synthetic mixed hidden launches.")


if __name__=="__main__":
    demo()
