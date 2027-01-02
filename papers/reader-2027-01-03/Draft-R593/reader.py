"""R593 finite ring. Local sparse gates in a three-boson sector, no circuit library."""
import numpy as np
from itertools import combinations_with_replacement, product
from math import comb, sqrt, cos, pi
from fractions import Fraction as F

A=np.array([[17,15,8,0],[8,0,8,0],[17,15,-8,0],[8,0,-8,0]])
assert (A[0]-A[1]==A[2]-A[3]).all()
assert (A[:,0]**2==(A[:,1:]**2).sum(axis=1)).all()

def check(a,b,tol=2e-10):
    err=np.max(np.abs(a-b))
    assert err<tol,err

def apply(U,x):
    i,j,a=U
    y=np.zeros_like(x)
    np.add.at(y,i,a.reshape((-1,)+(1,)*(x.ndim-1))*x[j])
    return y

def adj(U):
    i,j,a=U
    return j,i,a.conj()

def norm(v):
    return np.sum(abs(v)**2,axis=0)

def model(n):
    # Memory is location n, cells 0..n-1. One signal, two symmetrized references.
    occ=lambda a:list(product(a,range(n+1)))
    B=[(u,v,w,b) for u in occ([0,1]) for v,w in combinations_with_replacement(occ([2,3]),2)
       for b in (0,1)]
    ix={z:i for i,z in enumerate(B)}
    D=len(B)
    S=lambda u:(u[0],(u[1]+1)%n if u[1]!=n else n)
    perm=np.array([ix[S(u),min(S(v),S(w)),max(S(v),S(w)),b] for u,v,w,b in B])
    Q=np.array([A[u]+A[v]+A[w] for (u,_),(v,_),(w,_),b in B])
    onboard=np.array([sum(A[x,0] for x,y in z[:3] if y==n) for z in B])
    cell=np.array([[sum(A[x,0] for x,y in z[:3] if y==u) for z in B] for u in range(n)])
    rho=np.exp(2j*pi*np.array([1,0,2,1])/n)
    def gate(cols):
        i,j,a=map(np.array,zip(*cols))
        assert np.all(Q[i]==Q[j])
        return i,j,a.astype(complex)
    def mixer(t,y):
        def legs(p):
            x,z=p
            if z not in (y,n):return [(p,1)]
            f=rho[x] if z==n else 1
            m,o=(sqrt(t),-1) if z==n else (1,sqrt(t))
            return [((x,r),c*f/sqrt(t+1)) for r,c in [(n,m),(y,o)] if c]
        cols=[]
        for j,(u,v,w,b) in enumerate(B):
            for (l,a),(r,c),(s,d) in product(legs(u),legs(v),legs(w)):
                amp=a*c*d*sqrt((1+int(r==s))/(1+int(v==w)))
                i=ix[l,min(r,s),max(r,s),b]
                cols.append((i,j,amp))
        return gate(cols)
    def meter():
        cols=[]
        X=np.array([[0,1],[1,0]])
        I=np.eye(2)
        H=np.array([[1,1],[1,-1]])/sqrt(2)
        # Each interior pair is q+r versus p+s, with a possible spectator.
        for j,(u,v,w,b) in enumerate(B):
            bit=int(u[0]==0)
            ref=(2+bit,n)
            if u[1]!=n or ref not in (v,w):
                for c in range(2):cols.append((j-b+c,j,H[c,b]))
                continue
            rem=w if v==ref else v
            other=(3-bit,n)
            k=ix[(bit,n),min(rem,other),max(rem,other),0]
            for c in range(2):
                cols.append((j-b+c,j,(I+X)[c,b]/2))
                cols.append((k+c,j,1j*(-1)**bit*(I-X)[c,b]/2))
        return gate(cols)
    def state(sign,theta):
        v=np.zeros(D,complex)
        phases=np.array([1,1j*sign,-1j,sign])/2
        for j,((x,i),(r,a),(s,b),m) in enumerate(B):
            if m or n in (i,a,b):continue
            h=int(x==0)+int(r==2)+int(s==2)
            if h in (1,2):
                amp=phases[2*(h-1)+int(x==0)]*np.exp(1j*h*theta)
                amp*=rho[x]**i*rho[r]**a*rho[s]**b/n**1.5
                if r==s and a!=b:amp*=sqrt(2)
                v[j]=amp
        check(norm(v),1)
        return v
    def translation(U,V):
        # Position y+1 is implicitly the next translated head path.
        def rows(op,shift):
            r,c,z=op
            result={}
            for a,b,w in zip(shift[r],shift[c],z):
                result[a,b]=result.get((a,b),0)+w
            return result
        l=rows(U,perm)
        r=rows(V,np.arange(D))
        assert l.keys()==r.keys()
        check(np.array([l[q]-r[q] for q in l]),0)

    X=np.column_stack([state(sign,angle) for sign in (1,-1) for angle in (0,.43,2.1)])
    M=meter()
    translation(M,M)
    rng=np.random.default_rng(593)
    c=rng.normal(size=(D,3))+1j*rng.normal(size=(D,3))
    check(apply(M,apply(M,c)),c)
    mixers=[[mixer(t,(y+t)%n) for t in range(n)] for y in range(n)]
    cases=0
    for y,k in product(range(n),range(1,n+1)):
        f=k/n
        C=mixers[y][:k]
        translation(C[-1],mixers[(y+1)%n][k-1])
        check(apply(adj(C[-1]),apply(C[-1],c)),c)
        W=C+[M]+[adj(u) for u in C[::-1]]
        L=len(W)
        views=[X]
        for U in W:views.append(apply(U,views[-1]))
        Z=views[-1]
        hit=(1+f*f*(f+sqrt(2)*(1-f)))/2
        check(norm(Z[::2,:3]),hit)
        check(norm(Z[1::2,3:]),hit)
        check(norm(Z[onboard>0]),0)
        E=np.sum(Q[:,0,None]*abs(X)**2,axis=0)
        check(E,37.5)
        for j,v in enumerate(views):
            depth=min(j,L-j)
            check(np.sum(onboard[:,None]*abs(v)**2,axis=0),depth*E/n)
            slots=np.arange(n)
            profile=(1-(((slots-y)%n)<depth)+depth*(slots==(y+depth)%n))
            density=cell+(slots[:,None]==(y+depth)%n)*onboard
            check(density@(abs(v)**2),profile[:,None]*E/n)
        # Squared overlap with input after throwing away pointer.
        Fld=Z.reshape(-1,2,X.shape[1])
        fid=np.sum(abs(np.sum(X[::2,None,:].conj()*Fld,axis=0))**2,axis=0)
        w=1-f**3-1.5*f*f*(1-f)
        check(fid,(hit-w/2+w/sqrt(2))**2+(1-hit-w/2+w/sqrt(2))**2)
        if k==n:
            check(Z[::2,:3],X[::2,:3])
            check(Z[1::2,3:],X[::2,3:])
        if n==2 and y==0:
            direct(W,views)
        cases+=X.shape[1]
    print('Ring sites',n,'sector including meter',D,'prefix / position / sign / phase cases',cases)

def direct(W,views):
    # H in the invariant history rooted at position zero. Bare diagonal energies
    # commute with all edges and are removed in the interaction picture.
    L=len(W)
    def H(x):
        y=np.zeros_like(x)
        for j,U in enumerate(W):
            a=sqrt((j+1)*(L-j))/(L+1)
            y[j+1]+=a*apply(U,x[j])
            y[j]+=a*apply(adj(U),x[j+1])
        return y
    for t in [.37,.25*pi*(L+1),.5*pi*(L+1)]:
        z=np.zeros_like(views)
        z[0]=views[0]
        term=z.copy()
        for m in range(1,82):
            term=H(term)*(-1j*t/m)
            z+=term
        u=t/(L+1)
        for j,v in enumerate(views):
            check(z[j],sqrt(comb(L,j))*(-1j*np.sin(u))**j*np.cos(u)**(L-j)*v)
        check(norm(z.reshape(-1,z.shape[-1])),1)
        for j,U in enumerate(W):
            check(2*np.sum(z[j+1].conj()*apply(U,z[j]),axis=0).real,0)
    print('Static Hamiltonian action verified, length',L,'three times and six inputs')

def calibration():
    rng=np.random.default_rng(593)
    count=0
    for m in range(10):
        n=m+1
        best=np.sin(np.pi*np.arange(1,n+1)/(n+1))*sqrt(2/(n+1))
        for b in (best,rng.normal(size=n)+1j*rng.normal(size=n)):
            b=b/np.linalg.norm(b)
            V=np.sum(abs(b[1:]*b[:-1]))
            assert V<=cos(pi/(m+2))+1e-12
            if abs(b[0]-best[0])<1e-9:check(V,cos(pi/(m+2)))
            # Direct phase average of a single pair times a shared pilot.
            D=np.zeros((2*n,2*n),complex)
            for u in range(m+2):
                phase=np.exp(2j*pi*u/(m+2))
                c=b*phase**np.arange(n)
                for sign in (1,-1):
                    z=np.kron(np.array([1,1j*sign*phase])/sqrt(2),c)
                    D+=sign*np.outer(z,z.conj())/(m+2)
            check(np.sum(abs(np.linalg.eigvalsh(D)))/2,V)
            count+=1
    print('Phase averages, path bounds and coherent pilot tests',count)

def burden():
    for k in range(1,101):
        L=2*k+1
        numerator=sum(comb(L,j)*min(j,L-j) for j in range(L+1))
        assert F(numerator,2**L)==F(L,2)*(1-F(comb(2*k,k),4**k))
        if k in (2,4,16,64,100):
            print('k=N',k,'midpoint stored fraction',f'{numerator/2**L/k:.9f}')
    print('100 exact midpoint burden identities')
if __name__=='__main__':
    for n in (2,3,4,5):model(n)
    calibration()
    burden()
