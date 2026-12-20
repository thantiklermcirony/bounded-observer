"""Exact response and conservative error certificates. Run python -B Pair.py."""
from fractions import Fraction as Q
from math import comb, pi, sqrt
from functools import lru_cache


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


@lru_cache(None)
def transverse(j):
    return sum(comb(j,h)*comb(2*h,h)*comb(2*j-2*h,j-h) for h in range(j+1))


@lru_cache(None)
def moment(power, r):
    # Integral of exp(i r k1) S^2 (m1+S)^power. S=m2+m3.
    return (-1)**r*sum(comb(power, i)*comb(2*i, i-r)*transverse(j)
                       for i in range(r, power+1) for j in [power-i+2])


def kernel(r, nmax):
    # 4^(n-1) P_(n-1)(1-L/8) by integer polynomial recurrence.
    p, q=[0], [1]
    out = [Q(0)]
    for n in range(1, nmax+1):
        out.append(Q(sum(v*moment(j,r) for j,v in enumerate(q)), 8*4**(n-1)))
        p,q=q,[8*a-b-16*c for a,b,c in zip(q+[0],[0]+q,p+[0,0])]
    return out


def smooth(M):
    # Four rectangular lists convolved, total M.
    n=4*(M-1)
    w=[sum((-1)**i*comb(4,i)*choose(j-i*M+3,3) for i in range(5)) for j in range(n+1)]
    assert sum(w)==M**4 and w==w[::-1] and max(w)<=M**3 and min(w)>=1
    return w


def phase(M, r):
    w=smooth(M)
    k=kernel(r,len(w)-1)
    return sum(k[n]*sum(a*b for a,b in zip(w,w[n:])) for n in range(1,len(w)))/M**6


def check_lattice():
    import Quiet
    x, y = {}, Quiet.numerator()[1,1]
    response = [kernel(r,9) for r in range(9)]
    for r, row in enumerate(response):
        assert not any(row[:r+1]) and row[r+1]==Q(5,2*4**r)
    for n in range(1,10):
        for r, row in enumerate(response):
            assert row[n]==Q(y.get(((1,1),(r,0,0)),0), 2*4**n)
        x,y=y,Quiet.advance(x,y)
    print("81 exact axial checks against Quiet, including contact-free separations.")
    print("M  R     phase/g^2      g approx     upper bound v     lower score")
    for M in (8,16,24,32,48,64):
        for r in (3,4,6):
            f=phase(M,r)
            assert f>0
            up=Q(22,7)/(4*f)*Q(168,M**4)
            lower=2*Q(1414,1000)*max(0,1-2*up)
            if M==32 and r==4:
                assert lower>Q(28,10)
            print(f"{M:2} {r:2}   {float(f):.10f}   {sqrt(pi/(4*f)):.6f}   {float(up):.10f}   {float(lower):.8f}")


def polyeval(p,x):
    return sum(c*x**j for j,c in enumerate(p))


def check_continuum():
    # Difference of the two sums of four uniform variables, shifted by four.
    p = [Q(sum((-1)**j*comb(8,j)*choose(7,i)*(4-j)**(7-i)
               for j in range(5)),5040) for i in range(8)]
    assert p==[Q(151,315),0,-Q(1,3),0,Q(1,9),0,-Q(1,36),Q(1,144)]
    p.extend([0,0])
    D=[3*p[i]-Q(3,2)*(i+1)*p[i+1]+Q(1,4)*(i+1)*(i+2)*p[i+2] for i in range(8)]
    assert polyeval(D,Q(1,2))==Q(3443,2240)
    # Convert D((2+x)/5) to degree-seven Bernstein coefficients.
    b=[sum(D[j]*comb(j,i)*Q(2**(j-i),5**j) for j in range(i,8)) for i in range(8)]
    coeff=[sum(b[i]*Q(comb(h,i),comb(7,i)) for i in range(h+1)) for h in range(8)]
    assert min(coeff)>Q(152,100) and max(coeff)<Q(154,100)
    print("D(1/2) =", polyeval(D,Q(1,2)), "Bernstein interval",min(coeff),max(coeff))
    # For the logarithm after two integrations by parts, weight each log(2*j).
    w=[Q(c*(2*j)**2,4) for j,c in enumerate([35,-56,28,-8,1])]
    assert sum(w)==0 and w[2]+2*w[4]==144 and w[3]==-72
    # 2 atanh(1/7) and upper geometric tail.
    loglo=2*sum(Q(1,(2*j+1)*7**(2*j+1)) for j in range(10))
    I=72*loglo
    Iupper=I+144*Q(1,21*7**21)*Q(49,48)
    assert Q(20713,1000)<I<Iupper<Q(20714,1000)
    assert -sum(2*j*c for j,c in enumerate([35,-56,28,-8,1]))//2==20
    pi_lo,pi_hi=Q(314,100),Q(22,7)
    v=Iupper/(960*pi_lo)
    assert v<Q(7,1000)
    assert 1-(pi_hi/2-Q(152,100))**2/2>Q(998,1000)
    assert 2*Q(1414,1000)*Q(986,1000)*Q(998,1000)>Q(278,100)
    print(f"Point integral {float(I):.10f}. Smooth radial v < {float(v)+1e-9:.9f}. Score > 2.78.")
    # Axial actuator with flight R/50, active half-length R/100 and
    # auxiliary radial smearing at most R/100. Bound variation in x=r/T.
    z=Q(3,5)
    dp=sum(i*abs(c)*z**(i-1) for i,c in enumerate(p) if i)
    ddp=sum(i*(i-1)*abs(c)*z**(i-2) for i,c in enumerate(p) if i>1)
    shift=Q(1,100)*(3*dp+Q(101,100)*ddp)
    assert shift<Q(3,100)
    Lam=pi_hi/(4*Q(149,100))
    v2=Lam*Iupper/(15*pi_lo*32)
    assert v2<Q(74,10000) and 2*Q(1414,1000)*(1-2*v2)>Q(278,100)
    print(f"Axial actuator D shift < {float(shift)+1e-9:.9f}. At tuned strength v < 0.0074. Score > 2.78.")


def check_state():
    from cmath import exp
    from itertools import product
    from math import sin
    states=list(product([1,-1], repeat=2))

    def y(a,b):
        return -1j*a*(a==-b)

    def z(a,b):
        return a*(a==b)

    def b0(a,b):
        return -(z(a,b)+y(a,b))/sqrt(2)

    def b1(a,b):
        return -(z(a,b)-y(a,b))/sqrt(2)

    # Include unequal causal gains, covariance and independent path records.
    for u,w in [(pi/4,pi/4),(0.43,-0.2),(0.072,0.19),(0,0)]:
        alpha=(u+w)/2
        for c,v,l,m in [(0,0.007,1,1),(-0.05,0.1,0,0.9),(0.084,0.1,0.8,0.86)]:
            V=max(v,abs(c+1j*(u-w)/2))
            def rho(a,b,h,j):
                i,k=a-h,b-j
                ph=alpha*(a*b-h*j)-(h*b-j*a)*(u-w)/2
                return exp(1j*ph-(V*(i*i+k*k)+2*c*i*k)/2)*l**(a!=h)*m**(b!=j)/4

            def corr(A,B):
                return sum(rho(a,b,h,j)*A(h,a)*B(j,b)
                           for a,b in states for h,j in states)

            d=exp(-2*V)*l*sin(2*u)
            e=exp(-2*V)*m*sin(2*w)
            assert abs(corr(y,z)+d)<1e-12 and abs(corr(z,y)+e)<1e-12
            assert abs(corr(y,b0)+corr(y,b1)+corr(z,b0)-corr(z,b1)-sqrt(2)*(d+e))<1e-12
    print("12 direct four-state checks, including asymmetric switching and path records.")
    for a,b,p,q in product([-1,1],repeat=4):
        assert abs(a*(p+q)+b*(p-q))==2
    import random
    rng=random.Random(917)
    def dot(a,b):
        return sum(i.conjugate()*j for i,j in zip(a,b))
    def unit(b):
        return [i/sqrt(dot(b,b).real) for i in b]
    def rnd():
        return [complex(rng.gauss(0,1),rng.gauss(0,1)) for _ in range(8)]
    def expect(h):
        return sum(dot(h[4*i+2*j:4*i+2*j+2],h[4*i+2*j:4*i+2*j+2]).real
                   *(1-2*i)*(1-2*j) for i in range(2) for j in range(2))
    # Output basis diagonalizes a fixed A reading and B's preserved label.
    for trial in range(300):
        t=(trial%100)/99
        up=unit([x*(t if i//2%2 else 1) for i,x in enumerate(rnd())])
        h=[x*(1 if i//2%2 else t) for i,x in enumerate(rnd())]
        proj=dot(up,h)
        dn=unit([x-proj*z0 for x,z0 in zip(h,up)])
        assert abs(dot(up,dn))<1e-12
        cat=[(x+z0)/sqrt(2) for x,z0 in zip(up,dn)]
        alt=[(x-z0)/sqrt(2) for x,z0 in zip(up,dn)]
        d=(expect(up)+expect(dn))/2
        assert abs(expect(cat)+expect(alt)-2*d)<1e-12
        assert 2*d-1<=expect(cat)+1e-12<=2*d+1+2e-12
        leak=sum(sqrt(sum(abs(x)**2 for i,x in enumerate(vec) if i//2%2!=j))
                 for j,vec in enumerate([up,dn]))
        assert abs(expect(cat)-(expect(up)+expect(dn))/2)<=leak+1e-12
    assert Q(96,50)**2*2>Q(2715,1000)**2
    # An exact example that attains the guessing ceiling and both contrasts.
    p=Q(16,25)
    c=Q(24,25)
    assert c*c==4*p*(1-p) and (1+c)/2==Q(98,100)
    assert (2*p-1)**2+c**2==1
    print("Tight record example. Overlap",c,"guess probability",p,"control",(1+c)/2)
    print("At dA,dB >= 0.98, the mixture bound alone gives S > 2.715.")
    print("16 deterministic strategies and 300 numerical isometry checks passed.")


if __name__=="__main__":
    check_state()
    check_continuum()
    check_lattice()
