"""Analytic mean, azimuthal moments and angular-power split. Arb enclosures."""
from flint import arb,arb_series,ctx
ctx.prec=180
ctx.cap=19
N=16
A=[(6,8),(7,8),(7,9)]
B=[(7,7),(6,9),(8,8)]
def integrate(f,l,h,n=24):
    # Taylor polynomial through order N-1, order N coefficient over the full panel.
    out=arb(0);r=(h-l)/(2*n)
    for i in range(n):
        c=l+(2*i+1)*r
        T=f(arb_series([c,1],N+1))
        R=f(arb_series([c+arb(0,1)*r,1],N+1))
        # Even N: integral of the remainder is in the interval coefficient
        # times the integral of (t-c)^N, without a sign ambiguity.
        out+=2*r*(sum(T[j]*r**j/(j+1) for j in range(0,N,2))+R[N]*r**N/(N+1))
    assert out.is_finite()
    return out
def compute(i,j):
    x=arb(i)/25;y=arb(j)/25;m=arb(1)/4
    U=(1-m*m)/2; S=x+y; z=1-S; q=(z*z-m*m).sqrt()
    t=S-U; a=(x*S-t)/q; c=q-a; area=t*(2*x*y-t)
    L=lambda v:v*(2*v).log()
    K=(1+m*m)/2-2*(z*z-m*m/2)*(z/m).acosh()/q+2*(L(t)+L(U-y)+L(U-x)-L(x)-L(y)-(2*U-S)*m.log())
    roots=[-arb(1),a/x,c/y,arb(1)]
    if c/y<a/x: roots[1:3]=[c/y,a/x]
    if i==j: roots.pop(2)
    assert all(l<h for l,h in zip(roots,roots[1:]))
    I=J=arb(0)
    for l,h in zip(roots,roots[1:]):
        signs=[1 if o*(l+h)/2>p else -1 for o,p in [(x,a),(y,c)]]
        def phi(r):
            d=z+q*r
            g=1-d
            C=(1-m*m/d)**2/2
            k=2*area*(1-r*r)/(d*g)
            de=[(o-p*r,side*(o*r-p)) for side,(o,p) in zip(signs,[(x,a),(y,c)])]
            T=sum(1/(f+b) for f,b in de)
            W=sum((arb(3)/2+(f+2*b)/g)/(f+b)**2 for f,b in de)
            return C-k*T,C*C-2*C*k*T+k*k*W
        I+=integrate(lambda r:phi(r)[0],l,h)/2
        J+=integrate(lambda r:phi(r)[1],l,h)/2
    assert I.contains(K)
    def part(ell):
        P=(lambda r:(3*r*r-1)/2) if ell==2 else (lambda r:(5*r*r*r-3*r)/2)
        v=m**4/2*integrate(lambda r:P(r)/(z-q*r)**3,arb(-1),arb(1),72)
        return 2*(2*ell+1)*(x*x+y*y+v*v+2*(x*y*P(1-t/(x*y))+x*v*P(-a/x)+y*v*P(-c/y)))/((ell-1)*ell*(ell+1)*(ell+2))
    return K,I,J,part(2),part(3)
def mean(L):
    results=[compute(i,j) for i,j in L]
    return [sum(column)/3 for column in zip(*results)]
alpha,beta=mean(A),mean(B)
for X in (alpha,beta):
    print('mean, integrated mean, fourth, quadrupole, octupole')
    print(*[x.str(14) for x in X],sep='\n')
    assert max(float(v.rad()) for v in X)<1e-10
assert alpha[0].overlaps(beta[0]) and alpha[2]>beta[2] and alpha[3]<beta[3] and alpha[4]>beta[4]
print('A-B fourth', (alpha[2]-beta[2]).str(12))
print('PASS angular enclosures and common mean')
