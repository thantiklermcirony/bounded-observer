"""Local linearized curvature calculation. All certificates use fractions and integers."""
from fractions import Fraction as Q
from math import factorial, comb, isqrt

def decimal(l,r):
    scale=10**10
    return str(l.numerator*scale//l.denominator)+" "+str(-((-r.numerator*scale)//r.denominator))

def derivatives(x,m,n,k):
    # m boxes on [-1,1], n boxes on [-1/8,1/8].
    power=m+n-1-k
    scale=Q(4**n,(2**m)*factorial(power))
    for i in range(m+1):
        for j in range(n+1):
            shift=m+Q(n,8)-2*i-Q(j,4)
            if x+shift>0:
                yield (-1)**(i+j)*comb(m,i)*comb(n,j)*scale,shift,power

def point(x,k):
    return sum(c*(x+h)**p for c,h,p in derivatives(x,16,8,k))

def poly(x,m,n,k):
    out=[Q(0)]*(m+n-k)
    for c,h,p in derivatives(x,m,n,k):
        for j in range(p+1):
            out[j]+=c*comb(p,j)*h**(p-j)
    return out

def phase():
    # Exact time-ordered self phase of either receiver arm
    v=Q(0)
    for i in range(4):
        a=Q(i,4)
        b=Q(i+1,4)
        f=poly((a+b)/2,16,0,5)
        g=poly((a+b)/2,0,8,0)
        for j,u in enumerate(f):
            for k,w in enumerate(g):
                v+=u*w*(b**(j+k+1)-a**(j+k+1))/(j+k+1)
    return -80*v

def lnratio(x):
    # 1<=x<=2. log x = 2*atanh((x-1)/(x+1))
    assert 1<=x<=2
    y=(x-1)/(x+1)
    lo=2*sum(y**(2*j+1)/(2*j+1) for j in range(52))
    return lo,lo+2*y**105/(1-y*y)
def norm_integral():
    # I_5 = -2 integral of B^(5)(s)/s, using knots in quarter units.
    lo=hi=Q(0)
    for i in range(68):
        a,b=Q(i,4),Q(i+1,4)
        f=poly((a+b)/2,16,8,5)
        if i:
            x,y=lnratio(b/a)
            lo+=min(f[0]*x,f[0]*y)
            hi+=max(f[0]*x,f[0]*y)
        else:assert f[0]==0
        term=sum(f[j]*(b**j-a**j)/j for j in range(1,len(f)))
        lo+=term
        hi+=term
    return -2*hi,-2*lo

def atan(d,m):
    return sum(Q((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(m))
def sine(x,m):
    assert 0<x<2
    return sum((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(m))
def decay(x,m):
    assert 0<x<2
    return sum((-x)**k/factorial(k) for k in range(m))
def angle(offset,tensor,d=Q(3,2)):
    # Average over projection x of propagation direction. In each subinterval,
    # the fifth derivative of B(d+offset*x) is a polynomial.
    weights=(1,6,1) if tensor else (1,-2,1)
    mean=sum(Q(w,2*j+1) for j,w in enumerate(weights))
    if not offset:return -80*point(d,5)
    nodes=sorted({-Q(1),Q(1)}|{(Q(i,4)-d)/offset for i in range(-68,69)
                             if abs(Q(i,4)-d)<offset})
    total=Q(0)
    for l,r in zip(nodes,nodes[1:]):
        p=poly(d+offset*(l+r)/2,16,8,5)
        moments=[sum(w*(r**(j+2*k+1)-l**(j+2*k+1))/(j+2*k+1)
                     for k,w in enumerate(weights)) for j in range(len(p))]
        for j,c in enumerate(p):
            total+=c*sum(comb(j,k)*d**(j-k)*offset**k*moments[k] for k in range(j+1))
    return -40*total/mean
def compare(nlo,nhi):
    # Y contrast readout at a transverse quadrupole offset along z.
    for tensor in (True,False):
        a=angle(Q(3),tensor)
        model="tensor" if tensor else "scalar"
        print(model+" offset half-angle",decimal(a,a))
        sign=-1 if tensor else 1
        assert sign*a>0
        x=decay(nhi/2,24)*sine(sign*a,16)
        y=decay(nlo/2,25)*sine(sign*a,17)
        assert x>Q(14,100)
        l,r=(x,y) if sign==1 else (-y,-x)
        pmin,pmax=Q(1,2)+l/3,Q(1,2)+r/3
        print(model+" offset contrast probability",decimal(pmin,pmax))
        if tensor: assert pmax+Q(1,100)<Q(52,100)-Q(58,1000)
        else: assert pmin-Q(1,100)>Q(52,100)+Q(58,1000)
        eta=Q(sign,3)
        u,v=((eta**2-4*eta*z)/(6*(2+eta**2)) for z in (r,l))
        assert max(u,v)<0
        print(model+" adapted witness",decimal(min(u,v),max(u,v)))
def main():
    piL=16*atan(5,30)-4*atan(239,31)
    piH=16*atan(5,31)-4*atan(239,30)
    lo,hi=norm_integral()
    nlo,nhi=80*lo/piH,80*hi/piL
    assert nhi-nlo<Q(1,10**30) and nhi<Q(11,10)**2
    nlo=Q((nlo*10**34)//1,10**34)
    nhi=Q(-((-nhi*10**34)//1),10**34)
    theta=-80*point(Q(3,2),5)
    phi=phase()
    energy=-80*point(0,6)
    print("Outward integer brackets, multiply printed endpoints by 1e-10")
    for label,x in [("commutator half-angle",theta),("time-order phase",phi),
                    ("energy x length",energy)]:
        print(label, decimal(x,x))
    print("norm squared",decimal(nlo,nhi))
    slow,shigh=sine(theta,16),sine(theta,17)
    rlow,rhigh=decay(nhi/2,24),decay(nlo/2,25)
    qlo,qhi=(1-4*shigh*rhigh)/18,(1-4*slow*rlow)/18
    assert qhi < -Q(527,10000)
    print("partial transpose witness",decimal(qlo,qhi))
    rootlo=Q(isqrt(2*10**48),10**24)
    roothi=rootlo+Q(1,10**24)
    plow=Q(1,2)+(Q(1,3)-qhi)*3/(2+2*roothi)
    phigh=Q(1,2)+(Q(1,3)-qlo)*3/(2+2*rootlo)
    print("local comparison probability",decimal(plow,phigh))
    print("separable ceiling",decimal(rootlo/2,roothi/2))
    # Temperature condition
    upper=nhi+80*point(0,4)
    hot=(1-4*slow*decay(upper/2,30))/18
    assert hot<0
    print("thermal witness upper bound at T*length=1/2, rounded up",decimal(hot,hot).split()[1])
    # A change of sign in the delayed commutator
    print("half-angle as delay varies")
    for d in (0,Q(3,2),3,4,8,14,17,18):
        val=-80*point(d,5)
        print(d, decimal(val,val))
    assert point(3,5)<0<point(4,5) and point(17,5)==point(18,5)==0
    compare(nlo,nhi)
    assert 2*1000*Q(58,1000)**2>x
    print("1000 offset trials, threshold 0.52, absolute allowance 0.01, each tail <1/200")
    # Sinc envelope norm of a time-shift derivative, and effect on a coherent input
    assert Q(20,1)/piL < Q(11,4)**2
    assert (Q(1,2)*(1+Q(11,20))+1+Q(11,10)+Q(11,10))<4
    assert Q(11,4000)<Q(4,1000)
    threshold=Q(723,1000)
    systematic=Q(4,1000)
    gap=Q(118,10000)
    assert threshold-roothi/2-systematic>gap and plow-threshold-systematic>gap
    x=2*20000*gap**2
    assert sum(x**k/factorial(k) for k in range(25))>200
    print("20000 trials, threshold 0.723, absolute allowance 0.004, each tail <1/200")
    # Sufficient source and weak metric bounds
    assert all((Q(1,3+k)+Q(1,5-k))/(2*piL**2)<Q(1,20) for k in range(4))
    assert 36*4096<2**18
    coeff=10*2**18
    mass=36*coeff*Q(4,3)*piH*41**3
    metric=4*45*coeff*2*piH*82**2
    print("common rest mass x sqrt(G) upper",1+int(mass))
    print("max metric component (trace reversed) x length/sqrt(G) upper",1+int(metric))
    assert mass<3*10**13 and metric<21*10**12
if __name__=="__main__":
    main()
