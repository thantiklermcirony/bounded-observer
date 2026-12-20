"""Exact rational bounds for the distributed radial and axial pulses of Mass.md."""
from fractions import Fraction as Q
from math import comb

pi_lo, pi_hi = Q(314,100),Q(22,7)


def power_shift(deg,c):
    return [comb(deg,k)*c**(deg-k) for k in range(deg+1)]


def numerator(piece):
    # P(z) = -b6'(3+z), on j < z < j+1.
    return [sum(Q((-1)**(i+1)*comb(6,i),24)*power_shift(4,3-i)[k]
                for i in range(4+piece)) for k in range(5)]


def bernstein(poly,x,dx):
    # Coefficients in powers of u at z=x+dx*u, then in the Bernstein basis.
    n=len(poly)-1
    a=[dx**j*sum(comb(k,j)*x**(k-j)*poly[k] for k in range(j,n+1))
       for j in range(n+1)]
    return [sum(Q(comb(i,k),comb(n,k))*a[k] for k in range(i+1))
            for i in range(n+1)]


def radial_norms(n=256):
    # w(z)=P(z)/z, W=(3/d)^3 w/(2*pi). First interval cancels z.
    maxw=maxw1=maxg=integral=lower=Q(0)
    dz=Q(1,n)
    for j in range(3):
        p=numerator(j)
        if j == 0:
            assert p[0] == 0 and p[2] == 0
            f=p[1:]
            a=[k*f[k] for k in range(1,len(f))]
            b=[k*(k-1)*f[k] for k in range(2,len(f))]
            c=a[1:]
        else:
            f=p
            a=[(k-1)*t for k,t in enumerate(p)]
            b=[(k-2)*(k-1)*t for k,t in enumerate(p)]
            c=a
        for i in range(n):
            z=j+dz*i
            scale=z if j else 1
            def bound(poly):
                return max(map(abs,bernstein(poly,z,dz)))
            maxw=max(maxw,bound(f)/scale)
            maxw1=max(maxw1,bound(a)/scale**2)
            def lower_abs(poly):
                bs=bernstein(poly,z,dz)
                return max(0,min(bs),-max(bs))
            scale_hi=(z+dz) if j else 1
            low=max(lower_abs(b),lower_abs(c))/scale_hi**3
            lower+=6*low*((z+dz)**3-z**3)
            g=max(bound(b),bound(c))/scale**3
            maxg=max(maxg,g)
            integral+=6*g*((z+dz)**3-z**3)
    results=(27*maxw/(2*pi_lo),81*maxw1/(2*pi_lo),
             243*maxg/(2*pi_lo),integral)
    assert all(x<y for x,y in zip(results,[Q(43,10),11,78,42]))
    # The volume angular factor cancels the exact factor in W.
    assert lower>Q(81,2)
    print("Integrated radial envelope above",float(lower))
    print("Upper certificates for W, gradient, Hessian, integrated radial envelope")
    print("  ",*(f"{float(t):.6g}" for t in results))
    return results


def lower_bounds():
    # Use the slope b6'(2) and its reflected value.
    slope=Q(16-6,24)
    radial=4*9*slope/3
    assert radial==5
    tail=((Q(3,2))**6-6*(Q(1,2))**6)/720
    axial=2*(Q(2,3)*(1-3*tail)-9*Q(1,100)**2)
    assert axial>Q(126,100)
    print("Mass lower bounds, units q/d^2:",radial,"and",float(axial))


def materials():
    w,w1,g=Q(43,10),Q(11),Q(78)
    u=Q(1,20)
    # Distributed gates, energy densities in units q/d^5.
    p,j,r=w*u**2,w1*u/3,g/3
    beam=Q(1,4)
    assert 2*p+j<beam
    assert Q(9,8)*(2*p+j)<beam
    base=4*beam+Q(9,8)*(r+4*p)+w/8
    assert base<32 and base+r<58
    assert max(g/3,w1*u,3*p/2)<58
    # Include all mirrors and static hardware, also in the radial completion.
    pad=Q(33,32)
    mr=4*pi_hi*pad**3/3+Q(9,8)*(Q(42,3)+4*u**2)+Q(1,8)
    assert mr<21
    integ=Q(9,8)*(Q(27,16)*u+Q(9,2)*u**2)
    light=(6+Q(5,32))*integ+Q(9,8)*(Q(27,4)+4*u**2)+Q(1,8)
    assert light<Q(84,10)
    u=Q(1,200)
    # Axial stream energy densities before radial convolution, in line units.
    beam=Q(3,2)
    assert beam/2>Q(2,3) and 3>Q(8,3) and Q(3,2)>Q(4,3)
    ma=(6+Q(1,2)+14*beam*u)/4
    assert ma==Q(1321,800) and ma*w<8
    assert (Q(16,3)+16*u)*w/4<8
    assert Q(2,3)*u*w < Q(15,1000)
    print("Upper bounds on M/(q/d^2), spherical, lean radial and axial")
    print("  ",float(mr),float(light),float(ma))

def scales():
    for name,u,lim,factor,mmin,mmax,qlo,qhi in [
        ("radial",Q(1,20),58,Q(33,32),5,21,Q(88,1000),Q(89,1000)),
        ("axial",Q(1,200),8,3,Q(126,100),Q(166,100),Q(83,1000),Q(92,1000))
    ]:
        lo,hi=(Q(1,2),Q(1,2)) if name=="radial" else (Q(45,100),Q(53,100))
        assert 64*qlo**2<lo and 64*qhi**2>hi
        mu_lo=mmin*qlo/u**2
        mu_hi=mmax*qhi/u**2
        r=2*factor*u
        assert 2*r<1
        # h and T * max first derivatives with two identical arms.
        h=16*pi_hi*lim*qhi*factor**2/u**3
        dh=h*(1+2/(factor*u))
        assert h<4*10**9 and dh<5*10**11
        # Newtonian static cross phase, linear in each label.
        phi_min=8*qlo*mu_lo*(1-6*r**2)/(1+2*r)**3
        phi_max=8*qhi*mu_hi/(1-2*r)**3
        print(name,"M/m_P",float(mu_lo),float(mu_hi))
        print("  h, derivative coefficients",float(h),float(dh))
        print("  static phase bounds",float(phi_min),float(phi_max))
        assert phi_min>(60 if name=="radial" else 2200)
        # The Drive clock is budgeted only in the radial case.
        if name=="radial":
            assert (5*10**63+2)/Q(10**64) < qlo/(8*u**2)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    radial_norms()
    lower_bounds()
    materials()
    scales()
