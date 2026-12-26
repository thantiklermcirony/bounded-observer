"""R236. All-component Einstein checks and numerical regressions for Exchange.md."""
from fractions import Fraction as F
from itertools import product
from math import asinh, cosh, sinh, sqrt, exp
from random import Random

if not __debug__:
    raise RuntimeError("Assertions required")

D = range(4)


def jets(t, L, ex, ey, dx, dy, c, s, N, e):
    # All exact rational data. L=exp(2 sigma), ex=exp(sqrt2 x), dx=sqrt2 x', etc.
    # e is the instantaneous carrier coefficient, free in the algebraic test.
    cx, sx = (ex+1/ex)/2, (ex-1/ex)/2
    cy, sy = (ey+1/ey)/2, (ey-1/ey)/2
    assert cx**2-sx**2 == cy**2-sy**2 == c**2+s**2 == 1
    ax = -dx/t-N*N*sx*cx
    K, P = (dx*dx+dy*dy)/4, N*N*(sx*sx+sy*sy)/4
    ds = (e-F(1,4))/t+t*(K+P)
    dds = -(e-F(1,4))/t**2-K+P
    Q = [[c,s],[s,-c]]
    R = [[-s,c],[c,s]]
    g, inv = [[[F(0) for _ in D] for _ in D] for _ in range(2)]
    dg, ddg = {}, {}
    for i,j in product(D, repeat=2):
        a=b=d=f=h=F(0)
        if i==j and i<2:
            g[i][j]=L*(-1)**i
            inv[i][j]=1/g[i][j]
            a=2*ds*g[i][j]
            d=(2*dds+4*ds**2)*g[i][j]
        if min(i,j)>=2:
            q,r=Q[i-2][j-2], R[i-2][j-2]
            u=F(i==j)
            m=cx*u+sx*q
            w=sx*u+cx*q
            g[i][j]=-t*m
            inv[i][j]=-(cx*u-sx*q)/t
            a=-m-t*w*dx
            b=-t*sx*N*r
            d=-2*w*dx-t*(m*dx**2+w*ax)
            f=-(sx+t*cx*dx)*N*r
            h=t*sx*N*N*q
        dg[i,j]=[a,b,F(0),F(0)]
        ddg[i,j]=[[d,f,0,0],[f,h,0,0],[0]*4,[0]*4]
    for i,j in product(D,repeat=2):
        assert sum(g[i][k]*inv[k][j] for k in D)==(i==j)
    di={(a,b,l):-sum(inv[a][i]*dg[i,j][l]*inv[j][b]
                     for i,j in product(D,repeat=2) if inv[a][i] and inv[j][b])
        for a,b,l in product(D,repeat=3)}
    def gamma(a,i,j,l=None):
        acc=F(0)
        for b in D:
            r=dg[b,j][i]+dg[b,i][j]-dg[i,j][b]
            if l is None:
                acc+=inv[a][b]*r
            else:
                dr=ddg[b,j][i][l]+ddg[b,i][j][l]-ddg[i,j][b][l]
                acc+=di[a,b,l]*r+inv[a][b]*dr
        return acc/2
    C={(a,i,j):gamma(a,i,j) for a,i,j in product(D,repeat=3)}
    for i,j in product(D,repeat=2):
        ric=sum(gamma(a,i,j,a)-gamma(a,i,a,j) for a in D)
        ric+=sum(C[a,a,b]*C[b,i,j]-C[a,j,b]*C[b,i,a] for a,b in product(D,repeat=2))
        expected=0
        if i==j==0:expected=2*e/t**2+dy**2/2
        if i==j==1:expected=N**2*sy**2/2
        assert ric==expected

def exact():
    g=Random(236)
    for i in range(48):
        r=F(i,47)
        draw=lambda: F(g.randrange(-3,4),g.randrange(1,6))
        jets(1+r,1+abs(draw()),1+abs(draw()),1+abs(draw()),
             draw(),draw(),(1-r*r)/(1+r*r),2*r/(1+r*r),8+i,F(1,2)+abs(draw()))
    print("48 rational metric jets, all 768 covariant Ricci entries checked")
    n=0
    for w,v,t,k,N in product([F(-2,3),F(0),F(3,5)],[F(-3),F(1,2)],
                              [F(1),F(5,4),F(2)],[0,1,64,512],[8,16]):
        # Formal jets of S(w), S'(w), with S'^2=1+2S^2.
        S,C=F(4,7),F(9,7)
        assert C*C==1+2*S*S
        a=-v/t-N*N*S*C-k*w/t**2
        E=v*v+N*N*S*S+k*w*w/t**2
        dE=2*v*a+2*N*N*S*C*v+2*k*w*v/t**2-2*k*w*w/t**3
        assert dE==-2*v*v/t-2*k*w*w/t**3
        H,dH=t*E/2,(E+t*dE)/2
        assert H+t*dH+w*v/2+t*(v*v+w*a)/2==H-t*N*N*(w*S*C-S**2)/2-k*w*w/t
        n+=1
    assert F(5,18)-F(3,32)>F(1,6)
    assert F(1,180)-F(7,16*16*16)>F(1,300)
    assert F(1,720)-F(21,32*32*32)>F(1,1500)
    print(n,"rational energy and virial identities. Finite separation margins passed.")

def run(N,k,velocity,steps):
    # t sigma and T-time integral tau of the material branch and pure shape
    # comparison. j' = D(t)/(4t^2). Both have A^2=1/2 initially.
    h=1/steps
    A=sqrt(.5)
    assert abs(velocity)<=A
    def rhs(t,q):
        w,v,z,b,u,r,s,m,tau,tau0,Dsig,j=q
        def mode(w,v,k):
            S=sinh(sqrt(2)*w)/sqrt(2)
            d=cosh(sqrt(2)*w)
            H=(t*(v*v+N*N*S*S)+k*w*w/t)/2
            return -v/t-N*N*S*d-k*w/t**2,H
        a1,H1=mode(w,v,k)
        a2,H2=mode(z,b,0)
        a3,H3=mode(u,r,0)
        return (v,a1,b,a2,r,a3,1/(4*t)+H1+H2,1/(4*t)+H3,
                exp(s),exp(m),4*k*w*w/t,Dsig/(4*t*t))
    def plus(x,y,d):
        return tuple(a+d*b for a,b in zip(x,y))
    q=(0,velocity,0,sqrt(max(0,.5-velocity**2)),0,A,0,0,0,0,0,0)
    for i in range(steps):
        t=1+i*h
        a=rhs(t,q)
        b=rhs(t+h/2,plus(q,a,h/2))
        d=rhs(t+h/2,plus(q,b,h/2))
        f=rhs(t+h,plus(q,d,h))
        q=tuple(p+h*(u+2*v+2*w+x)/6 for p,u,v,w,x in zip(q,a,b,d,f))
        t+=h
        sigma,sigma0,ta,ta0,L,J=q[6:]
        assert abs((sigma-sigma0)/t+J)<=7/(32*N*N)+1e-8
        if 2*(i+1)==steps:mid=L
    assert mid>=2*k*velocity**2/(3*(3*N*N+2*k))-1e-9
    assert L<=6*k*velocity**2/(N*N+k)+1e-9
    assert sigma0-sigma>=mid/12-7/(16*N*N)-1e-9
    assert ta0-ta>=mid/48-21/(32*N*N)-1e-9
    return L,sigma0-sigma,ta0-ta

def main():
    exact()
    print("N   k/N^2   phase      log volume drop    proper time drop")
    for N in (8,16,32,64):
        for ratio in (0,1/N,1,2):
            k=N*N*ratio
            first=run(N,k,sqrt(.5),N*160)
            second=run(N,k,sqrt(.5),N*320)
            assert max(abs(a-b) for a,b in zip(first,second))<2e-8
            L,vol,tau=second
            if ratio==1:
                assert L>=1/15
                if N>=16:assert vol>1/300
                if N>=32:assert tau>1/1500
            if ratio==1/N:
                # k(I)=N^3*(I-1/2+1/N)^2, d k/dI=2 N^2 at the centre
                assert N*L/2>1/24
            print("%2d  %8.5f   %8.6f   %8.6f         %8.6f"%(N,ratio,L,vol,tau))
        for r in (0,.125,.5,.875):
            run(N,N*N,sqrt(.5*r),N*256)
    limit=(asinh(1)-asinh(.5))/sqrt(2)
    print("Analytic phase limit at k/N^2 = 1, all matter: %.8f"%limit)
    print("16 endpoint grid doublings and 16 partial-share simulations passed.")
if __name__=="__main__":
    main()

