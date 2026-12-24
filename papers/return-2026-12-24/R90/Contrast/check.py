"""A phase reference constrained by total energy. Only algebraic intervals certify bounds."""
from math import atan,comb,exp,pi,sqrt,isqrt
from fractions import Fraction as Q
import numpy as np

r=Q(64,65)**16
F=Q(64,65)**8
delta=2*atan(1/8)
N=12000
b=np.array([comb(16,j)/2**16 for j in range(17)])
ph=np.exp(1j*delta*np.arange(-8,9))
def full(c):
    return (c-1+sqrt((1+c)**2-4*c*float(r)))/2

def mp(L,c):
    c=float(c)
    p=np.sin(pi*np.arange(1,L+1)/(L+1))**2
    p/=sum(p)
    B=np.zeros((L+16,L))
    C=np.zeros_like(B,dtype=complex)
    for j in range(L):
        B[j:j+17,j]=b
        C[j:j+17,j]=b*ph
    # Pair levels related by reversal. Concavity ensures this restriction is harmless.
    T=(np.eye(L)+np.eye(L)[::-1])[:(L+1)//2].T/2
    u=p[:T.shape[1]].copy()*2
    if L%2:u[-1]/=2
    B=B@T
    C=C@T
    def evaluate(u):
        q=B@u
        z=C@u/q
        R=np.sqrt((1+c)**2-4*c*np.abs(z)**2)
        a=C-z[:,None]*B
        h=(z[:,None].conj()*a).real
        D=(R+c-1)/2
        g=B.T@D-h.T@(2*c/R)
        H=(a.conj().T@(a*(2*c/(q*R))[:,None])).real+h.T@(h*(8*c*c/(q*R**3))[:,None])
        return q@D,g,H
    for j in range(150):
        obj,g,H=evaluate(u)
        if max(g)-obj<2e-12:break
        active=u>0
        d=np.zeros_like(u)
        d[active]=np.linalg.solve(H[np.ix_(active,active)]+1,g[active]-obj)
        d-=u*sum(d)
        if max(g[active])-obj<1e-10 or g@d<=0:
            d=-u.copy()
            d[g.argmax()]+=1
        a=min(1., 1/max(-d[active]/u[active]))
        for k in range(60):
            y=np.maximum(0,u+a*d)
            y[y<1e-15]=0
            if min(B@y)>0 and evaluate(y)[0]>=obj+a*(g@d)*.05-5e-16:break
            a/=2
        u=y/sum(y)
    return T@u
def val(c,p):
    c=float(c)
    q=np.convolve(p,b)
    z=np.convolve(p,b*ph)/q
    s=abs(z)**2
    R=np.sqrt((1+c)**2-4*c*s)
    p0=q@((1+(1+c-2*s)/R)/2)
    p1=q@((1-(1+c-2*c*s)/R)/2)
    return p0,p1,c*p0-p1

scale=10**21

def phase(t):
    x,y=1,0
    for _ in range(abs(t)):
        x,y=63*x-16*y,16*x+63*y
    k=65**(8-abs(t))
    return x*k, (y if t>=0 else -y)*k

U=[phase(j-8) for j in range(17)]
B=[comb(16,j) for j in range(17)]
A=65**8
assert sum(B[j]*U[j][0] for j in range(17))==2**16*A*F
assert sum(B[j]*(j-8)*U[j][1] for j in range(17))==2**16*A*F

def certify(weights,c,check_endpoints=False):
    """All bounds below use integers and rationals, including the sqrt enclosure."""
    assert 0<c<1 and sum(weights)>0 and min(weights)>=0
    L=len(weights)
    G=[Q(0)]*L
    D=Zlo=Zhi=raw=Q(0)
    for n in range(L+16):
        J=range(max(0,n-L+1),min(n+1,17))
        terms=[(B[j]*weights[n-j],*U[j]) for j in J]
        m=sum(w for w,x,y in terms)
        q=Q(m,2**16*sum(weights))
        den=A*(m or 1)
        X=sum(w*x for w,x,y in terms)
        Y=sum(w*y for w,x,y in terms)
        s=Q(X*X+Y*Y,den*den)
        assert 0<=s<=1
        raw+=q*s
        R2=(1+c)**2-4*c*s
        lo=Q(isqrt((R2*scale**2)//1),scale)
        hi=lo+Q(1,scale)
        assert 0<lo and lo*lo<=R2<=hi*hi
        D+=q*(lo+c-1)/2
        h=1+c-2*s
        Zlo+=q*(1+h/(hi if h>=0 else lo))/2
        Zhi+=q*(1+h/(lo if h>=0 else hi))/2
        for j in J:
            x,y=U[j]
            d=(1+c)**2-4*c*Q(x*X+y*Y,A*den)
            assert d>=0
            G[n-j]+=Q(B[j],2**16)*(c-1+d/lo)/2
    if check_endpoints:
        assert L>=3 and weights[0]==weights[-1] and not any(weights[1:-1])
        # End tangents are exactly equal by symmetry, and average to D_exact.
        assert max(G[1:-1])<D
    return D,max(G),Zlo,Zhi,raw

def decimal(q,upper=False):
    a=-((-q*10**10)//1) if upper else (q*10**10)//1
    return ('-' if a<0 else '')+str(abs(a)//10**10)+'.'+str(abs(a)%10**10).zfill(10)

if __name__=="__main__":
    print("c=r, L, certified lower and upper bounds on optimal contrast")
    for L in (1,2,3,4,5,6,8,12,16,24,32,64):
        p=mp(L,r) if L>1 else np.ones(1)
        w=[round(float(x)*10**14) for x in p]
        d,u,*_=certify(w,r)
        assert 0<=u-d<Q(1,10**10)
        print("%2d"%L,decimal(max(d,0)),decimal(u,True))
    for L in (3,4):
        certify([1]+[0]*(L-2)+[1],r,check_endpoints=True)
    print("L=3,4 exact endpoints-only optima certified")
    e=Q(1,50)
    a=certify([1,1],r)[4]
    d,u,l,h,raw=certify([1,1],a-e)
    assert a==raw and a>r
    mu=d-2*e*(a-e)-e
    assert mu>Q(43,1000)
    print("L=2 intrinsic calibration, r1 Z0 Z1 (approximations)")
    print("%.10f %.10f %.10f"%(a,l,(a-e)*h-d))
    print("expected margin >=",decimal(mu))
    print("failure probability bound %.5g"%exp(-2*N*.043**2/(.96**2+.98**2+1)))
    d,u,*_=certify([1,1],r-e)
    mu=u-2*e*(r-e)-e
    assert mu< -Q(11,1000)
    v=3/(4*N)+1/(16*N**2)
    print("L=2 supplied ideal calibration, expected margin <=",decimal(mu,True))
    print("power upper bound %.7f"%(v/(v+.011**2)))
    d,u,l,h,raw=certify([1,0,1],r)
    margin=d-2*e*h-3*e*(r-2*e)-2*e
    assert l>3*e and margin>Q(13,1000)
    print("L=3 supplied ideal calibration, Z0 Z1 (approximations)")
    print("%.10f %.10f"%(l,r*h-d))
    print("margin on simultaneous good event >=",decimal(margin))
    print("failure probability bound %.7f"%(3*exp(-2*N*.02**2)))
    c=float(r)
    print("unrestricted %.12f, asymptotic coefficient %.9f"%
          (full(c),4*pi**2*c*c/sqrt((1+c)**2-4*c*c)))
    print("sine-squared reference: L and L^2 times deficit (numerical)")
    for L in (64,256,1024,4096,16384):
        p=2*np.sin(pi*np.arange(1,L+1)/(L+1))**2/(L+1)
        print(L,"%.4f"%(L*L*(full(c)-val(c,p)[2])))
