"""R231. Exact static lapse checks and floating point material averages."""
from fractions import Fraction as Q
from math import cos, sin, fsum, pi
from itertools import product

def responses(u,a,b,c,k):
    """MP energy responses given U and its first four x derivatives."""
    d=-b/u**3
    e=a*a/u**4
    r=-2*d
    rp=2*(c/u**3-3*a*b/u**4)
    rpp=2*(k/u**3-6*a*c/u**4-3*b*b/u**4+12*a*a*b/u**5)
    er=2*r*(d+e)-r*r/2-2*(rpp+a*rp/u)/u**2
    eq=-6*d*d-12*e*e-24*d*e-4*a*c/u**6
    return er,eq

# A second derivation directly differentiates the static density in N,
# holding the spatial metric U^2 I fixed. Triples are value, D and D^2.
def mul(a,b):
    return (a[0]*b[0],a[1]*b[0]+a[0]*b[1],
            a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2])
def add(*args):
    return tuple(sum(r) for r in zip(*args))
def scale(a,k):
    return tuple(k*z for z in a)
def power(a,n):
    x,y,z=a
    return (x**n,n*x**(n-1)*y,n*(n-1)*x**(n-2)*y*y+n*x**(n-1)*z)

def euler(u,a,b,c,k):
    t=(u,a,b)
    q=mul((a,b,c),power(t,-1))
    n=power(t,-1)
    np=scale(mul((a,b,c),power(t,-2)),-1)
    npp=add(scale(mul((b,c,k),power(t,-2)),-1),
             scale(mul(power((a,b,c),2),power(t,-3)),2))
    cx=mul(add(npp,scale(mul(q,np),-1)),power(mul(n,power(t,2)),-1))
    cy=mul(mul(q,np),power(mul(n,power(t,2)),-1))
    ell=add(cx,scale(cy,2))
    ax=scale(mul(add(mul((b,c,k),power(t,-1)),scale(power(q,2),-1)),power(t,-2)),-2)
    ay=scale(mul((b,c,k),power(t,-3)),-1)
    bx=add(ax,scale(cx,-1))
    by=add(ay,scale(cy,-1))
    r=add(ell,scale(bx,-1),scale(by,-2))
    def vary(f,fx,fy):
        zero=f-fx[0]*cx[0]-2*fy[0]*cy[0]
        first=mul(mul(q,t),add(scale(fy,2),scale(fx,-1)))
        second=mul(t,fx)
        return -(zero+(second[2]-first[1])/u**3)/2
    return (vary(r[0]**2,scale(r,4),scale(r,4)),
            vary(ell[0]**2+bx[0]**2+2*by[0]**2,
                 scale(add(ell,scale(bx,-1)),2),scale(add(ell,scale(by,-1)),2)))

def exact_checks():
    for t in product((1,2,3),(-2,0,1),(-1,-2,-3),(0,1),(0,1)):
        x=tuple(map(Q,t))
        assert euler(*x)==responses(*x)
    print("Exact independent lapse variations: 108 jets x 2 actions.")
    # Check two fourth-order symbol contractions for fixed d,e,w,v.
    for d,e,w,v in product((1,2,3),(1,2),(-2,1,3),(0,1)):
        z=e*v
        def invariants(r,t):
            # r is a lapse Hessian increment, t an MP Hessian increment.
            # Frame with E along axis 1 or 2, so v is zero or e.
            ell=d+e+r-t
            b1=d+e-2*z-t-r
            b2=d+e-2*(e-z)-t
            b3=d+e-t
            j=(w,-d-e-w,-d)
            c=(w+d+2*z,j[1]+d+2*(e-z),j[2]+d)
            return (ell-b1-b2-b3,ell**2+b1**2+b2**2+b3**2,
                    8*(j[0]*(c[0]+r-t)+(j[1]+t)*c[1]+(j[2]+t)*c[2]))
        def linear(p,m):return tuple(Q(a-b,2) for a,b in zip(p,m))
        assert linear(invariants(1,0),invariants(-1,0))==(2,4*z,8*w)
        assert linear(invariants(0,1),invariants(0,-1))==(2,-4*(2*d+e),8*(e-2*z-2*w))
        assert all(a-b-c+h==0 for a,b,c,h in zip(invariants(1,1),invariants(1,0),
                    invariants(0,1),invariants(0,0)))
    print("Static symbol differences, 36 exact cases.")

def integrate(n,p):
    # Midpoint quadrature at least p sites per wavelength.
    m=int(n*p/pi)+1
    eta=n**(-.25)
    den=[];cr=[];cq=[];base=[];qr=[];qq=[];bulk=[]
    for j in range(m):
        x=(2*j+1)/m-1
        w=(1-x*x)**4
        y=2+x/4-x*x/16
        z=.25-x/8
        co=cos(n*x);si=sin(n*x)
        u=y+eta**2*co/n**2
        a=z-eta**2*si/n
        b=-.125-eta**2*co
        assert -2*b>(1+eta)/8 and u>0
        r,q=responses(u,a,b,eta**2*n*si,eta**2*n*n*co)
        den.append(w)
        cr.append(w*co*r/n**1.5)
        cq.append(w*si*q/n**.5)
        base.append(w*(-2*b)*r/n)
        qr.append(w*(-2/y**5))
        qq.append(w*(-2*z/y**6))
        bulk.append(w*(-4/y**5))
    return [fsum(a)/fsum(den) for a in (cr,cq,base,qr,qq,bulk)]

if __name__=="__main__":
    exact_checks()
    print("n  cosine contrast/n^(5/4)  sine contrast/n^(1/4)  unmarked R2/n")
    for n in (512,2048,8192,32768):
        vals=integrate(n,16)
        coarse=integrate(n,8)
        assert max(abs(a-b) for a,b in zip(vals,coarse))<1e-9
        print(n,*("%.8f"%z for z in vals[:3]))
    assert max(abs(a-b) for a,b in zip(vals[:3],vals[3:]))<1e-6
    print("limits",*("%.8f"%z for z in vals[3:]))
    print("Midpoint refinements agree within 1e-9 in the displayed scaling.")
