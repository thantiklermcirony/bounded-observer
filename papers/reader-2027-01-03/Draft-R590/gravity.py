"""Geodesic echo routes and source-response rank. Python 3.11 and NumPy only.
Integer matrix rank lower bounds and numerical synthetic data are separate tests.
"""
from itertools import combinations, combinations_with_replacement, product
from math import sqrt, atan2, tan, atan, tanh, atanh, exp, acosh
import numpy as np

g = np.diag([1,-1,-1,-1])
edge = list(combinations(range(4),2))
pair = list(combinations(range(7),2))
entries = [x for x in combinations_with_replacement(range(6),2) if x!=(2,3)]
coords = list(combinations_with_replacement(range(4),2))[1:]
V = np.array([[6,0,0,0],[6,3,0,1],[6,3,1,-1],[6,0,-3,1],
              [6,-1,0,3],[6,-2,2,0],[6,0,-2,-2]],dtype=np.int64)
norm2 = np.diag(V@g@V.T)
assert min(norm2)>0
rays = V / np.sqrt(norm2[:,None])
constant = np.array([0 if i!=j else (-1 if i<3 else 1) for i,j in entries])
assert constant[-1]==1

def wedge(u,v):
    return np.array([u[i]*v[j]-u[j]*v[i] for i,j in edge])

def assemble(x):
    a=np.zeros((6,6),dtype=x.dtype)
    for t,(i,j) in zip(x,entries):
        a[i,j]=a[j,i]=t
    a[2,3]=a[3,2]=a[1,4]-a[0,5]  # cyclic identity
    return a

def ric(x):
    M=assemble(x)
    R=np.zeros((4,4,4,4),dtype=x.dtype)
    for i,(a,b) in enumerate(edge):
        for j,(c,d) in enumerate(edge):
            R[a,b,c,d]=R[b,a,d,c]=M[i,j]
            R[b,a,c,d]=R[a,b,d,c]=-M[i,j]
    return np.einsum('ac,abcd->bd',g,R)

def trace_free4(x):
    a=ric(x)
    return 4*a-g*np.trace(g@a)

def mod_rank(P):
    """All matrices have integer entries. Products during elimination are under 1009^2."""
    p=1009
    assert all(p%i for i in range(2,32))
    assert P.dtype.kind=='i'
    A=P.copy()%p
    rank=0
    for k in range(A.shape[1]):
        i=np.flatnonzero(A[rank:,k])
        if not len(i):continue
        j=rank+i[0]
        A[[rank,j]]=A[[j,rank]]
        block=A[rank:,k:]
        block[0]=(block[0]*pow(int(block[0,0]),-1,p))%p
        ix=np.flatnonzero(block[1:,0])+1
        block[ix]=(block[ix]-block[ix,:1]*block[0])%p
        rank+=1
    return rank

def positive(A):
    # Floating point suggests an integer change of basis only.
    # A strictly positive definite congruence proves A positive definite.
    W=np.rint(np.linalg.inv(np.linalg.cholesky(A))*10000).astype(np.int64)
    assert np.max(abs(A))<5000 and np.max(abs(W))<20000
    assert A.dtype.kind=='i' and np.array_equal(A,A.T)
    n=len(W)
    assert n*n*5000*20000**2<2**60
    B=W@A@W.T
    # Use Python integers when summing the off-diagonal absolute values.
    assert all(2*int(row[i])>sum(abs(int(x)) for x in row) for i,row in enumerate(B))

def square_rows():
    M=np.array([assemble(e) for e in np.eye(20,dtype=np.int64)])
    b=np.array([wedge(V[i],V[j]) for i,j in pair])
    return np.einsum('ai,rij,aj->ar',b,M,b)

def certificate():
    A=square_rows()
    assert mod_rank(A)==20
    assert np.all(A@constant<0)
    print('Seven timelike rays. Integral sectional matrix shape',A.shape,'rank 20 mod 1009')
    # Basis of trace-free symmetric covariant 2-tensors, spatial diagonal adds e00.
    Y=[]
    for i,j in coords:
        a=np.zeros((4,4),dtype=np.int64)
        a[j,i]=a[i,j]=1
        if i==j:a[0,0]=1
        Y.append(a)
    Y=np.array(Y)
    # Columns of four times trace-free Ricci on the quotient with last entry zero.
    M=np.array([[trace_free4(e)[i,j] for i,j in coords]
                for e in np.eye(20,dtype=np.int64)[:-1]]).T
    assert mod_rank(M)==9
    assert np.array_equal(ric(constant),3*g)
    assert not np.any(trace_free4(constant))
    rows=[]
    for d in product((-1,0,1),repeat=4):
        if next((x for x in d if x),0)!=1: continue
        d=np.array(d,dtype=np.int64)
        W=np.array([wedge(d,A@g@d) for A in Y]).T
        U=[wedge(d,e) for e in np.eye(4,dtype=np.int64)]
        for i,j in combinations_with_replacement(range(4),2):
            B=np.outer(U[i],U[j])+np.outer(U[j],U[i])
            assert B[0,5]-B[1,4]+B[2,3]==0
            x=np.array([B[a,b] for a,b in entries])
            x=x-x[-1]*constant
            # x carries 19 quotient coordinates, W has 6 rows and 9 columns.
            rows.append(np.kron(W,x[:-1]))
    P=np.vstack(rows)
    assert P.shape==(2400,171) and np.max(abs(P))<=64
    assert np.max(abs(M))<=32 and not np.any(P@M.ravel())
    assert mod_rank(P)==170
    print('Fourth-derivative tests. Integral constraint matrix',P.shape,'rank >=170 mod 1009')
    print('Nonzero exact rational kernel vector verified, rank 170 and nullity 1 over reals')
    v=M.ravel()
    positive(P.T@P+np.outer(v,v)-3*np.eye(len(v),dtype=np.int64))
    positive(M@M.T-4*np.eye(9,dtype=np.int64))
    print('Exact positive congruences for squared singular gaps >3 and >1/4')
    return A/(A@constant)[:,None]

def paths(K):
    # Sectional K = (R_i / det_i) in the plane, independent of ray normalization.
    odds={}
    for i,j in pair:
        odds[i,j]=odds[j,i]=exp(acosh(rays[i]@g@rays[j]))
    routes=[(0,j,0) if i==0 else (0,i,j,0)
            for i,j in pair]
    a=[];weights=[]
    for path in routes:
        h=1.
        w=np.zeros(len(pair))
        for b,e in zip(path,path[1:]):
            r=odds[b,e]
            w[pair.index(tuple(sorted((b,e))))]+=h*h*(r*r-1)
            h*=r
        weights.append(w/(h*h-1))
        a.append(h)
    W=np.array(weights)
    assert np.max(abs(W.sum(1)-1))<1e-13
    return routes,odds,np.array(a),W@K

# Cubic map represented by its three ordinary Taylor coefficients at zero.
def chain(f,j):
    a,b,c=f
    d,e,l=j
    return np.array((a*d,a*e+b*d*d,a*l+2*b*d*e+c*d**3))

def inv(f):
    a,b,c=f
    return np.array((1/a,-b/a**3,2*b*b/a**5-c/a**4))

def compose(*fs):
    q=np.array([1.,0.,0.])
    for f in fs[::-1]:q=chain(f,q)
    return q

def S(f):
    a,b,c=f
    return 6*(c/a-(b/a)**2)

def generate(path,odds,values,clock,delays,powers):
    q=inv(clock)
    for l,(i,j) in enumerate(zip(path,path[1:])):
        m=odds[i,j]
        k=values[pair.index(tuple(sorted((i,j))))]
        q=chain([m,0.,-k*m*(m*m-1)/12],q)
        if j:
            for _ in range(powers[l]):q=chain(delays[j],q)
    return chain(clock,q)

def remove_delay(F):
    a=F[0]
    if len(F)==2:return compose(a,inv(F[1]),a)
    return compose(a,inv(F[1]),a,inv(F[2]),a)

def normalized(f):
    return -2*S(f)/(f[0]**2-1)

def gram_from_routes(a):
    c=np.eye(7)
    m0j=np.r_[1.,np.sqrt(a[:6])]
    for u,(i,j) in zip(a,pair):
        m=u/(m0j[i]*m0j[j])
        c[i,j]=c[j,i]=(m+1/m)/2
    return c

def tests(K,routes,odds,a,M):
    rng=np.random.default_rng(590)
    recover=np.linalg.pinv(M)
    print('Route multipliers %.5f to %.5f, numerical design condition %.3f'%(
        min(a),max(a),np.linalg.cond(M)))
    print('Intrinsic readout infinity gain with directions fixed %.3f'%np.linalg.norm(recover,ord=np.inf))
    for _ in range(120):
        C=rng.normal(size=20)
        delay=rng.normal(size=(7,3))
        delay[:,0]=rng.uniform(1.01,1.11,7)
        h=rng.normal(size=3);h[0]=rng.uniform(.8,1.5)
        v=[]
        for p in routes:
            F=[generate(p,odds,K@C,h,delay,q) for q in (
                [(1,),(2,)] if len(p)==3 else [(1,1),(1,2),(2,1)])]
            v.append(remove_delay(F))
        assert np.max(abs(gram_from_routes([f[0] for f in v])-rays@g@rays.T))<1e-12
        out=np.array([normalized(f) for f in v])
        assert np.max(abs(out-(M@C-2*S(h))/h[0]**2))<1e-10
        fit=recover@out
        assert np.max(abs(fit-(C-2*S(h)*constant)/h[0]**2))<1e-9
        assert np.max(abs(trace_free4(fit)-trace_free4(C)/h[0]**2))<1e-8
        # Pre-set isotropic freely falling cloud with a measurable initial expansion.
        mu=rng.uniform(.2,2.)
        th=rng.normal()
        T=ric(C)[0,0]
        rate=h[0]
        Schwarz=mu*T+(mu/3-mu**2/2)*th**2
        probe=np.array([rate,-mu*th*rate/2,rate*(Schwarz/6+(mu*th/2)**2)])
        measured=[generate(p,odds,K@C,probe,delay,(0,0)) for p in routes]
        fit=recover@np.array([normalized(f) for f in measured])
        f=measured[0]
        theta=-2*f[1]/(mu*f[0]*(f[0]-1))
        assert abs(theta-th/rate)<1e-10
        v=(mu/3-mu**2/2)*theta**2
        T0=(ric(fit)[0,0]+6*v)/(1-6*mu)
        restored=fit+2*(mu*T0+v)*constant
        assert np.max(abs(restored-C/rate**2))<1e-8
    print('120 random tensors, 57 delayed map jets per tensor, recovered direction Gram and 19 components')
    print('120 volume clocks with isotropic initial flow, recovered all 20 components in local units')
    print('All cubic tests checked to 1e-8 or better')

def warps(odds):
    for k in (1.,0.,-1.):
        f=lambda t: 2*tan(t/2) if k>0 else 2*tanh(t/2) if k<0 else t
        iv=lambda t:2*atan(t/2) if k>0 else 2*atanh(t/2) if k<0 else t
        for i,j in pair:
            for t in (.001,.01,.1):
                r=odds[i,j]*f(t)
                u=iv(r)
                if k>0: check=np.cos(t)*np.cos(u)+np.sin(t)*np.sin(u)*(rays[i]@g@rays[j])-1
                elif k<0: check=np.cosh(t)*np.cosh(u)-np.sinh(t)*np.sinh(u)*(rays[i]@g@rays[j])-1
                else:check=t*t+u*u-2*t*u*(rays[i]@g@rays[j])
                assert abs(check)<1e-12 and abs(f(u)-r)<1e-12 and u>t
    print('189 direct null checks at K=-1,0,1. Identical displayed transfer laws')

def sphere(p,t):
    n=np.linalg.norm(p[2:])
    z=n*t
    return np.r_[np.cos(z),np.sinc(z/np.pi)*t*p[2:]]

def leg(i,j,t):
    # Exact product R^(1,1) x unit sphere. Solve the null equation by bisection.
    p,q=rays[i],rays[j]
    A=sphere(p,t)
    def gap(u):
        B=sphere(q,u)
        d=atan2(np.linalg.norm(np.cross(A,B)),A@B)
        return q[0]*u-p[0]*t-sqrt((q[1]*u-p[1]*t)**2+d*d)
    lo,hi=0.,10*t
    assert gap(lo)<0<gap(hi)
    for _ in range(52):
        m=(lo+hi)/2
        if gap(m)>0:hi=m
        else:lo=m
    return (lo+hi)/2

def curved(routes,M):
    # Display is deliberately nonaffine. Unknown to the reconstruction.
    def clock(t):return t+.31*t*t-.07*t**3
    C=np.zeros(20);C[-1]=-1.
    y=trace_free4(C)/4
    assert np.allclose(y,np.diag([.5,-.5,.5,.5]))
    print('Independent null flights on the product of a flat Lorentzian plane and a sphere')
    prev=1
    for h in (.002,.001,.0005):
        t=h*np.arange(1,6)
        scale=clock(h)
        x=clock(t)/scale
        coeff=np.stack([x**j for j in range(1,6)],axis=1)
        data=[]
        for p in routes:
            z=t.copy()
            for i,j in zip(p,p[1:]):
                z=np.array([leg(i,j,u) for u in z])
            a,b,c=np.linalg.solve(coeff,clock(z)/scale)[:3]
            data.append(normalized([a,b/scale,c/scale**2]))
        fit=np.linalg.lstsq(M,data,rcond=None)[0]
        err=np.max(abs(trace_free4(fit)/4-y))
        print('First proper launch %.5f, maximum trace-free Ricci error %.3e'%(h,err))
        assert err<prev and err<.003
        prev=err
    assert prev<1e-5
    print('Target trace-free Ricci diagonal',np.diag(y))
    print('Synthetic results only, no measured spacetime data.')

if __name__=='__main__':
    K=certificate()
    routes,odds,a,M=paths(K)
    tests(K,routes,odds,a,M)
    warps(odds)
    curved(routes,M)
