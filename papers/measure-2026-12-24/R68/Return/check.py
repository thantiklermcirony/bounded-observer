"""Validated compactification of the entire future of two classical streams.
No trajectory samples or late-time extrapolations are required.
"""
from flint import arb as A, arb_series as Series, ctx
ctx.prec = 192
ctx.cap = 17
one = A(1)
E0 = A(2).sqrt()+A(5).sqrt()
m = 3/E0
assert (3*m).sqrt() > A('1.56')
assert 9/(E0*(3*m).sqrt()) < A('1.6')
assert 6*A('1.6')/(3*m).sqrt() < 7

# Independent variable x = 1 - V^(-1/6), states z=log(a/b), S=V*(A-B).
def rhs(x, z, S):
    u = 1-x
    b = (-4*z/3).exp()
    l = (u*u)**2*b
    f, g = (1+l).sqrt(), (4+l).sqrt()
    w = (3*(f+g)/E0 + S*S*(u*u)**3).sqrt()
    return 6*S*u*u/w, 6*b*(1/f+1/g)/E0/w

def coefficients(x,z,S,n):
    Z, H = [z],[S]
    for j in range(1,n+1):
        v,r = rhs(Series([x,1],j),Series(Z,j),Series(H,j))
        Z.append(v[j-1]/j)
        H.append(r[j-1]/j)
    return Z,H

def step(h,xi,zi,si,n):
    zpoly,spoly=coefficients(xi,zi,si,n-1)
    # Monotone global derivative bounds enclose every possible intermediate state.
    u=one.union(A(0))*h
    Z,S=coefficients(xi+u,zi+7*u,si+2*u,n)
    def advance(p,tail):
        val=tail
        for c in reversed(p):
            val=c+h*val
        return val
    return advance(zpoly,Z[n]),advance(spoly,S[n])

def solve(count,n):
    h=one/count
    z,s=A(0),A(0)
    for i in range(count):
        z,s=step(h,h*i,z,s,n)
        if i+1==count//2:
            print("V=64  a/b",z.exp().str(14),"distance",(s*E0).str(14))
    return z,s

print("Arb Taylor enclosure, whole compact interval. 192 bits.")
z,s=solve(128,14)
Z,S=solve(64,12)
assert s.overlaps(S) and z.overlaps(Z)
R=E0*s
print("Final a/b",z.exp().str(18),"scaled shear",s.str(18))
print("Return distance",R.str(18),"critical density parameter",(R*R).str(18))
assert (R*R).rad()<A('1e-13')
kappa=9*(-4*z/3).exp()/(3*m).sqrt()
lead=2*kappa**3/(R*(3*m).sqrt())
print("Last-distance slope",kappa.str(16),"cubic coefficient",lead.str(16))
# Independent floating diagnostic using log(1+sqrt(rho_0)*t) as time.
from scipy.integrate import solve_ivp
from math import exp, hypot, sqrt
def late(d):
    def ode(t,y):
        a,b,H,J,D=y
        q=exp(-a)
        f,g=hypot(1,q),hypot(2,q)
        n=exp(2*t-a-2*b)/float(E0)
        rho,p=n*(f+g),n*q*q*(1/f+1/g)
        return H,J,H*(1-H-2*J)+(rho+p)/2,J*(1-H-2*J)+(rho-p)/2,exp(t-2*a)*(1/f+1/g)
    def end(t,y):return y[4]-d
    end.terminal=True
    y0=[0.,0.,1/sqrt(3),1/sqrt(3),0.]
    ans=solve_ivp(ode,(0.,55.),y0,rtol=1e-13,atol=1e-14,method="DOP853",events=end,max_step=.15)
    assert ans.success and ans.status==1
    return (exp(ans.t[-1])-1)/d
for eps in (.1,.01,.001,.0001):
    t=late(float(R)-eps)
    value=t*eps**3
    assert abs(value/float(lead)-1)<eps
    print("gap %.4g  reunion T/L %.7g  product %.7g"%(eps,t,value))
for delta in [E0/2**14,A(1),A(4),A(9),A(16),A(36)]:
    reach=R/delta.sqrt()
    n=int(float(reach))
    assert n<reach<n+1
    print("delta %.9g  limit in turns %.10f  finite returns if transparent %d"%(float(delta),float(reach),n))
# A second synchronized stream pair with the same rest masses and different p
# can carry stress without the same displacement of either individual pair.
v=lambda q:q*(1/(1+q*q).sqrt()+1/(4+q*q).sqrt())
q=one/2
assert v(q)<v(one) and q*v(q)>0
print("Added pair, p/m=1/2. At launch, extra shear rate / primary",(q*v(q)/v(one)).str(10))
