"""Odd Moyal moments for fixed spatial differences. Pure Python, exact where indicated."""
from math import prod, comb, factorial, sqrt
from fractions import Fraction as Q
from decimal import Decimal as D, getcontext
getcontext().prec=90
def dec(x):
    if isinstance(x,Q): return D(x.numerator)/D(x.denominator)
    return D(x)
def root(x,n):
    x=dec(x)
    return x.copy_sign(D(1))**(1/D(n)) * (-1 if x<0 else 1)
def moment(c,r,s):
    return sum(v**r*j**s for j,v in c.items())
def norm(c):
    divisor=2*moment(c,1,1)
    return {j:v/divisor for j,v in c.items()}
def sine(x):
    y=x
    orig_sq=x*x
    for j in range(1,32):
        x *= -orig_sq/((2*j)*(2*j+1))
        y += x
    return y

def sq_jets(q,k,w):
    # Derivatives in q and one gradient component k, with other gradients frozen.
    A,B=sqrt(1+q*q),sqrt(1+2*w)
    f=[A,q/A,A**-3,-3*q/A**5]
    g=[B,k/B,(1-k*k/B**2)/B,-3*k*(1-k*k/B**2)/B**3]
    return f,g
def edge(q,k,w):
    f,g=sq_jets(q,k,w)
    return sum(comb(3,n)*f[n]*g[3-n]*f[3-n]*g[n] for n in range(4))
def Vovera(q,w):
    # Extract the cubic coefficient directly from the two orientations.
    p,t=.3*sqrt(2*w),.8*sqrt(2*w)
    a=q*sqrt((1+2*w)/(1+q*q))
    return (edge(q,p,w)/(2*p)-edge(q,t,w)/(2*t))/((p*p-t*t)*a)

print("Equal-load angular diagnostic from direct third derivatives")
for q in (.4,.75,1.,1.5,2.):
    w=q*q/2
    def c(u):return Vovera(sqrt(u),u/2)
    u=q*q
    step=1.e-4
    curl=2*(c(u-2*step)-8*c(u-step)+8*c(u+step)-c(u+2*step))/(12*step)
    assert abs(curl-96/(1+u)**5)<1.e-8 and abs(c(u)+12/(1+u)**4)<1.e-11
    print("q %.2f   V/a % .7f   Gamma %.7f"%(q,c(u),curl))
assert abs(edge(1,1,.5)-1.5)<1.e-12
js=range(1,6)
w={j:Q(1,j*prod(j*j-i*i for i in js if i!=j)) for j in js}
assert [moment(w,1,s) for s in range(1,10,2)]==[0,0,0,0,1]
# The unnormalized derivative is separated from zero using rational cube bounds.
floors={j:int(abs(root(v,3))*10**6) for j,v in w.items()}
for j,v in w.items():
    f=floors[j]
    assert Q(f,10**6)**3<abs(v)<Q(f+1,10**6)**3
assert sum(j*(floors[j] if v>0 else -floors[j]-1) for j,v in w.items())>30000
c=norm({j:root(v,3) for j,v in w.items()})
assert all(abs(moment(c,3,s))<D('1e-75') for s in range(1,8,2))
print("five-radius weights",*[format(t,'.10f') for t in c.values()])
print("moments at r=3, s=1,3,5,7 exactly zero before normalization")
print("r=5, s=1 moment %.10f"%moment(c,5,1))
assert abs(moment(c,5,1))>D('.01')
five=c
js=range(1,7)
w={j:Q(1,j*prod(j*j-i*i for i in js if i!=j)) for j in js}
assert [moment(w,1,s) for s in range(1,12,2)]==[0,0,0,0,0,1]
# The unnormalized derivative is separated from zero using rational cube bounds.
floors={j:int(abs(root(v,3))*10**6) for j,v in w.items()}
for j,v in w.items():
    f=floors[j]
    assert Q(f,10**6)**3<abs(v)<Q(f+1,10**6)**3
assert sum(j*(floors[j] if v>0 else -floors[j]-1) for j,v in w.items()) > 0
c=norm({j:root(v,3) for j,v in w.items()})
assert all(abs(moment(c,3,s))<D('1e-75') for s in range(1,10,2))
print("six-radius weights",*[format(t,'.10f') for t in c.values()])
print("moments at r=3, s=1,3,5,7,9 exactly zero before normalization")
print("constant q=k=1, cos/sin smears, cubic bracket per volume (hbar^2 coefficient)")
for den in (8,16,32,64,128,256):
    a=D(1)/den
    def residual(z):
        return -sum(v**3*sine(j*a) for j,v in z.items())/a**9/16
    t=residual(c)
    print("a=1/%3d   central % .6e    five-radius % .6e    six-radius % .6e    scaled by 1/a^2 % .8f"%
          (den,residual({1:D('.5')}),residual(five),t,t/a**2))
assert abs(t/a**2-moment(c,3,11)/16/factorial(11))<D('1e-6')

def combined(pairs):
    weights={1:D(1)}
    primes=(2,3,5,7,11,13,17,19,23,29,31,37,41,43)
    for (r,s),p in zip(pairs,primes,strict=False):
        if r==s:
            part={1:D(1),p:D(1)/p,p*p:-root(2,r)/(p*p)}
        else:
            part={1:D(1),p:-root(D(1)/p**s,r)}
        assert abs(moment(part,r,s))<D("1e-75")
        assert abs(moment(part,1,1))>D("1e-5")
        old=weights
        weights={i*j:x*y for i,x in old.items() for j,y in part.items()}
        assert len(weights)==len(old)*len(part)
    return norm(weights)
pairs=[(2*m+1,s) for m in (1,2) for s in range(1,8*m+2,2)]
z=combined(pairs)
assert abs(moment(z,1,1)-D('.5'))<D('1e-70')
for r,s in pairs:
    assert abs(moment(z,r,s)) < D('1e-75') * sum(abs(v)**r*j**s for j,v in z.items())
print("formal hbar^4 stencil",len(z),"positive radii, maximum radius",max(z))
print("14 normalized moment residuals below 1e-75 relative to absolute sums")
# sqrt(1+(1+t)^2)/sqrt(2), exact Taylor recursion
g=[Q(1)]
for n in range(1,32):
    g.append(({1:Q(1),2:Q(1,2)}.get(n,Q(0))-sum(g[j]*g[n-j] for j in range(1,n)))/2)
d=[factorial(i)*v for i,v in enumerate(g)]
for r in range(3,32,2):
    L=4*sum(comb(r,i)*(d[i]*d[r-i])**2 for i in range(r+1))
    if r<=7: print("square-root link r =",r,"exact",L)
    assert L>0
print("fixed-load nonzero odd link coefficients checked through r=31")
