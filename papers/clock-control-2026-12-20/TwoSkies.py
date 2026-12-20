"""Flat dust jets in metric f(R). Exact formal redshift coefficients to degree 7."""
from fractions import Fraction as F

N=7
class Poly:
    def __init__(self,*cs):
        self.c=list(map(F,cs))+[F(0)]*(N+1-len(cs))
    def __add__(self,other):
        return Poly(*(x+y for x,y in zip(self.c,P(other).c)))
    __radd__=__add__
    def __neg__(self):
        return Poly(*[-x for x in self.c])
    def __sub__(self,y):return self+-P(y)
    def __rsub__(self,y):return P(y)+-self
    def __mul__(self,o):
        b=P(o).c
        return Poly(*(sum(self.c[i]*b[k-i] for i in range(k+1)) for k in range(N+1)))
    __rmul__=__mul__
    def inv(self):
        a=self.c
        b=[1/a[0]]
        for i in range(1,N+1):
            b.append(-sum(b[i-j]*a[j] for j in range(1,i+1))/a[0])
        return Poly(*b)
    def __truediv__(self,o):return self*P(o).inv()
    def diff(self):return Poly(*(i*c for i,c in enumerate(self.c) if i))
    def integ(self):return Poly(0,*[c/i for i,c in enumerate(self.c[:-1],1)])
def P(x):return x if isinstance(x,Poly) else Poly(x)
def assertzero(p,n=N):
    assert not any(p.c[:n]),p.c
z=Poly(0,1)
w=1+z
def dot(p):return -w*H*p.diff()
def summary(s):
    print(' '.join(str(x) for x in s.c))

alpha=F(1,486)
for rho0 in (3,2):
    rho=rho0*w*w*w
    H=Poly(1)
    R=Poly(9)
    for i in range(N):
        f=R+alpha*R*R*R
        D=1+3*alpha*R*R
        B=6*alpha*R
        V=(rho+(D*R-f)/2-3*D*H*H)/(3*H*B)
        Q=R/6-2*H*H
        H,R=1+(-Q/(w*H)).integ(),9+(-V/(w*H)).integ()
    D=1+3*alpha*R*R
    f=R+alpha*R*R*R
    assertzero(R-6*dot(H)-12*H*H)
    assertzero(dot(rho)+3*H*rho)
    assertzero(3*D*H*H-rho-(R*D-f)/2+3*H*dot(D))
    assertzero(-2*D*dot(H)-rho-dot(dot(D))+H*dot(D),N-1)
    assertzero(R*D-2*f-3*dot(dot(D))-9*H*dot(D)+rho,N-1)
    distance=w*H.inv().integ()
    jerk=(1+3*dot(H)/(H*H)+dot(dot(H))/(H*H*H)).c[0]
    assert jerk==F(rho0,2) and distance.c[3]==-F(1,8)-jerk/6
    print('Density',rho0,'H',H.c[0],'Hdot',dot(H).c[0],'R',R.c[0],
          'Rdot',dot(R).c[0],'jerk',jerk)
    print('H by redshift:',end=' ')
    summary(H)
    print('Luminosity distance:',end=' ')
    summary(distance)
    if rho0==3:
        first=distance
        drift_a=w-H
    else:
        assert (drift_a-(w-H)).c[:3]==[0,0,F(-1,4)]
        assert (first-distance).c[:4]==[0,0,0,F(-1,12)]
print('Constraint and evolution equations agree through order 5 or higher.')
# Enclose the actual histories on 0 <= z <= 1/100, without truncating a series.
W, Emax = F(101,100), F(51,50)
lo, hi = F(89,10), F(91,10)
def bounds(rho0):
    nlo = 3*(1+lo**2/162)-rho0*W**3-hi**3/486
    nhi = 3*(1+hi**2/162)*Emax-rho0-lo**3/486
    vals=[n/d for n in (nlo,nhi) for d in (lo/27,W*Emax*hi/27)]
    return min(vals), max(vals)
alo,ahi=bounds(3)
blo,bhi=bounds(2)
assert 4-hi/3>0 and 4*Emax-lo/3 < 2
assert min(alo,blo)>-10 and max(ahi,bhi)<10
assert blo-ahi>F(8,5) and bhi-alo<5
assert W**2>Emax
# Integrate (delta E / w^4)' = (R_B-R_A)/(3 w^5), then divide by H_A + H_B.
m, M=F(8,5)/(12*W**6),5*W**4/12
assert m>F(1,8) and M<F(1,2)
print('For 0 < z <= 1/100 the normalized drift B minus A lies strictly between z^2/8 and z^2/2.')
print('Illustrative cosmologies only. No measurement or forecast of instrumental sensitivity.')
