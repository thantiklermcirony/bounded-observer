"""Check the finite-window estimate and compare entire histories."""
from math import pi,sqrt
from itertools import product
import numpy as np
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
I=np.eye(2)
A=np.kron(I,Z); B=np.kron(Z,I)
def norm(a):return np.linalg.norm(a)/2
def D(a,b):return (a-b@a@b)/2
def move(H):
    w,V=np.linalg.eigh(H)
    def F(a,t):
        U=(V*np.exp(-1j*w*t))@V.conj().T
        return U@a@U.conj().T
    return w,V,F
def words(seq,F):
    p={():np.eye(4)}
    for label,a,t in seq:
        projections=[(np.eye(4)+j*F(a,-t))/2 for j in [-1,1]]
        p={tuple(sorted(k+((label,b),))):P@state for k,state in p.items() for b,P in enumerate(projections)}
    return p
def marginal(seq,F):
    q={}
    for hist,state in words(seq,F).items():
        key=tuple(x for x in hist if x[0]>0)
        q[key]=q.get(key,0)+norm(state)**2
    assert abs(sum(q.values())-1)<1.e-10
    return q
def test(H,W=1):
    w,V,F=move(H)
    h=W/8
    p=(1-np.sum(abs(V.conj().T@A@V)**2*np.sinc((w[:,None]-w[None,:])*h/pi))/4)/2
    delta=norm(A-F(A,W))
    vals=[]
    for t in np.linspace(0,W,5):
        a=D(F(A,t),B);b=D(F(A,t-W),B)
        x=norm(a);e=np.vdot(a,b).real/4
        assert abs(x*x-e)<=delta*x+1.e-11
        vals.append((delta+sqrt(delta**2+4*abs(e)))/2)
    cover=min(1,max(vals)+sqrt(12*max(0,p)))
    true=max(norm(D(F(A,t),B)) for t in np.linspace(0,W,401))
    assert true<=cover+1.e-10

    seq=[(1,B,.01),(-1,A,.2),(2,B,.31),(-2,A,.47),(3,B,.65)]
    m=marginal(seq,F);n=marginal([s for s in seq if s[0]>0],F)
    tv=sum(abs(v-n[k]) for k,v in m.items())/2
    costs=[]
    for i,j in [(1,2),(3,4),(2,3)]:
        old=words(seq,F)
        _,a,t=seq[i];_,b,s=seq[j]
        x=norm(D(F(a,s-t),b))
        seq[i],seq[j]=seq[j],seq[i]
        new=words(seq,F)
        assert abs(sum(norm(v-new[k])**2 for k,v in old.items())-x*x)<1.e-10
        costs.append(x)
    assert tv<=sum(costs)+1.e-10 and sum(costs)<=3*cover+1.e-10
    return true,cover,tv,sum(costs)
def main():
    for strength in [0,.001,.01,8*pi]:
        print('strength %.7f | sampled maximum %.7f | certified %.7f | history TV %.7f | sum %.7f'%(
            (strength,)+test(strength*np.kron(X,X))))
    rng=np.random.default_rng(587)
    for _ in range(60):
        u=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        test((u+u.conj().T)*rng.uniform(.01,3))
    print('64 generators, 192 exact-form swap checks in floating arithmetic')
    q=1-(.01/7)**(1/100000)
    limit=(1+sqrt(3)+sqrt(12))*sqrt(q)
    print('hypothetical 7 settings, 0/100000 each | q %.9f | one %.7f | three %.7f'%(q,limit,3*limit))
if __name__=='__main__':main()
