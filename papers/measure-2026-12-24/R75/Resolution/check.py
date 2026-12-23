"""Numerical checks for changing resolution. Requires python-flint."""
from flint import arb as A,ctx
ctx.prec=256
one=A(1)
two=A(2)
Q=(1,0,-1,-2)
def realpow(x,p):
    return (x.log()*p).exp()
def price(q,p,k,j):
    return p*j*j/(k*(1+(1-q*(j/k)**2).sqrt()))
def infer(x,y,z,k,u):
    assert x>y and y>z and z>0
    h=(x*x-y*y)*z
    g=(x*x-z*z)*y
    l=(y*y-z*z)*x
    assert g>h+l
    R=(g+(g*g-4*h*l).sqrt())/(2*h)
    assert R>1 and l/(h*R)<1
    p=R.log()/u.log()
    c=(x-y*R)/(x*x-y*y)
    return p,2*p*k*c
def uniform(eps,nb,nj):
    k=A("67.5")
    u=A(5)/3
    e=A(0,eps)
    assert e.contains(A(eps)) and e.contains(-A(eps))
    assert A("6.06")/(k*(A("64.5")/k)**2)<A(".1").sin()
    def gap(x,y):
        return (x-y)*(x+y)
    def dg(x,y):
        return (2*x+e)*e-(2*y+e)*e
    for q in Q:
        ep=eq=ef=A(0)
        for a in range(nb):
            p=one/2+3*A(2*a+1,1)/(4*nb)
            R=realpow(u,p)
            C=q/(2*p*k)
            for b in range(nj):
                j=A("5.94")+A(".12")*A(2*b+1,1)/(2*nj)
                x,y,z=[price(q,p,k*t,j) for t in (one,R,R*R)]
                assert x+e>y+e and y+e>z+e and z+e>0
                D=gap(x,y)+dg(x,y)
                h=D*(z+e)
                assert D>0 and h>0 and R>1
                X,Y,Z=x+e,y+e,z+e
                dx=2*X*(Z*R*R-Y*R)+gap(Y,Z)
                dy=2*Y*(X-Z*R*R)-gap(X,Z)*R
                dz=gap(X,Y)*R*R+2*Z*(Y*R-X)
                d=e*dx+e*dy+e*dz
                # R_true - lower noisy root > R_true - 1
                dR=A(0,(d/(h*(R-1))).abs_upper())
                dC=(e-e*R-(y+e)*dR-C*dg(x,y))/D
                dp=(dR/R).log1p()/u.log()
                dq=2*k*(p*dC+dp*C+dp*dC)
                # Fourth descending reading at the next geometric area.
                y4=price(q,p,k*R**3,j)
                B=p*j*j/(2*k)
                Ct=C+dC
                Bt=B+e-C*(2*x+e)*e-dC*X*X
                dR3=(3*R*R+(3*R+dR)*dR)*dR
                U=R**3+dR3
                disc=U*U-4*Bt*Ct
                assert Bt>0 and disc>0
                yhat=2*Bt/(U+disc.sqrt())
                denom=U-Ct*(yhat+y4)
                assert denom>0
                dy4=(e-C*(2*x+e)*e+dC*(y4*y4-X*X)-dR3*y4)/denom
                ef=max(ef,abs(dy4).abs_upper())
                ep=max(ep,abs(dp).abs_upper())
                eq=max(eq,abs(dq).abs_upper())
        assert ep<A(".00037") and eq<A(".30") and ef<A(".000063")
        print("q=%2d   %.7g   %.7g   %.7g"%(q,float(ep),float(eq),float(ef)))

def orbit(q,p):
    j=A(6)
    k=A("67.5")
    def value(n):
        return k*realpow((A("64.5")+n)/k,p)
    a=value(0)
    u=j/a
    S=(A(0),one)
    M=(u,(1-q*u*u).sqrt())
    out=[]
    for n in range(249):
        dx,dz=M[0]-S[0],M[1]-S[1]
        E=p*a*(dx*dx+(dz*dz/q if q else 0))/2
        assert abs(E-price(q,p,a,j))<A("1e-25")
        if n in (3,48,123,248): out.append(E)
        b=value(n+1)
        rho=a/b
        dot=q*S[0]*M[0]+S[1]*M[1]
        c=(1-rho*rho*(1-dot*dot)).sqrt()
        S,M=M,tuple((c+rho*dot)*m-rho*s for s,m in zip(S,M))
        a=b
    ph,qh=infer(*out[:3],k,A(5)/3)
    C=qh/(2*ph*k)
    B=out[0]-C*out[0]**2
    U=realpow(A(5)/3,3*ph)
    predicted=2*B/(U+(U*U-4*B*C).sqrt())
    assert abs(predicted-out[3])<A("1e-20")
    assert abs(ph-p)<A("1e-20") and abs(qh-q)<A("1e-20")
    return out

def blocking():
    print("Two edges, J=3, p=1. Compare one edge at same current, total length and q.")
    for q in Q:
        j=A(3)
        a=price(q,one,A("64.5"),j)/j
        b=price(q,one,A("65.5"),j)/j
        c=(a+b)/(1-q*a*b)
        assert abs((c-a-b)/(a*b*c)-q)<A("1e-50")
        print("q=%2d  two %.12g  one %.12g  one minus two % .7g"%
              (q,float(j*(a+b)),float(j*c),float(j*(c-a-b)) if q else 0.0))
    print("Clock start t=1, interval 1/4; midpoint error and curved response.")
    target=A("1.25").log()
    j=A(2)
    for n in (1,2,4,8,16,32,64):
        s,theta,D=A(0),A(0),A(0)
        for i in range(n):
            k=4*n+A(i)+one/2
            s+=1/k
            theta+=(j/k).asinh()
            D+=price(-1,one,k,j)
        assert s<target and theta<j*target and D<j*j*target/2
        print("%2d   %.8g   %.8g   %.8g"%(n,float(target-s),float(j*target-theta),float(j*j*target/2-D)))
    # Three distinct positive residues, exact rational Vandermonde witness.
    from fractions import Fraction as F
    r=[F(2,t) for t in (129,131,133)]
    z=[-x*x for x in r]
    a,b,c,d,e=[sum(x*y**m for x,y in zip(r,z)) for m in range(5)]
    det=a*c*e+2*b*c*d-a*d*d-c**3-e*b*b
    assert det==r[0]*r[1]*r[2]*((z[0]-z[1])*(z[0]-z[2])*(z[1]-z[2]))**2 and det>0
    print("Three-edge Hankel determinant %.8g (positivity verified exactly)."%float(det))

if __name__=="__main__":
    blocking()
    print("Three-price inversion. 8192 interval boxes. Error units 1e-6 per price.")
    print("         exponent      label        fourth price  (rounded upper bounds)")
    uniform(".000001",256,8)
    ctx.prec=8192
    for q in Q:
        for p in (one/2,one,A("1.5"),A(2)):
            out=orbit(q,p)
            if p==one:
                print("Projected orbit p=1, q=%2d, prices "%q+"  ".join("%.10g"%float(y) for y in out))
    print("16 ambient recurrences x 249 edges. Reconstruction errors below 1e-20.")
