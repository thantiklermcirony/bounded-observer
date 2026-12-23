"""R64. Rigorous moment and calibration enclosures using python-flint 0.9.0."""
from flint import arb as B, arb_series as S, ctx
from math import comb, factorial
ctx.prec=208
order=18
ctx.cap=order+2
L=B(1)/16
a=B(1)/32
def series(v,t):
    V=S([v,1],order+1)
    s=V-1
    F=(1-s)**3
    rho=1/(3*V**3*(1-L+L*F)).sqrt()
    tau=t+rho.integral()
    h=s**4*F*(1-s)
    b=3*V*F*s**2/2
    g=(V.log()*4/3).exp()*tau**2
    vals=[rho,h*b*rho,s*h*b*rho,h*g*rho]
    term=g*rho
    for n in range(1,6):
        term=term*h
        y=term
        for j in range(n+1):
            vals.append(y)
            y=y*s
    assert min(f.prec for f in vals)>=order
    return vals

def integrate(N):
    vals=[B(0)]*24
    step=B(1)/N
    cover=B(0).union(step)
    for i in range(N):
        v=1+i*step
        base=series(v,vals[0])
        # tau_V is positive and below one
        box=series(v+cover,vals[0]+cover)
        assert len(base)==len(vals)
        for j,(f,b) in enumerate(zip(base,box)):
            c=b[order-1]/order
            for k in reversed(range(order-1)):
                c=f[k]/(k+1)+step*c
            vals[j]+=step*c
    return vals

raw=integrate(128)
T,d0,d1,m=raw[:4]
c=d1/d0
assert d0>0 and 0<c<1 and 0<m<B('0.0000414') and T<B('.35')
mom=[B(0)]
i=4
for n in range(1,6):
    mom.append(sum(comb(n,j)*(-c)**(n-j)*raw[i+j] for j in range(n+1)))
    i+=n+1
assert i==len(raw)
R=mom[1]
assert B('4.20034e-6')<R<B('4.20035e-6')
# |z| <= h <= 1/256, integral of g |z| <= m
r=B(1)/16
der=2*r*(2*r/256).exp()*m/256
assert der<B('2.1e-8') and R>der
def G(x):
    assert abs(x)<r
    result=sum((-2*x)**n*mom[n]/(2*factorial(n)) for n in range(1,6))
    tail=(2*r)**6*(2*r/256).exp()*m/(2*factorial(6)*256**5)
    return result+B(0,tail)
def mismatch(t):
    return G(-a)+G(a+t)-2*G(-t)
lo,hi=B(0),a/2
assert mismatch(lo)>0 and mismatch(hi)<0
for _ in range(41):
    mid=(lo+hi)/2
    test=mismatch(mid)
    if test>0: lo=mid
    elif test<0: hi=mid
    else: break
theta=lo.union(hi)
gap=G(-a)-G(-theta)
eta=3*gap/(2*B.pi())
assert theta.rad()<B('1e-12') and gap>0
for label,x in [('bias center',c),('signed response R',R),('root adjustment',theta),
                ('phase spacing',gap),('h / epsilon^4',eta),('epsilon^4 / h',1/eta)]:
    print(label,x.str(13))
assert mismatch(theta).contains(0)
for j,x in [(-1,a+theta),(0,-theta),(1,-a)]:
    err=(G(x)-G(-theta))/eta-2*B.pi()*j/3
    assert abs(err)<B('1e-10')
    print(f'{j:+d}  calibrated leading phase enclosed within 1e-10 radian')
print('These are limiting phases. No finite-h quantum fidelity inferred.')
