"""R241. Synthetic observer calibration and sharp exclusion checks.
No data files or measured values are used. Run Python 3 with assertions on.
"""
from fractions import Fraction as F
from math import sqrt, log, exp, isclose
from itertools import product

def close(x,y,tol=4e-9):
    assert isclose(x,y,rel_tol=tol,abs_tol=tol),(x,y)

def mink(u,v):
    return u[0]*v[0]-sum(x*y for x,y in zip(u[1:],v[1:]))

def add(u,v):
    return tuple(x+y for x,y in zip(u,v))

def scale(s,u):
    return tuple(s*x for x in u)

def gram(u,v):
    # u(t)=u[0]+t*u[1]. Return value and two derivatives.
    return (mink(u[0],v[0]),mink(u[1],v[0])+mink(u[0],v[1]),2*mink(u[1],v[1]))

def mul(f,g):
    return f[0]*g[0],f[1]*g[0]+f[0]*g[1],f[2]*g[0]+2*f[1]*g[1]+f[0]*g[2]

def compose(f,g):
    return f[0],f[1]*g[1],f[2]*g[1]**2+f[1]*g[2]

def sqrtjet(f):
    s=sqrt(f[0])
    return compose((s,.5/s,-.25/s**3),f)

def law(x,eta):
    # V/T=sqrt(G), primes here in x.
    return sqrtjet((1-x-eta*x**4,-1-4*eta*x**3,-12*eta*x**2))

def experiment(T,a,l1,l2,Vjet,e,z):
    # Independently differentiate the action on arbitrary gradient variations.
    # e=E/T, z=Z/T. Vjet in units T with derivatives wrt x.
    v,dv,ddv=Vjet
    basis=[(0,l1,0,0),(0,0,l2,0),(sqrt(e*T),0,0,0),(0,0,0,sqrt(z*T))]
    def H(k,pol):
        u=[(p,scale(c,k)) for p,c in zip(basis,pol)]
        m=gram(u[0],u[0])
        n=gram(u[1],u[1])
        o=gram(u[0],u[1])
        det=add(mul(m,n),scale(-1,mul(o,o)))
        dens=sqrtjet(det)
        q=add(gram(u[2],u[2]),gram(u[3],u[3]))
        close(q[0],T*(e-z))
        V=compose((T*v,dv,ddv/T),q)
        return a*.5*(m[2]+n[2])-mul(dens,V)[2]
    def unit(i):
        return tuple(1 if j==i else 0 for j in range(4))
    def shear(i):
        def s(w):
            return H((w,i,1-i,0),unit(i))
        return -s(0)/(s(1)-s(0))
    def spectrum(p,i,j):
        # det(H) in a decoupled 2D subspace is quadratic in speed squared.
        def D(w):
            k=(w,)+p
            a,b=unit(i),unit(j)
            h1,h2=H(k,a),H(k,b)
            cross=(H(k,add(a,b))-h1-h2)/2
            return h1*h2-cross**2
        c,y,z=D(0),D(1),D(2)
        close(y,D(-1))
        l=(z-4*y+3*c)/12
        s=1+(c-y)/l
        p0=c/l
        gap=sqrt(max(0,s*s-4*p0))
        return (s-gap)/2,(s+gap)/2
    d=(shear(0),shear(1))
    r,fast=spectrum((0,0,1),2,3)
    if e+z>0:
        close(fast,1)
    if e>0:
        mixed=spectrum((1,0,0),0,2)
    elif z>0:
        mixed=spectrum((sqrt(.5),0,sqrt(.5)),0,3)
    else:
        mixed=None
    return d,r,mixed

def odds(x):
    return x/(1-x)

def Gread(d0,d):
    return odds(d0[0])*odds(d0[1])/(odds(d[0])*odds(d[1]))

def invert(d,r,u,v):
    A=d/(u*v)-1
    alpha=((1+A)*(u+v-d)-1)/(1-d)
    B=1-r*(1+A)
    return A,B,alpha

def check():
    cases=0
    for T,ar,l,eta in product((.5,1.,3.),(.6,1.,1.5),(.7,1.,1.7),(0.,.03,.1)):
        d0,_,_=experiment(T,T*ar,1/l,1.,law(0,eta),0,0)
        for e,z in ((.5,0),(0,.5),(.5,.5),(.48,.26),(.31,.57)):
            x=e-z
            v,p,s=law(x,eta)
            d,r,(u,w)=experiment(T,T*ar,l,1.2,law(x,eta),e,z)
            G=Gread(d0,d)
            close(G,v*v)
            g=-2*v*p
            gp=-2*(p*p+v*s)
            ceiling=x+p/(2*s)
            h=x+G/g
            close(ceiling,x+(h-x)/(1+2*G*gp/g**2))
            if x>0:
                assert ceiling<=h+1e-12 and h<=1+1e-12
            close(r,(1-2*s*z/p)/(1+2*s*e/p))
            assert 0<r<1 and 0<u<w<1+1e-9
            if e>0:
                A,B,alpha=invert(d[0],r,u,w)
                close(A,2*s*e/p)
                close(B,2*s*z/p)
                close(alpha,-2*p*e/v)
                close(A/(A+1-B),e/(x+p/(2*s)))
                close(A/alpha,-v*s/p**2)
                if z==0:
                    assert r<=G+1e-9
                    close(G/r-1,3*eta*x**4+(-v*s/p**2-1)*(-x*2*v*p))
                residual=G*(1+alpha*(1-B/A))-1
            else:
                correction=4*(1-u)*(1-w)/(1-d[0])
                close(correction,2*s*z/p+2*p*z/v)
                residual=G*(r+correction)-1
            close(residual,3*eta*x**4)
            cases+=1
    print(cases,"direct action-Hessian reconstructions passed, with changing strain.")
    # Same reference even if the signal potential differs at nonzero bias.
    for eta in (0.,.1):
        d0,_,_=experiment(1,1,1,1,law(0,eta),0,0)
        for e,z in ((.5,.5),(.5,0),(0,.5)):
            d,r,(u,w)=experiment(1,1,1,1,law(e-z,eta),e,z)
            print("eta %.1f  x %+.2f  d %.8f  G %.8f  r %.8f  u %.8f  v %.8f"%
                  (eta,e-z,d[0],Gread(d0,d),r,u,w))

def exclusions():
    # Exact rationals for all interval computations.
    eps=F(1,2000)
    dcenter=F(5873,10000)
    # Verify rounded center with a rational inequality.
    assert (1/(dcenter+eps)-1)**2<F(79,160)<(1/(dcenter-eps)-1)**2
    Glo=(odds(F(1,2)-eps)/odds(dcenter+eps))**2
    Ghi=(odds(F(1,2)+eps)/odds(dcenter-eps))**2
    # Timelike example with eta=0.1, x=0.5.
    g=F(21,20)
    G=F(79,160)
    chi=g/G+2*F(3,10)/g
    actual=1/(1+chi/2)
    rcenter=F(round(actual*10000),10000)
    assert abs(actual-rcenter)<eps and rcenter+eps<Glo
    print("Biased challenger, squared speed errors +/-0.0005.")
    print("G in [%.7f, %.7f], r in [%.7f, %.7f]. Disjoint."%
          (Glo,Ghi,rcenter-eps,rcenter+eps))
    # Balanced null calibration, using A derived from r independently of u,v.
    e=F(1,20000)
    d=F(1,2)
    r=F(1,3)
    u=F(1,3)
    v=F(1)
    alo=(1-r-e)/(1+r+e)
    ahi=(1-r+e)/(1+r-e)
    # clip v<=1 conditionally on causality
    low=((1+alo)*(u+v-d-3*e)-1)/(1-d+e)
    high=((1+ahi)*(u+v-d+2*e)-1)/(1-d-e)
    assert low>0
    blo=low*F(4999,5000)
    bhi=high*F(5001,5000)
    assert F(499,1000)<=blo<F(1,2)<bhi<=F(501,1000)
    print("Balanced reference, squared speed errors +/-0.00005.")
    print("E0/T in [%.8f, %.8f], b in [%.8f, %.8f] before enlargement."%
          (low,high,blo,bhi))
    bminus=F(499,1000)
    rminus=F(499,1000)
    floor=bminus/(1-rminus)
    L=F(4,5)
    m=L*(1-((floor-L)/(1-L))**2)
    assert m/bminus<F(634,10000)
    print("Endpoint ceiling >= %.9f, length at or below %.2f <= %.9f, fraction <= %.6f."%
          (floor,L,m,m/bminus))

def sharpness():
    # The limiting piecewise extremal has h'=0 after the join.
    # A continuous ramp takes (log(h-L))' smoothly back to zero.
    L=.8
    floor=.499/.501
    b=.5
    m=L*(1-((floor-L)/(1-L))**2)
    for smooth in (.01,.001,.0001,.00001):
        # h=L+(1-L)exp(-I). I' below threshold equals 1/(2(L-x)).
        # Up to m-smooth integrate exactly. Then taper I' on the remaining strip.
        c=m-smooth
        I=.5*log(L/(L-c))
        I+=.5*(1-(L-m)/smooth*log(1+smooth/(L-m)))
        h=L+(1-L)*exp(-I)
        assert floor<h<1 and m-smooth>0
        print("Round width %.5f, bad length %.8f, endpoint ceiling %.9f."%
              (smooth,c,h))
    # Narrow continuous spike in -G''.
    c=.25
    d=.0001
    for t in (.001,.00001,.0000001):
        G=1-c-d*t/6
        g=1+d/2
        chi=g/G+2*d/(t*g)
        Zmax=1/chi
        Fend=b+(1-b-d*(b-c))/(1+d)
        assert Fend>.9999 and Zmax<1-c
        print("Spike half-width %.7f, central Zmax/T %.9f, endpoint ceiling %.9f."%
              (t,Zmax,Fend))

if __name__=="__main__":
    check()
    exclusions()
    sharpness()

