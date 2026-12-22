"""Echo times for two gravitating, stress-matched scalar preparations."""
from fractions import Fraction as F
from scipy.integrate import solve_ivp
from numpy import linspace,max as nmax,abs as nabs
# Spatial scale A,B, rates H,K, field data U,V,C, elapsed proper time T
def evolve(s,r,k):
    A,B,H,K,U,V,C,T=r
    G=A*(H+2*K)
    return [A*A*H,A*B*K,1.5*A*U*U-G*H,1.5*A*C*C-G*K,
            -A*H*U-k*V,-G*V+k*U,-A*K*C,A]

def run(k,stop=.8):
    grid=linspace(0,stop,401)
    p=solve_ivp(evolve,(0,stop),[1]*7+[0],args=(k,),method="DOP853",
                rtol=2e-13,atol=2e-15,t_eval=grid,dense_output=True)
    assert p.success
    A,B,H,K,U,V,C,T=p.y
    err=nmax(nabs(2*H*K+K*K-.75*(U*U+V*V+2*C*C)))
    assert min(min(A),min(B))>0 and err<2e-11
    print("profile",k,"constraint below 2e-11")
    return p.sol

# Exact Taylor coefficients via convolution for the polynomial ODE.
def series(k,N):
    R=[[F(1)] for _ in range(7)]+[[F(0)]]
    A,B,H,K,U,V,C,T=R
    for n in range(N):
        def triple(x,y,z):
            return sum(x[i]*y[j]*z[n-i-j] for i in range(n+1) for j in range(n-i+1))
        def dil(x):return triple(A,H,x)+2*triple(A,K,x)
        data=[triple(A,A,H),triple(A,B,K),F(3,2)*triple(A,U,U)-dil(H),
              F(3,2)*triple(A,C,C)-dil(K),-triple(A,H,U)-k*V[n],
              -dil(V)+k*U[n],-triple(A,K,C),A[n]]
        for l,q in zip(R,data):
            l.append(q/(n+1))
            assert abs(l[-1])<=11**(n+1)
    return R

def enclosure(P,s):
    assert 11*s<1
    val=sum(p*s**i for i,p in enumerate(P))
    rem=(11*s)**len(P)/(1-11*s)
    return val-rem,val+rem

def corners(l,r,scale=10**12):
    return (l*scale//1,-((-r)*scale//1))
if __name__=="__main__":
    X,Y=run(1),run(-1)
    print("2d   T(+) T(-)   return-frequency fractions + and -")
    for s in (.01,.04,.10,.20,.40,.60,.80):
        p,q=X(s),Y(s)
        print("%.2f %.10f %.10f %.10f %.10f"%(s,p[-1],q[-1],1/p[0],1/q[0]))
    A,B=series(1,40),series(-1,40)
    assert [b-a for a,b in zip(A[0][:4],B[0][:4])]==[0,0,0,1]
    assert [b-a for a,b in zip(A[-1][:5],B[-1][:5])]==[0,0,0,0,F(1,4)]
    s=F(1,25)
    ap,aq=enclosure(A[0],s)
    bp,bq=enclosure(B[0],s)
    tp,tq=enclosure(A[-1],s)
    up,uq=enclosure(B[-1],s)
    for p,q,ref in ((ap,aq,X(.04)[0]),(bp,bq,Y(.04)[0]),(tp,tq,X(.04)[-1]),(up,uq,Y(.04)[-1])):
        assert abs(float((p+q)/2)-ref)<1e-12
    assert up>tq and bp>aq
    print("Certified intervals times 10^12 at 2d=1/25")
    for name,p,q in (("time +",tp,tq),("time -",up,uq),("time gap",up-tq,uq-tp),
                     ("frequency gap",1/aq-1/bp,1/ap-1/bq)):
        print(name,*corners(p,q))
