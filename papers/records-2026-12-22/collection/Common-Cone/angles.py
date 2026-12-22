"""A synthetic test of Prediction.md. Standard library, exact arithmetic."""
from fractions import Fraction as Q
from itertools import product
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mul(c,x):return tuple(c*t for t in x)
def plus(x,y):return tuple(t+u for t,u in zip(x,y))
def cross(x,y):return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))
zero=(0,0,0)
unit=(1,0,0)
def apparatus(L,extra=0):
    def H(a=zero,b=zero,p=0,q=0,D=zero,B=zero):
        u,v=L
        w=cross(a,b)
        F=plus(mul(-v,D),mul(u,B))
        P=p+dot(F,b)
        Q2=q-dot(F,a)
        Dp=plus(D,mul(u,w))
        Bp=plus(B,mul(v,w))
        return (P*P+Q2*Q2+dot(a,a)+dot(b,b)+dot(Dp,Dp)+dot(Bp,Bp))*Q(1,2)+extra*dot(w,w)
    return H
def calibrate(H,h):
    def measure(g):
        return sum(i*j*k*H(p=i*h,b=mul(j*h,unit),**{g:mul(k*h,unit)})
                   for i,j,k in product((-1,1),repeat=3))/(8*h**3)
    return tuple(measure(g) for g in ("D","B"))
def compare(H,r,a,b):
    measured=H(a,b)-H(a)-H(b=b)+H()
    predicted=Q(1,2)*dot(r,r)*(dot(a,a)*dot(b,b)-dot(a,b)**2)
    return measured,predicted
L=(Q(4,5),Q(-3,5))
H=apparatus(L)
fake=apparatus(L,Q(1,7))
r=calibrate(H,Q(1,4))
assert r==(Q(3,5),Q(4,5))==calibrate(H,Q(1,32))==calibrate(fake,Q(1,32))
print("Cubic calibration",*r,"for both models.")
tests=rejected=0
for c,s in ((1,0),(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13)),(0,1),(-1,0)):
    f=(c,s,0)
    for a,b in product((2,Q(-3,2),Q(1,7)),(1,Q(-1,4))):
        x,y=mul(a,unit),mul(b,f)
        m,p=compare(H,r,x,y)
        assert m==p
        u,_=compare(fake,r,x,y)
        assert (u!=p)==bool(s)
        if a==2 and b==1:
            print("cosine",str(c).rjust(4),"measured",m,"predicted",p,"control",u)
        tests+=1
        rejected+=int(u!=p)
print(tests,"exact matches.",rejected,"nonparallel loads reject the extra quartic.")
for S in (Q(1,2),Q(1),Q(2)):
    def F(t):return H((S+t,0,0),(0,S-t,0))
    # Fourth-order centered difference is exact for a quartic.
    curvature=(-F(2)+16*F(1)-30*F(0)+16*F(-1)-F(-2))/24
    assert curvature==1-S**2
    print("Opposite-amplitude curvature at",S,"=",curvature)
