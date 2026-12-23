"""Interval proof for two finite spherical sources. Requires python-flint 0.9.0.
The polynomial residual and omitted-shell bounds are explained in README.md.
"""
from math import factorial, comb
import sys
fine = '--fine' in sys.argv[1:]
from flint import arb as R, acb as C, arb_series, arb_poly, acb_poly, ctx
if not __debug__:
    raise RuntimeError("Keep assertions enabled")
ctx.prec=144
D=52 if fine else 40
ctx.cap=D+1
N=120 if fine else 40
pi=R.pi()
def scale(z):
    return (2*((R(1+3*z)/2).exp()/2).lambertw()).root(3)

b1,b2,b3=map(scale,(1,2,3))
c0=b1**2*(2/(b1**3+2)).sqrt()
assert 1<c0<2
assert R(132)/100<b1<b2<b3<R(185)/100


def mesh(n):
    # Each step reparametrizes b=b_left+r*s for 0<=s<=1.
    out=[]
    sound=R(0)
    for j,(lo,hi) in enumerate([(b1,b2),(b2,b3)]):
        r=(hi-lo)/n
        assert r<R(9)/1000
        for i in range(n):
            l=lo+r*i
            sound+=r*l*(2/(l**3+2)**3).sqrt()
            b=arb_poly([l,r])
            A=b*(b**3+2)
            B=(b**3+2)**2
            H=-2*r*b**3
            bs=arb_series([l,r])
            z=(bs**3-1)/3+2*bs.log()
            u=2*(z-(j+1))-1
            W=r*bs**3*u*(1-u**2)**3/(12*(bs**3+2))
            out.append((r,A,B,H,arb_poly(W.coeffs())))
    assert sound < R(1)/10
    return out


def l1(p):
    return sum(abs(a) for a in p.coeffs())

grid=mesh(32)
def node(k,verbose=False):
    g=C(1)
    p=C(0,-c0)
    total=[C(0),C(0)]
    residual=R(0)
    weight_err=R(0)
    for i,(r,A,B,H,W) in enumerate(grid):
        a,b,h=A.coeffs(),B.coeffs(),H.coeffs()
        G=[g]
        P=[p]
        for n in range(D):
            num=r*k*P[n]-sum(a[j]*(n+1-j)*G[n+1-j] for j in range(1,min(4,n)+1))
            den=sum(k*h[j]*G[n-j] for j in range(min(3,n)+1))
            den-=sum(b[j]*(n+1-j)*P[n+1-j] for j in range(1,min(6,n)+1))
            G.append((num/((n+1)*a[0])).mid())
            P.append((den/((n+1)*b[0])).mid())
        G,P=acb_poly(G),acb_poly(P)
        g,p=G(1),P(1)
        residual+=l1(G.derivative()*A-P*(r*k))+l1(P.derivative()*B-k*G*H)
        total[i//32]+=(G*W).integral()(1)
        weight_err+=l1(G)*R(10)**-30
    err=residual/500+weight_err
    if verbose:
        print('k',k,'defect',residual,'error',err,total)
    assert err<R(1)/10**13
    return [x+C(R(0,err),R(0,err)) for x in total]


def interpolate(k,samples):
    t=k/10
    j=int(float(t))
    assert j<t<j+1
    # 40 consecutive nodes in units of 10.
    indices=range(j-19,j+21)
    prod=R(1)
    for m in indices:
        prod*=t-m
    err=R(2)/500/comb(40,20)
    y=[C(R(0,err),R(0,err)) for _ in range(2)]
    for r,m in enumerate(indices):
        weight=prod/((t-m)*((-1)**(39-r)*factorial(r)*factorial(39-r)))
        for i in (0,1):
            # real/imaginary time components have even/odd sign in k.
            z=samples[abs(m)][i]
            y[i]+=weight*(z if m>=0 else z.conjugate())
    return y


def shells():
    counts=[0]*(N*N+1)
    signed=counts.copy()
    for i in range(-N,N+1):
        for j in range(-N,N+1):
            if i*i+j*j>N*N: continue
            for l in range(-N,N+1):
                n=i*i+j*j+l*l
                if n>N*N:continue
                counts[n]+=1
                signed[n]+=(1,0,-1,0)[i%4]
    assert counts[0]==signed[0]==1
    print('Signed lattice vectors excluding origin',sum(counts)-1)
    return [(n,c,signed[n]) for n,c in enumerate(counts) if n and c]


def spectrum(k):
    w=k/50
    order=R(15)/2
    return (order+1).gamma()*w.bessel_j(order)*(2/w)**order


def parseval(balanced=False):
    radial=R(1024)/45045
    lap=[(-1)**j*comb(6,j)*2*j*(2*j+1) for j in range(1,7)]
    if balanced:
        lap=[a*(2*j-2)*(2*j-1) for j,a in enumerate(lap,1) if j>=2]
    I=sum(R(a*b)/(2*i+2*j+3) for i,a in enumerate(lap) for j,b in enumerate(lap))
    return 10**3*50**4*I/(4*pi*radial**2)


def certify():
    samples=[node(j*10) for j in range(398 if fine else 147)]
    ga,gb,d=R(0),R(0),R(0)
    left=parseval()
    if fine:
        tl=parseval(True)
        tg,td=R(0),R(0)
    for n,c,sign in shells():
        k=10*pi*R(n).sqrt()
        S=spectrum(k)
        B,A=interpolate(k,samples)
        left-=c*k**4*S**2
        mass=k**3*S**2/c0
        ga+=2*c*mass*abs(A)**2
        gb+=2*c*mass*abs(B)**2
        d+=4*sign*mass*(A.conjugate()*B).imag
        if fine:
            u=(k/50)**2
            tl-=c*k**4*(u*S)**2
            tg+=2*c*mass*u**2*abs(A)**2
            td+=4*sign*mass*u*(A.conjugate()*B).imag
    assert left>0
    tail=4*left/(10*pi*N)/500**2
    print('Uncounted fourth moment',left.str(10))
    print('Uniform remainder',tail.str(9))
    print('Finite sums',ga.str(12),gb.str(12),d.str(12))
    ga+=R(tail/4,tail/4)
    gb+=R(tail/4,tail/4)
    d+=R(0,tail)
    assert 34299<ga<34301 and 9392<gb<9394 and -615<d<-614
    if fine:
        assert R('614.567529') < -d < R('614.567539')
        e=(d/R('614.5675')+1)*pi/2
        assert -R(1)/10**7 < e < -R(7)/10**8
        print('Calibration error in radians',e.str(12), 'strictly between -1e-7 and -7e-8')
        assert R(1)-ga/(2*6000**2)-2*R('.002')**2-10**9*e**2/4-R('2e-7')>R('.999512')
        print('At most one billion readers, joint success above 0.999512.')
        assert tl>0
        tt=4*tl/(10*pi*N)/500**2
        dt=(tt*tail).sqrt()
        print('Balanced design fourth moment left',tl.str(11))
        print('Tails, new receiver cost and transfer',(tt/2).str(10),dt.str(10))
        print('Balanced finite sums',tg.str(12),td.str(12))
        tg+=R(tt/4,tt/4)
        td+=R(0,dt)
        assert 37961000<tg<37962000 and R('13369.53') < -td < R('13369.60')
        angle=td*R('23.5')/200000
        assert abs(angle+pi/2)<R('0.00014')
        correct=(1-(-tg/200000**2).exp()*angle.sin())/2
        assert correct>R('.999525')
        print('Balanced nominal ideal success',correct.str(10))
    a,b=R(1)/6000,R(46)/3
    angle=d*a*b
    V=(-ga*a*a).exp()
    tv=-V*angle.sin()
    success=(1+tv)/2
    print('Phase, visibility, TV, success',angle.str(10),V.str(10),tv.str(10),success.str(10))
    print('Would-be coherent sender cost',(gb*b*b).str(12))
    assert success>R(99952)/100000
    print('All interval checks passed.')


if __name__=='__main__':
    certify()
