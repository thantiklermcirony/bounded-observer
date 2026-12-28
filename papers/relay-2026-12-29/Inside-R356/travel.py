"""R356. Exponential position sampling. Deterministic checks, Python and NumPy."""
from itertools import product
from math import sqrt, lcm
from fractions import Fraction
import numpy as np


def close(a,b):
    np.testing.assert_allclose(a,b,rtol=3e-9,atol=2e-9)


def step(H,rate):
    """Integrate |<i|exp(-itH)|j>|^2 against the exponential density."""
    e,U=np.linalg.eigh(H)
    G=rate/(rate+1j*(e[:,None]-e[None,:]))
    P=[]
    for row in U:
        a=row[None,:]*U.conj()
        P.append(np.sum((a@G)*a.conj(),axis=1))
    P=np.array(P)
    close(P.imag,0.)
    P=P.real
    assert P.min()>-1e-12
    close(P.sum(axis=0),1.)
    close(P.sum(axis=1),1.)
    return P


def hit(P,a,b):
    # First two moments, conditioned on the initial site, by first-step recursion.
    keep=[x for x in range(len(P)) if x!=b]
    A=np.eye(len(keep))-P.T[np.ix_(keep,keep)]
    m=np.linalg.solve(A,np.ones(len(keep)))
    s=np.linalg.solve(A,2*m-1)
    i=keep.index(a)
    return m[i],s[i]-m[i]**2


def commute(P,a,b):
    x,y=hit(P,a,b)
    z,t=hit(P,b,a)
    return x+z,y+t


def clock(H):
    # Compute the weights by sign twirls, independent of the probability kernel.
    n=len(H)
    W=np.zeros((n,n))
    arrays=[]
    for i in range(n):
        s=np.ones(n)
        s[i]=-1
        arrays.append((1-np.outer(s,s))/2)
    for i in range(n):
        for j in range(i):
            block=arrays[i]*arrays[j]*H
            W[i,j]=W[j,i]=np.vdot(block,block).real/(2*n)
    return np.diag(W.sum(axis=0))-W


def excess(H,a,b):
    """Spectrum of the complementary operator in the paper. Small graphs only."""
    n=len(H)
    D=np.kron(H,np.eye(n))-np.kron(np.eye(n),H.T)
    U=np.eye(n*n)[:,::n+1]
    V=D@U
    C=V.conj().T@V
    close(C,2*n*clock(H))
    inv=np.linalg.pinv(C,hermitian=True)
    Z=np.eye(n*n)-U@U.T-V@inv@V.conj().T
    close(Z@Z,Z)
    h=np.eye(n)[a]-np.eye(n)[b]
    y=V@inv@h
    R=2*n*np.vdot(y,y).real
    close(R,h@np.linalg.pinv(clock(H))@h)
    close(U.T@D@y,h)
    e,Q=np.linalg.eigh(Z@D@Z)
    c=abs(Q.conj().T@Z@D@y)**2
    return R,e**2,c


def tests():
    rng=np.random.default_rng(356)
    directed=0
    count=0
    for n in range(2,9):
        for mode in range(4):
            M=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            if mode%2==0:
                M=M.real
            if mode<2:
                M=np.triu(M,-1)*np.tril(np.ones_like(M),1)
            H=(M+M.conj().T)/2
            a,b=0,n-1
            R,e,c=excess(H,a,b)
            B=np.ptp(np.linalg.eigvalsh(H))
            rates=np.array([0.15,0.4,1.,3.,12.])
            K=[]
            for r in rates:
                P=step(H,r)
                directed+=int(np.max(abs(P-P.T))>1e-8)
                k,_=commute(P,a,b)
                close(k,R*r*r/2+2*n+n*np.sum(c*r*r/(r*r+e)))
                assert R*r*r/2+2*n<=k+1e-7*max(1.,k)
                assert k<=(r*r+B*B)*R/2+1e-7*max(1.,k)
                if n==2:
                    close(k,(r*r+B*B)*R/2)
                K.append(k)
                count+=1
            slopes=np.diff(K)/np.diff(rates**2)
            assert np.all(np.diff(slopes)<=1e-7*max(1.,R))
            assert min(slopes)>=R/2-1e-7*max(1.,R)
    print("General identities and bounds:",count,"cases,",directed,"asymmetric kernels")


def diamonds(signs,J=1.):
    """Hubs 0..m then m pairs of arm sites. Each sign is +1 or -1."""
    m=len(signs)
    H=np.zeros((3*m+1,3*m+1))
    for i,s in enumerate(signs):
        u=m+1+2*i
        H[i,u:u+2]=[J,J]
        H[i+1,u:u+2]=[J,s*J]
    return H+H.T


def signed_tests():
    checked=0
    print("Four diamonds, J=rate=1. Counts and variance ranges over all sign orders")
    for m in range(1,7):
        n=3*m+1
        groups=[[] for _ in range(m+1)]
        for signs in product((1,-1),repeat=m):
            s=signs.count(-1)
            H=diamonds(signs)
            h=np.eye(n)[0]-np.eye(n)[m]
            R=h@np.linalg.pinv(clock(H))@h
            close(R,n*m)
            if s:
                p=np.eye(n)[0]
                for _ in range(n):
                    close(p[m],0.)
                    p=H@p
            if m<=3:
                _,e,c=excess(H,0,m)
                close(c.sum(),2*s)
                close(e@c,0.)
            for rate in (0.25,1.,3.5):
                k,var=commute(step(H,rate),0,m)
                close(k,n*(m*rate**2/2+2+2*s))
                if rate==1.:
                    groups[s].append((k,var))
                checked+=1
        if m==4:
            for s,g in enumerate(groups):
                vals=np.array(g)
                print(f"s={s}  E={vals[0,0]:.0f}  var=[{min(vals[:,1]):.3f}, {max(vals[:,1]):.3f}]")
    print("Checked",checked,"signed-chain cases using direct hitting equations")
    for m,s in ((5,0),(7,2),(12,12)):
        J=1.7
        H=diamonds([-1]*s+[1]*(m-s),J)
        nu=2*J*sqrt((1+s)/m)
        t=commute(step(H,nu),0,m)[0]/nu
        close(t,2*(3*m+1)*sqrt(m*(1+s))/J)
    print("Optimal-rate values from direct dynamics: m=5,7,12 with J=1.7")


def integer_solve(A,B):
    """Fraction-free elimination of an integer system with several right sides."""
    n=len(A)
    rows=[a+b for a,b in zip(A,B)]
    prev=1
    for k in range(n-1):
        pivot=rows[k][k]
        assert pivot
        for i in range(k+1,n):
            row=rows[i]
            t=row[k]
            for j in range(k+1,len(row)):
                row[j],rem=divmod(pivot*row[j]-t*rows[k][j],prev)
                assert not rem
            row[k]=0
        prev=pivot
    X=[None]*n
    for i in reversed(range(n)):
        X[i]=[]
        for col in range(len(B[0])):
            x=rows[i][n+col]-sum(rows[i][j]*X[j][col] for j in range(i+1,n))
            X[i].append(Fraction(x,rows[i][i]))
    return X


def rational_solve(A,b):
    rows=[]
    for a,z in zip(A,b):
        row=a+[z]
        d=lcm(*(x.denominator for x in row))
        rows.append([int(x*d) for x in row])
    return [x[0] for x in integer_solve([r[:-1] for r in rows],[[r[-1]] for r in rows])]


def exact_step(H):
    # Real integer H and rate 1. Take diagonal entries of (1 + ad_H^2)^(-1)
    # acting on each site projector, using the real symmetric subspace.
    n=len(H)
    H=H.astype(np.int64)
    Pairs=[(i,j) for i in range(n) for j in range(i,n)]
    M=[]
    for i,j in Pairs:
        X=np.zeros_like(H)
        X[i,j]=X[j,i]=1
        A=H@X-X@H
        B=X+H@A-A@H
        M.append([int(B[u,v]) for u,v in Pairs])
    rhs=[[int(i==j==k) for k in range(n)] for i,j in Pairs]
    Q=integer_solve(list(map(list,zip(*M))),rhs)
    P=[Q[Pairs.index((i,i))] for i in range(n)]
    assert all(sum(row)==1 and min(row)>=0 for row in P)
    return P


def exact_hit(P,a,b):
    keep=[x for x in range(len(P)) if x!=b]
    A=[[int(x==y)-P[y][x] for y in keep] for x in keep]
    m=rational_solve(A,[1]*len(keep))
    s=rational_solve(A,[2*x-1 for x in m])
    i=keep.index(a)
    return m[i],s[i]-m[i]**2


def budget():
    var=[]
    for signs in product((1,-1),repeat=4):
        P=exact_step(diamonds(signs))
        u,v=exact_hit(P,0,4)
        w,z=exact_hit(P,4,0)
        assert u+w==52+26*signs.count(-1)
        var.append(v+z)
    assert max(var)==8166
    failure=max(var)/(1000*13**2)+Fraction(200000,31000**2)
    assert failure<Fraction(1,20)
    print("All 16 sign patterns, exact arithmetic: max variance",max(var))
    print("1,000 trips, cap 169,000 readings, deadline 200,000: failure <=",failure)


if __name__=="__main__":
    tests()
    signed_tests()
    budget()
    print("PASS")
