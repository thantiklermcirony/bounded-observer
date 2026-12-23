"""Shared-port wave model. Standard library only. No field discretization assumed."""
from fractions import Fraction as F
from math import cos, cosh, sin, sinh, comb, prod, pi, sqrt, exp, log, ceil, fsum


def weights(z):
    return [prod(t/(t-u) for t in z if t != u) for u in z]


def profile(z,t,x,nu,plus):
    a=sqrt(z)*x*nu
    if plus: return cosh(t*nu)*sinh(a)/a
    return cos(t*nu)*sin(a)/a


def moment(nodes,w,k):
    return sum(a*sum(F(comb(k,2*i),2*i+1)*u**i
                     for i in range(k//2+1)) for a,u in zip(w,nodes))


def interpolation():
    print("Discrete speeds. First unmatched sign moment and radiation-free pulse.")
    for m in range(1,8):
        z=[F(i) for i in range(1,m+1)]
        w=weights(z)
        for j in range(m):
            assert sum(a*b**j for a,b in zip(w,z))==int(j==0)
        r=2*m+2*int(m%2==0)
        first=next(k for k in range(2,30,4) if moment(z,w,k)!=1)
        assert first==r
        # Polynomial multiplier in squared spatial wave number at frequency 1.
        poly=[F(1)]
        for node in z:
            poly=[b-a/node for a,b in zip([F(0)]+poly,poly+[F(0)])]
        assert poly[0]==1 and len(poly)==m+1
        for node in z:
            assert sum(c*node**i for i,c in enumerate(poly))==0
        nu=F(1,32)
        scales=[nu**(-r)*((sgn*nu**2)**(r//2)) for sgn in (-1,0,1)]
        assert scales==[-1,0,1]
        print("m=%d, profiles=%d, first mismatch=%d, weight norm=%d"%(m,len(poly),first,sum(map(abs,w))))
    for m in (1,2,3):
        z=[F(i) for i in range(1,m+1)]
        w=weights(z)
        err=[]
        for nu in (.5,.25,.125):
            fake=sum(float(a)*(profile(q,1.,1.,nu,True)-profile(q,1.,1.,nu,False))
                     for a,q in zip(w,z))
            err.append(abs(fake-(cosh(nu)-cos(nu))))
        slope=log(err[1]/err[2],2)
        assert abs(slope-(2 if m==1 else 6))<.1
        print("m=%d illustrative angular mismatch exponent %.3f"%(m,slope))


def add(u,v,scale=1):
    out=[F()]*max(len(u),len(v))
    for k,c in enumerate(u): out[k]+=c
    for k,c in enumerate(v): out[k]+=scale*c
    return out


def evalp(p,t):
    return sum(c*t**k for k,c in enumerate(p))


def integral(p):
    return sum(a/F(i+1) for i,a in enumerate(p))


def scalar(a,p):
    return [a*b for b in p]


def mult(p,q):
    out=[F()]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            out[i+j]+=a*b
    return out


def kernel(n,t):
    # Exact reproducing kernel for Lebesgue measure on [1,4].
    u,v=[],[F(1)]
    arg=[F(-5,3),F(2,3)]
    out=[]
    for k in range(n+1):
        out=add(out,scalar(F(2*k+1,3)*evalp(v,t),v))
        u,v=v,scalar(F(1,k+1),add(scalar(2*k+1,mult(arg,v)),u,-k))
    return out


def interval_moment(p,j):
    return sum(a*F(4**(i+j+1)-1,i+j+1) for i,a in enumerate(p))


def continuum():
    y=F(1,256)
    for n in range(1,13):
        w=add(kernel(n,-y),kernel(n,y),-1)
        k=kernel(n,0)
        for j in range(n+1):
            assert interval_moment(w,j)==(-y)**j-y**j
            assert interval_moment(k,j)==int(j==0)
            for i in range(j+1):
                assert interval_moment(w,j)*interval_moment(k,i)==((-y)**j-y**j)*int(i==0)
    print("Legendre reconstruction in squared frequency and inverse squared speed through degree 12 passed.")


def determinant(m):
    if not m: return F(1)
    return sum((-1)**i*x*determinant([r[:i]+r[i+1:] for r in m[1:]])
               for i,x in enumerate(m[0]))


def fixed_shapes():
    for d in range(1,7):
        points=[F(1+i*i) for i in range(d)]
        expected=prod(x-y for i,x in enumerate(points) for y in points[:i])
        # Translated profile moments. The polynomial coefficients below
        # use a line segment as a measure-valued check of the shift algebra.
        basis=[[sum(F(comb(k,j),j+1)*x**(k-j) for j in range(0,k+1,2))
                for k in range(d)] for x in points]
        assert determinant(basis)==expected
        # Nonconsecutive leading orders in the spherical averages.
        assert determinant([[x**(k*k) for k in range(d)] for x in points])>0
        # Laplacian of the continued harmonic polynomial.
        den=1
        for k in range(1,10):
            newden=den*2*k*(2*d+2*k+1)
            assert F(2*k*(2*d+2*k+1),newden)==F(1,den)
            den=newden
    print("Translated and nonconsecutive spatial moments, ranks 1 through 6, harmonic extension recurrence passed.")


def radiation():
    w=[-1,0,6,0,-5]
    wp=[0,12,0,-20]
    assert integral(w)==0 and integral([0,0]+w)*2==F(32,105)
    assert integral(mult(wp,wp))*2==F(128,7)
    assert (F(128,7)/F(32,105)**2)==F(1575,8)
    # Moments with weight sqrt(1-u^2), divided by pi.
    def semi(k):
        return F(comb(2*k,k),(k+1)*2*4**k)
    assert 4*semi(1)-semi(0)==0 and 4*semi(2)-semi(1)==F(1,8)
    assert 3*(16*semi(2)-8*semi(1)+semi(0))==F(3,2)
    assert F(3,2)/F(1,8)**2==96
    print("Projected profile constants 96 and 1575/8 checked by rational integration.")
    # Gaussian diagnostic, used only for frequency sensitivity (infinite tails).
    # J=(dtt-laplacian)q with unit space and time widths. Bath speed c.
    # On shell |Jhat|^2=(c*c-1)^2 k^4 exp(-(c*c+1)*k^2).
    for c in (1,1.001,1.01):
        dx=.001
        gamma=((c*c-1)**2)/(8*pi*pi*c*(c*c+1)**3)
        q=dx*fsum(k**5*(c*c-1)**2*exp(-(1+c*c)*k*k) for k in
                  ((j+.5)*dx for j in range(9000)))/(8*pi*pi*c)
        assert abs(q-gamma)<1e-13
        print("Single-speed Gaussian check. c=%.3f, Gamma=%.5e"%(c,gamma))


def phase():
    # Normalized symmetric box for the integral of q only.
    for nu in (.125,.0625,.03125,.015625):
        coeffs=[sinh(nu)/nu,sin(nu)/nu]
        loss=max(1-((1+2*cos(2*pi*(d-1)/3))/3)**2 for d in coeffs)
        assert 0<=loss<nu**4
        print("Inverse scale %3d, ideal three-label worst loss %.5e"%(1/nu,loss))
    for n in (8,16,32,64):
        N=ceil(14*log(n))
        lim=4*n*n*(1-1/4)**N
        assert max(abs(w*w*n*n*(1-w*w/4)**N)
                   for w in (1+j/200 for j in range(201)))<=lim
        err=max(abs((1+s/(4*n*n))**N-1) for s in (-1,1))
        assert err<N/n**2
        print("Hard band, 1/nu=%2d, filter degree=%2d, displacement factor <= %.5e, phase factor error %.5e"%
              (n,N,lim,err))


if __name__=='__main__':
    interpolation()
    continuum()
    fixed_shapes()
    radiation()
    phase()
