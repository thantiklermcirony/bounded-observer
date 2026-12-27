"""R282. Absolute overlaps, a sparse Gram decomposition, a physical exclusion
measurement on the record space and tomography on one coherent input.
Orientation G_ij=<m_j|m_i>, so for marker columns M, G=M.T @ M.conj().
"""
import numpy as np
from math import sqrt,pi,acos
from itertools import product
from rates import check,adj,T

def overlaps(G):
    return abs(G[0,1]),abs(G[0,2]),abs(G[1,2])
def gap(r,s,t):
    return 1-r*r-s*s-t*t-2*r*s*t
def edge(G,i,j,a,b):
    # Emit one common row and at most one residual singleton.
    assert min(a,b)>=-2.e-10 and a*b>=abs(G[i,j])**2-2.e-10
    x=np.zeros(3,complex)
    if a<=0:
        assert abs(G[i,j])<1.e-9
        x[j]=sqrt(max(0,b))
        return [x] if b>1.e-15 else []
    x[i]=sqrt(a)
    x[j]=G[j,i]/x[i]
    out=[x]
    if b-abs(x[j])**2>1.e-13:
        y=np.zeros_like(x);y[j]=sqrt(b-abs(x[j])**2);out.append(y)
    return out
def factor(G):
    check(G,adj(G));check(np.diag(G),1.)
    assert np.linalg.eigvalsh(G)[0]>=-2.e-10
    r,s,t=overlaps(G)
    if gap(r,s,t)<-2e-11: return None
    if r==0:
        a=b=0.;d=s*s
    elif s==0 and t==0:
        a=b=1.;d=0.
    else:
        a=r*(t+r*s)/(s+r*t)
        b=r*(s+r*t)/(t+r*s)
        d=s*(s+r*t)/(1-r*r)
    # Roundoff at zero row budgets. Choose the edge ordering in the proof.
    rows=edge(G,0,1,a,b)+edge(G,0,2,1-a,d)+edge(G,1,2,1-b,1-d)
    rows=np.array([x for x in rows if np.linalg.norm(x)>1.e-12])
    check(rows.T@rows.conj(),G)
    assert np.all(np.prod(rows,axis=1)==0)
    return rows
def exclusion(M,rows):
    # Partial isometry on the span of marker columns, including rank loss.
    V=rows@np.linalg.pinv(M,rcond=1.e-9)
    check(V@M,rows)
    P=adj(V)@V
    check(P@P,P)
    effects=np.zeros((3,M.shape[0],M.shape[0]),complex)
    for row,v in zip(rows,V):
        i=np.flatnonzero(row==0)[0]
        effects[i]+=np.outer(v.conj(),v)
    effects[0]+=np.eye(M.shape[0])-P
    check(effects.sum(axis=0),np.eye(M.shape[0]))
    for i,A in enumerate(effects):
        assert np.linalg.eigvalsh(A)[0]>-1.e-7
        check(A@M[:,i],0.,2.e-7)
    return effects
def local(M):
    # Trace out the record on the equal sum. Recover phase-sensitive G
    # with Pauli product measurements on the unnormalized two-qubit block.
    joint=T@M.T/sqrt(3)
    R=joint@adj(joint)
    check(np.trace(R),1/3)
    ops=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
    K=np.zeros_like(R,dtype=complex)
    for a,b in product(ops,repeat=2):
        O=np.kron(a,b);K+=O*np.trace(O@R).real/4
    L=np.linalg.pinv(T)
    G=3*L@K@adj(L)
    check(G,M.T@M.conj())
    P=0
    for sign in [1,-1]:
        u=np.exp(1j*sign*pi/3)
        q=np.kron([1,u.conjugate()],[1,u])/2
        P+=np.vdot(q,R@q).real/2
    check(48*P,G.sum().real)
    return G
def root(G):
    d,V=np.linalg.eigh(G)
    assert min(d)>-1e-9
    d[d<1e-13]=0
    return (V*np.sqrt(d)).T
def uniform(v):
    return np.eye(3)*(1-v)+np.ones((3,3))*v
def main():
    rng=np.random.default_rng(28201)
    special=[uniform(v) for v in [-.5,-.25,0,.5,.5001,1]]
    # An exact asymmetric PSD example where the sum witness fails.
    special.extend([np.array([[1.,.8,.5],[.8,1.,.2],[.5,.2,1.]]),
                    np.array([[1.,.6,.8],[.6,1.,0.],[.8,0.,1.]]),
                    np.array([[1.,1.,0.],[1.,1.,0.],[0.,0.,1.]])])
    assert gap(.8,.5,.2)<0 and factor(special[6]) is None
    ok=fail=0
    for j in range(1600+len(special)):
        if j<len(special):M=root(special[j]);G=special[j];check(local(M),G)
        else:
            dim=1+(j%6)
            M=rng.normal(size=(dim,3))+1j*rng.normal(size=(dim,3))
            M/=np.linalg.norm(M,axis=0)
            G=local(M)
        r,s,t=overlaps(G)
        check(np.linalg.det(2*np.eye(3)-abs(G)).real,gap(r,s,t))
        good=gap(r,s,t)>=-2e-11
        perimeter=sum(acos(min(x,1)) for x in (r,s,t))
        assert good==(perimeter>=pi-2e-7)
        W=factor(G)
        assert good==(W is not None)
        if good:
            assert r+s+t<=1.5+1.e-9
            exclusion(M,W);ok+=1
        else:fail+=1
    print('Marker triples, sparse completion and perfect exclusion',ok,'obstructed',fail)
    print('All fourth-input tomography, product settings and angle checks passed.')
    print('Asymmetric (.8,.5,.2): sum 1.50, gap %.3f. The sum misses an obstruction.'%gap(.8,.5,.2))
    print('v        gap      product yes per start    Gaussian match')
    for v in [0.,.25,.50,.51,.75,1.]:
        print('%4.2f  %9.6f   %10.7f      %s'%(v,gap(v,v,v),(1+2*v)/16,factor(uniform(v)) is not None))
if __name__=='__main__':main()
