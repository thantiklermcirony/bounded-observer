"""Exact arithmetic for the reflected equations of state, clock tails and observer spin."""
from fractions import Fraction as R
from math import comb,isqrt
import sympy as sy

P0=2**40
delta=2**20
A=4
s=R(182012220447,10**18)
x=sy.symbols('x')
q=x**3*(1-x)**3*(2*x-1) # x = a-1
assert sy.expand(q+q.subs(x,1-x))==0

def bernstein_min(expr):
    poly=sy.Poly(expr,x)
    n=poly.degree()
    v=[R(t) for t in reversed(poly.all_coeffs())]
    b=[sum(v[i]*R(comb(j,i),comb(n,i)) for i in range(j+1)) for j in range(n+1)]
    pieces=[b]
    for _ in range(4):
        new=[]
        for b in pieces:
            triangle=[b]
            for j in range(n):
                c=triangle[-1]
                triangle.append([(y+z)/2 for y,z in zip(c,c[1:])])
            new.extend(([c[0] for c in triangle],[c[-1] for c in reversed(triangle)]))
        pieces=new
    return min(min(b) for b in pieces)

mins=[]
for k in (-R(401,100),R(401,100)):
    M=1+k*q
    a=1+x
    J=4*M-a*sy.diff(M,x)
    pressure=M-a*sy.diff(M,x)
    B=J-a*sy.diff(J,x)
    mins.append([bernstein_min(e) for e in (M,pressure,3*M-pressure,J,B,3*J-B)])
mins=list(map(min,*mins))
assert min(mins)>0
print('Bernstein floors in 1/1000 units for M, 3p, 3(rho-p), J, B, 3J-B')
print([int(t*1000) for t in mins])

def moment(n,edge=R(1)):
    # integral of q^n from 0 to edge
    return sum(R(int(v),i+1)*edge**(i+1) for i,v in enumerate(reversed(sy.Poly(q**n,x).all_coeffs())))
assert moment(2)==R(1,180180)
def choose(z,n):
    val=R(1)
    for i in range(n):val*=R(z-i,i+1)
    return val
def sqrt_interval(u):
    den=10**30
    k=isqrt(u.numerator*den**2//u.denominator)
    return R(k,den),R(k+1,den)
def atan_interval(b):
    terms=[R((-1)**i,(2*i+1)*b**(2*i+1)) for i in range(20)]
    return sum(terms),sum(terms[:-1])
u,v=atan_interval(5)
r,t=atan_interval(239)
pi0,pi1=16*u-4*t,16*v-4*r
assert 3<pi0<pi1<R(22,7)
tc=[]
for k in (4,-4):
    y=sum(choose(R(-1,2),n)*R(k,2)**n*moment(n,R(1,2)) for n in range(13))
    l,h=sqrt_interval(R(1,2))
    err=R(1,32)**13*R(32,31)
    tc.append((R(1,25)+l*y-err,R(1,25)+h*y+err))
assert tc[0][0]>R(39424,100000) and tc[1][1]<R(39287,100000)
print('Midpoint centers, + then - (rounded)',*[f'{float(l):.11f}' for l,h in tc])
v=(pi1/(2*delta))**2+(R(delta,2*P0))**2
tail=v/R(5,10000)**2
p=R(9801,10000)
dist=p*(1-2*tail)
vis=2*sqrt_interval(v)[1]/R(68,100000)
assert dist>R(98007,100000) and vis<R(47,10000)
print('Tail < %.10f   receiver gap > %.9f   visibility < %.9f'%(float(tail),float(dist),float(vis)))

# D at either band edge. Use the whole interval, so every odd term vanishes.
mom=[moment(2*n) for n in range(1,11)]
def angle(r):
    assert (4+s)/(64*r)<R(1,25)
    y=2*P0*sum(choose(R(1,2),2*n)*((4-s)**(2*n)-(4+s)**(2*n))*m/r**(2*n)
               for n,m in enumerate(mom,1))
    l,h=sqrt_interval(r)
    err=8*P0*R(1,25)**21*R(25,24)
    assert y>0
    return l*y-err,h*y+err
lo=angle(2+R(delta,P0))[0]
hi=angle(2-R(delta,P0))[1]
err=max(pi1/2-lo,hi-pi0/2)
assert err<R(12,10**7)
print('Full-band D enclosure (endpoints rounded) %.12f .. %.12f'%(float(lo),float(hi)))
print('Angle error < %.10g   retained-bit error < %.10g'%(float(err),float(err**2/4)))
assert err**2/4<R(36,10**14)
print('Maximum relative load change < %.10g'%float(s/64))

# Many separate spins, same nonlinear generator. Spectator signs are averaged for
# each marginal, then use a union bound. No independence of final answers.
N=50000
L=R(43,100)
assert 4+N*s<R(401,100)
assert 2-R(delta,P0)-R(401,6400)>R(19,10)
assert (P0*s/180180)**2<L**2*R(19,10)**3
one=(R(12,10**7)**2+L**2*(N-1)*s**2)/2
assert one<R(155,10**12) and N*one<R(78,10**7)
print('Registers',N,'   one error < %.10g   any error < %.10g'%(float(one),float(one*N)))
print('Total increment / P0 < %.10g'%float(N*s/64))