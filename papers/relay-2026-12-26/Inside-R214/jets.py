"""Forward Cauchy recursion and inverse problems on a visible four-jet.
All 4x4 matrices use actual symmetric entries. No hidden data to the decoder.
"""
import numpy as np
from itertools import combinations_with_replacement as combos, product
from functools import lru_cache
from random import Random
D=range(4)
pairs=list(combos(D,2))
slots=list(combos(range(10),2))
I,J=np.array(pairs).T
L,R=np.array(slots).T
mult=np.where(I==J,1,2)
A=np.array([[1,1,0,0],[1,-2,0,0],[0,0,-2,0],[0,0,0,-1]])
B=np.array([[1,0,0,-1],[0,-2,1,0],[0,1,-2,0],[-1,0,0,-2]])

def sym(z):
    out=np.zeros((4,4),dtype=np.asarray(z).dtype)
    out[I,J]=z
    out[J,I]=z
    return out

@lru_cache(None)
def get_index(n):
    # Read the symmetric tensor from its independent entries.
    ids={p:j for j,p in enumerate(combos(D,n))}
    return np.array([ids[tuple(sorted(p))] for p in product(D,repeat=n)]).reshape((4,)*n)

def traces(n,rng,positive=False):
    vals=[]
    for order in range(5):
        size=len(list(combos(D,order)))
        if order:
            data=np.array([[rng.randint(-1,1) for i in range(size)] for k in range(n)])
        else:
            data=np.ones((n,1),dtype=np.int64)
        if positive and order:
            data=data.astype(float)/3
        vals.append(data[:,get_index(order)])
    return vals

def forward(a,b,c,u,v):
    # Only traces with zero or one time label are read from inputs.
    # All higher time derivatives are computed from the two field equations.
    def solve(z,op,p,source):
        total=-source
        for i,j in pairs[1:]:
            if op[i,j]:
                total=total-op[i,j]*(2 if i!=j else 1)*z[(slice(None),i,j)+p]
        from itertools import permutations
        for perm in set(permutations((0,0)+p)):
            z[(slice(None),)+perm]=total
    f,df=u[:2]
    g,dg=v[:2]
    solve(u[2],a,(),c*f*g*g)
    solve(v[2],b,(),c*g*f*f)
    for i in (1,2,3,0):
        solve(u[3],a,(i,),c*(df[:,i]*g*g+2*f*g*dg[:,i]))
    for i,j in sorted(pairs,key=lambda p:p.count(0)):
        ddf=u[2][:,i,j]
        ddg=v[2][:,i,j]
        source=ddf*g*g+2*g*(df[:,i]*dg[:,j]+df[:,j]*dg[:,i])+2*f*(dg[:,i]*dg[:,j]+g*ddg)
        solve(u[4],a,(i,j),c*source)
    return u

def subset(u,k):
    return [t[k] for t in u]

def embed(a,b,c):
    av,bv=a[I,J],b[I,J]
    return ((av[L]*av[R])[:,None]*np.r_[bv,c][None,:]).ravel()

def rows(u):
    # u=1, as in the lifted examples here. See Kernel.md, eq. (2).
    f,p,h,t,w=u
    assert np.all(f==1)
    m=-h[:,I,J]*mult
    ta=-t[:,I,J,:]*mult[None,:,None]
    last=-w[:,I[:,None],J[:,None],I[None,:],J[None,:]]*mult[None,:,None]*mult
    def block(i,j):
        x,y=m[:,i,None],m[:,j,None]
        ti,tj=ta[:,i],ta[:,j]
        val=2*x*last[:,j]
        val+=(x*y)*(-2*h[:,None,I,J]+3*p[:,None,I]*p[:,None,J])*mult
        val-=(ti[:,:,I]*tj[:,:,J]+ti[:,:,J]*tj[:,:,I])*mult//2
        val-=x*(tj[:,:,I]*p[:,None,J]+tj[:,:,J]*p[:,None,I])*mult
        return np.concatenate([val,4*x*y],axis=2)
    full=block(L,R)+block(R,L)*(L!=R)[None,:,None]
    return full.reshape(len(f),605)

def modsolve(rows,p=1009):
    # Nonzero determinant here proves full rank over the rationals.
    a=np.c_[rows[:,1:],-rows[:,0]]%p
    n=len(rows)
    det=1
    for j in range(n):
        opts=np.flatnonzero(a[j:,j])
        assert len(opts),j
        pivot=j+opts[0]
        if pivot!=j:
            det=-det
            a[[j,pivot]]=a[[pivot,j]]
        c=int(a[j,j])
        det=det*c%p
        a[j,j:]=a[j,j:]*pow(c,-1,p)%p
        a[j+1:,j:]=(a[j+1:,j:]-a[j+1:,j,None]*a[j,j:])%p
    x=np.zeros(n,dtype=np.int64)
    for j in range(n-1,-1,-1):
        x[j]=(a[j,n]-a[j,:n]@x)%p
    assert np.all((rows@np.r_[1,x])%p==0)
    return det,np.r_[1,x]

def read_lift(x):
    c=x.reshape(55,11)
    return sym(c[:10,0]),sym(c[0,:10]),c[0,10]

def decode(u):
    # Exactly nine visible nodes followed by ten regular sites.
    f,d,h,t,w=u
    assert np.all(f[:9]==0) and np.all(f[9:]!=0)
    P=h[:9,I[1:],J[1:]]*mult[1:]
    a=sym(np.r_[1,np.linalg.solve(P,-h[:9,0,0])])
    f,d,h,t,w=subset(u,slice(9,None))
    g=-np.einsum('nab,ab->n',h,a)
    dg=-np.einsum('nabi,ab->ni',t,a)
    hg=-np.einsum('nabij,ab->nij',w,a)
    H=g/f
    assert np.all(H>0)
    dH=(dg-d*H[:,None])/f[:,None]
    hH=(hg-h*H[:,None,None]-d[:,:,None]*dH[:,None,:]-dH[:,:,None]*d[:,None,:])/f[:,None,None]
    M=(2*H[:,None,None]*hH-dH[:,:,None]*dH[:,None,:])/(4*H[:,None,None]**2)
    Q=np.c_[M[:,I[1:],J[1:]]*mult[1:],f*f]
    z=np.linalg.solve(Q,-M[:,0,0])
    return a,sym(np.r_[1,z[:9]]),z[-1],np.linalg.cond(P),np.linalg.cond(Q)

def node_case(seed=29):
    rng=Random(seed)
    u,v=traces(19,rng,True),traces(19,rng,True)
    u[0][:9]=0
    for j in range(9):
        basis=np.zeros(10)
        basis[j+1]=1/mult[j+1]
        u[2][j]=sym(basis)
    for j in range(10):
        basis=np.zeros(10)
        if j:
            basis[j]=1/mult[j]
        v[2][9+j]=sym(basis)
    return u,v

if __name__=='__main__':
    assert all(1009%i for i in range(2,32))
    for a,b,c in [(A,B,2),(B,B,1)]:
        rng=Random(218)
        u,v=traces(630,rng),traces(630,rng)
        M=rows(forward(a,b,c,u,v))
        true=embed(a,b,c)
        assert np.max(abs(M))<10**7 and np.max(abs(true))<100 and np.all(M@true==0)
        det,x=modsolve(M[:604])
        assert det and np.array_equal(x,true%1009)
        w=np.linalg.solve(M[:604,1:].astype(float),-M[:604,0])
        fit=np.r_[1.,w]
        aa,bb,cc=read_lift(fit)
        assert np.max(abs(fit-true))<1e-7 and np.max(abs(M[604:]@fit))<1e-6
        print('Shared cone',np.array_equal(a,b),'rank 604. Minor mod 1009',det)
        print('Floating lift error below 1e-7. 26 further residuals below 1e-6.')
        print('Lifted first rows',np.rint(aa[0]).astype(int),np.rint(bb[0]).astype(int),'coupling',round(cc))
        assert np.allclose(aa,a) and np.allclose(bb,b) and abs(cc-c)<1e-7
        u=forward(a,b,c,*node_case())
        aa,bb,cc,k1,k2=decode(u)
        error=max(np.max(abs(aa-a)),np.max(abs(bb-b)),abs(cc-c))
        assert error<1e-12
        print('Nodal design: 19 sites, errors < 1e-12, condition numbers %.4f %.4f'%(k1,k2))
