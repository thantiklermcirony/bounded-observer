"""Exact Taylor histories at a stationary scalar curvature, with spatial curvature."""
from fractions import Fraction as Q
from math import factorial
from itertools import product
n=8
class Jet:
    def __init__(self,*cs):
        self.c=tuple(map(Q,cs))+(Q(0),)*(n+1-len(cs))
    def __add__(self,y):return Jet(*(x+z for x,z in zip(self.c,J(y).c)))
    __radd__=__add__
    def __neg__(self):return Jet(*(-x for x in self.c))
    def __sub__(self,y):return self+-J(y)
    def __rsub__(self,y):return J(y)+-self
    def __mul__(self,y):
        t=J(y).c
        return Jet(*(sum(self.c[k-l]*t[l] for l in range(k+1)) for k in range(n+1)))
    __rmul__=__mul__
    def inv(self):
        a=self.c
        b=[1/a[0]]
        for k in range(1,n+1):
            b.append(-sum(a[l]*b[k-l] for l in range(1,k+1))/a[0])
        return Jet(*b)
    def __truediv__(self,y): return self*J(y).inv()
    def __rtruediv__(self,y): return J(y)*self.inv()
    def integ(self):return Jet(0,*(y/(k+1) for k,y in enumerate(self.c[:-1])))
    def dot(self):return Jet(*(k*y for k,y in enumerate(self.c) if k>0))
    def at(self,i=0):return self.c[i]*factorial(i)
def J(y):return y if isinstance(y,Jet) else Jet(y)
def check(y,m=6):assert not any(y.c[:m+1]),y.c
def trial(h,K,d,dm,rad,b0,c0):
    # Local cubic f around initial R. Choose its constant by Friedmann at Rdot=0.
    R0=6*(d+2*(h*h+K))
    f0=2*(dm+rad)+R0-6*(h*h+K)
    def action(R):
        x=R-R0
        return f0+x+b0*x*x/2+c0*x*x*x/6,1+b0*x+c0*x*x/2,b0+c0*x
    a,H,R=Jet(1),Jet(h),Jet(R0)
    for _ in range(n):
        f,F,b=action(R)
        B=H*H+K/(a*a)
        rho=(dm+rad/a)/(a*a*a)
        rd=(rho+(F*R-f)/2-3*F*B)/(3*H*b)
        a,H,R=1+(a*H).integ(),h+(R/6-B-H*H).integ(),R0+rd.integ()
    f,F,b=action(R)
    B=H*H+K/(a*a)
    D=H.dot()-K/(a*a)
    S=(dm+4*rad/(3*a))/(a*a*a)
    rho=(dm+rad/a)/(a*a*a)
    check(R-6*(D+2*B))
    check(3*F*B-rho-(F*R-f)/2+3*H*F.dot())
    check(F.dot().dot()-H*F.dot()+2*D*F+S)
    check(rho.dot()+3*H*S)
    x=a*a*a*a
    check((x*B).dot()-x.dot()*R/12)
    assert D.at()==d and R.at(1)==F.at(1)==0
    U=F/S.at()
    s=S/S.at()
    u=U.at()
    b,c=b0/S.at(),c0/S.at()
    l=-s.at(1)
    r,j,v,w=[R.at(k) for k in range(2,6)]
    assert b*r == -2*d*u-1 and b*j == 6*h*d*u+l-h
    assert 6*h*r+2*j!=0
    if d:
        out=-((l-h)*r+j)/((6*h*r+2*j)*d)
    else:
        assert r!=0 and j==(h-l)*r
        p=3*((l-h)*h-2*H.at(1)-s.at(2))
        q=3*(3*H.at(1)*(l-h)-3*H.at(2)-s.at(3))
        assert 3*U.at(4)==3*(b*v+3*c*r*r)==p-r*u
        assert 3*(U.at(5)-h*U.at(4))==3*(b*w+10*c*r*j-h*U.at(4))==q-(j-4*h*r)*u
        # Eliminate c from the two normalized equations with b=-1/r.
        p0=p+3*v/r
        q0=q+3*(w-h*v)/r
        out=((10*j-3*h*r)*p0-3*r*q0)/(r*(7*j+9*h*r))
    assert out==u
    return r,j,out

count=hard=flat=stall=0
for xs in product([1,2],[-Q(1,4),0,Q(1,2)],[-1,0,1],[1,2],[0,1],[Q(1,3),Q(1,8)],[0,Q(1,7)]):
    h,k,d,dm,rad,b,c=map(Q,xs)
    r,j,u=trial(h,k,d,dm,rad,b,c)
    count+=1
    hard+=d==0
    flat+=k==0
    stall+=r==0
    if h==1 and k==Q(1,2) and dm==2 and rad==0 and b==Q(1,3) and c==Q(1,7):
        print('K',k,'D',d,'curvature derivatives',r,j,'recovered F/S',u)
print(count,'exact local histories,',flat,'spatially flat,',hard,'exceptional D=0,',stall,'with R second derivative zero.')
print('Metric equations, conservation, chord identity through order 6 and local inversion passed.')
