"""R482. Independent finite checks on the moving reader's trial lower bounds."""
from fractions import Fraction as F
from functools import reduce
from itertools import permutations, combinations, product
import numpy as np

def adj(a):return a.conj().T
def close(a,b):
    assert np.max(np.abs(a-b))<1e-8
def swap(d,n,i,j):
    p=list(range(n))
    p[i],p[j]=p[j],p[i]
    return np.arange(d**n).reshape((d,)*n).transpose(p).ravel()

def examples(d):
    eye=np.eye(d,dtype=complex)
    r=d//2
    b=(np.eye(2)+1j*np.sqrt(3)*np.diag([1,-1]))/2
    c=(np.eye(2)+1j/np.sqrt(3)*np.array([[1,np.sqrt(8)],[np.sqrt(8),-1]]))/2
    if r==1:w=[1]
    elif r==2:w=np.exp(1j*np.pi*np.array([1,-1])/3)
    else:w=np.r_[1,np.exp(2j*np.pi*np.arange(r-1)/(r-1))]
    close(sum(w),1)
    def block(m,k):
        t=eye*np.exp(1j*k*np.pi/4)
        t[:2*r,:2*r]=np.kron(np.diag(w),m)
        return t
    hard=[(eye,block(b,1),block(v,3)) for v in (c,adj(b))]
    z=np.diag(np.exp(2j*np.pi*np.arange(d)/d))
    ortho=eye,z,np.roll(eye,1,axis=0)
    same=eye,eye,eye
    a=np.exp(1j*np.pi/3*np.array([1,-1]*r+[1]*(d%2)))
    minus=eye,np.diag(a),np.diag(a.conj())
    return *hard,same,ortho,minus

def features(m):
    a,b,c=m
    d=len(a)
    x,y,z=adj(a)@b,adj(b)@c,adj(c)@a
    k=np.trace(x@z@y).real
    t=(np.trace(x)*np.trace(y)*np.trace(z)).real
    s=np.array([abs(np.trace(g))**2 for g in (x,z,y)])
    f=(d**3-5*d+d*sum(s)+2*t-k)/(6*(d**3-d))
    return k,t,f,s

def check(d):
    q=d**3
    ell=q-d
    r=d//2
    L2=ell/2
    H2=(d*d-1)*(d*d-4)/(2*d)
    eye=np.eye(q)
    perms=[eye.reshape((d,d,d,q)).transpose(*p,3).reshape((q,q))
           for p in permutations(range(3))]
    pairs=list(combinations(range(3),2))
    t=[eye[swap(d,3,i,j)] for i,j in pairs]
    R=perms[3]
    L=(R-R.T)/(2j)
    H=(R+R.T)/2-sum(t)/d+2*eye/(d*d)
    Z=[u-eye/d for u in t]
    active=[*Z,L,H]
    norm=np.array([ell]*3+[L2,H2])
    M=np.array([m.ravel() for m in active])
    close(M.conj()@M.T,np.diag(norm))
    for Y in (L,H):
        for slot in range(3):
            close(np.trace(Y.reshape((d,)*6),axis1=slot,axis2=slot+3),0)
    raw=np.array([m.ravel() for m in perms])
    gram=raw@raw.T
    inv=np.linalg.pinv(gram,hermitian=True)
    overlap=raw@M.T
    def channel(m):
        k,t,f,s=features(m)
        V=reduce(np.kron,m)
        first=np.array([(V@u).ravel() for u in perms])
        last=np.array([(u@V).ravel() for u in perms])
        # Real part gives the equal entrywise conjugate mixture.
        table=(last.conj()@first.T).real
        g=np.r_[(d*s-d)/ell,(t-k)/ell,0 if d==2 else ((t+k)/2-sum(s)/d+2/d)/H2]
        close(table,np.outer(raw@eye.ravel(),raw@eye.ravel())/q+
              (overlap*(g/np.where(norm>0,norm,1)))@overlap.conj().T)
        assert max(abs(g))<=1+1e-10
        return g,table
    alt1,alt2,ident,ortho,minus=examples(d)
    g=[channel(m) for m in [alt1,alt2,ident,ortho,minus]]
    e=d%2
    mix=(d*d+3*e)/(4*d*d)
    delta=g[0][0]-g[1][0]
    close(delta,np.array([0,0,0,4*r/ell,0]))
    a,b,c,u,m=map(features,[alt1,alt2,ident,ortho,minus])
    close(np.array(a[:2])-b[:2],np.array([-2*r,2*r]))
    close(c[3]*mix+u[3]*(1-mix),m[3])
    close(m[1],(-d**3+9*e*d)/8)
    gap=c[2]*mix+u[2]*(1-mix)-m[2]
    exact=(d*d-e)/(8*(d*d-1))+(1-mix)*d*(1-np.cos(2*np.pi/d))/(6*ell)
    close(gap,exact)
    assert gap>1/8 and c[2]-u[2]>=5/6-1e-10
    pairgap=g[2][0]*mix+g[3][0]*(1-mix)-g[4][0]
    close(pairgap[:3],0)
    assert gap/2<=1/16+11/(48*(d*d-1))
    for k,t,f,s in (a,b,c,u,m):
        v=sum(s)/d**2
        approx=(q-5*d+v*q+2*q*(v/3-3/16))/(6*ell)
        assert abs(approx-f)<=1/16+11/(48*(d*d-1))+1e-12
    # Additional six-carrier test on every term of the input pair projection.
    # The channel is fixed by these eight images.
    if d<=3:
        mat=np.eye(q*q)
        for bits in product(range(2),repeat=3):
            src=mat.copy()
            for i,w in enumerate(bits):
                if w:src=src[swap(d,6,i,i+3)]-src/d
            src=src.reshape(q,q,q,q).transpose(0,2,1,3).reshape(q*q,q*q)
            reduced=inv@(raw@src)
            for v,table in g:
                direct=raw.T@(inv@(table@reduced))
                k=sum(bits)
                if k==0:pred=src
                elif k==1:pred=0
                elif k==2:
                    i=pairs.index(tuple(j for j,w in enumerate(bits) if w))
                    pred=(v[i]*d/ell)*np.outer(M[i],M[i])
                else:
                    pred=sum((v[j]/norm[j])*np.outer(M[j],M[j]) for j in (3,4) if norm[j])
                close(direct,pred)
        print('D',d,'six-carrier inputs verified',8*len(g))
    print('D',d,'coarse boundary witness gap',format(gap,'.8f'))

def bounds(d):
    z=F(d,d-1)**3
    bp=F(d+1,(d-1)**3)
    bl=z*F(3,2*(d**3-d))
    bh=z*F((d+1)*(d+2),d*d)**2/F((d*d-1)*(d*d-4),2*d)
    assert bp*d*d<=3 and bl*d**3<=3 and bh*d**3<=12
    assert 3*bp+bl+bh<=F(1,4)
if __name__=='__main__':
    for D in range(2,8):check(D)
    print('Partial-trace cancellations and midpoint bounds verified D=2..7')
    for D in range(6,501):bounds(D)
    print('Rational domination bounds verified D=6..500')
