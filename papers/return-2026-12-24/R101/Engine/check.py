"""A finite observer inside one reduced constraint. No hardware results."""
import numpy as np
from fractions import Fraction as F
from math import prod,sqrt,pi,cosh
from scipy.linalg import eigh
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Port'))
from check import x_at
N=7
def jacobi(values):
    values=list(map(F,values))
    w=[1/abs(prod(u-v for v in values if u!=v)) for u in values]
    w=[v/sum(w) for v in w]
    prev=[F(0)]*len(w)
    cur=[F(1)]*len(w)
    d=[];b=[];norm=F(1)
    for _ in values:
        z=sum(wi*v*v for wi,v in zip(w,cur))
        m=sum(wi*v*v*u for wi,v,u in zip(w,cur,values))/z
        d.append(m)
        b.append(z/norm)
        norm=z
        prev,cur=cur,[(u-m)*v-b[-1]*old for u,v,old in zip(values,cur,prev)]
    assert not any(cur) and d==d[::-1] and b[1:]==b[:0:-1]
    v=np.diag(np.sqrt(list(map(float,b[1:]))),1)
    return np.diag(list(map(float,d)))+v+v.T,w,d,b[1:]
def near(a,b,t=2e-11):assert np.max(np.abs(np.asarray(a)-b))<t
def run():
    J,w,d,b=jacobi([(j+2)**2 for j in range(N+1)])
    print('Clock diagonal',' '.join(map(str,d)))
    print('Squared hoppings',' '.join(map(str,b)))
    print('Endpoint weights',' '.join(map(str,w)))
    lam,U=eigh(J);K=U@np.diag(np.sqrt(lam))@U.T
    near(lam,np.arange(2,10)**2)
    near(U[0]**2,list(map(float,w)))
    near(K@K,J)
    print('Conserved mean D/gamma',d[0],'second moment',d[0]**2+b[0])
    # Data basis: branch r, charged states (A,R,F=3-A-R), B, O, C, W.
    # Charge is exactly three, B,O,C,W and the branch are neutral.
    shape=(2,6,2,2,2,2)
    dims=prod(shape)
    zero=np.zeros(dims);zero[0]=1
    eye=np.eye(dims)
    labels=np.indices(shape).reshape(6,-1).T
    def gate(j,controls,make):
        G=np.zeros_like(eye)
        for h,v in enumerate(labels):
            T=make(*(v[c] for c in controls))
            for a in range(shape[j]):
                dest=v.copy();dest[j]=a
                G[np.ravel_multi_index(dest,shape),h]=T[a,v[j]]
        near(G.T@G,eye)
        return G
    swap=np.array([[0,1],[1,0]])
    def spin(r):return np.array([[2-r,-1-r],[1+r,2-r]])/sqrt(5)
    def prep(r):
        u=np.repeat(spin(r)[:,0],3)/sqrt(3)
        v=np.eye(6)[0]-u
        return np.eye(6)-2*np.outer(v,v)/(v@v)
    def choose(s):
        M=np.eye(6)
        for j in (1,2):
            ids=[j,j+2]
            a=(-1)**s
            M[np.ix_(ids,ids)]=np.array([[3,a],[-a,3]])/sqrt(10)
        return M
    gates=[gate(0,[],lambda:np.array([[1,1],[1,-1]])/sqrt(2)),
           gate(1,[0],prep),gate(2,[0],spin),gate(1,[2],choose),
           gate(3,[1],lambda k:swap if k>=3 else np.eye(2)),
           gate(4,[0],spin),gate(5,[3,4],lambda o,c:swap if o==c else np.eye(2))]
    # Check that tracing out F really gives an input-independent twirl of A and reference.
    sectors=np.array([i//3+i%3 for i in range(6)])
    for r in (0,1):
        joint=np.zeros((6,4))
        joint[np.arange(6),3-sectors]=prep(r)[:,0]
        rho=np.kron(np.outer(spin(r)[:,0],spin(r)[:,0]),np.ones((3,3))/3)
        near(joint@joint.T,rho*(sectors[:,None]==sectors))
    rotations=[eye]
    for T in gates:rotations.append(T@rotations[-1])
    ready=rotations[-1]@zero
    win=(labels[:,-1]==1)
    near(ready[win]@ready[win],.7136)
    # Matrix-free full constraint on the 1536-state matter part.
    history=np.array([G@zero for G in rotations])
    def matrix(M,state):
        local=np.array([G.T@v for G,v in zip(rotations,state)])
        return np.array([G@v for G,v in zip(rotations,M@local)])
    rng=np.random.default_rng(7101)
    random=rng.normal(size=history.shape)
    near(matrix(K,matrix(K,random)),matrix(J,random))
    print('Matter dimension',history.size,'charged sector and seven gates passed. Win given ready 0.713600.')
    for q in (0,1/3,-1/3):
        beta=4*q/(1+q)**2
        x=x_at(pi,beta)
        p=U@(np.exp(-1j*x*np.sqrt(lam))*U[0])
        psi=p[:,None]*history
        # Direct action of the actual block tridiagonal matter operator.
        direct=np.diag(J)[:,None]*psi
        for i,G in enumerate(gates):
            direct[i+1]+=J[i,i+1]*G@psi[i]
            direct[i]+=J[i,i+1]*G.T@psi[i+1]
        near(direct,matrix(K,matrix(K,psi)))
        near(np.vdot(psi,direct),float(d[0]))
        near(np.vdot(direct,direct),float(d[0]**2+b[0]))
        near(np.vdot(psi,psi),1.)
        completion=abs(p[-1])**2
        success=np.linalg.norm(psi[-1,win])**2
        near(success,.7136*completion)
        print('q %+.6f  density %.10f  geometric clock %.9f  ready %.10f  success %.10f'%(
          q,1/cosh(pi)**2,x,completion,success))
        if q==0:near(completion,1.)
    err=F(7,200)**2
    worst=(1-err)*F(446,625)
    assert worst>F(89,125)
    print('Conservative unconditional win at |clock error| <= 0.01:',worst,float(worst))
    # Linear tangent to square root at mean energy and clock designed for linear transfer.
    plain=np.arange(2,10)
    def amp(weights,omega,t):return abs(np.dot(np.array(weights,float)*(-1.)**plain,np.exp(-1j*t*omega)))**2
    print('Tangent approximation at mean energy, ready %.9f'%amp(w,lam/(2*sqrt(float(d[0]))),pi))
    u,bw,_,_=jacobi([4+11*j for j in range(8)])
    near(amp(bw,plain,pi),1.)
    print('Equal D spacings instead of equal square-root spacings, ready %.9f'%amp(bw,np.sqrt(np.linalg.eigvalsh(u)),pi))
    print('Corner element of sqrt(J) %.12f. The relational generator is not nearest-neighbour.'%K[-1,0])
if __name__=='__main__':run()
