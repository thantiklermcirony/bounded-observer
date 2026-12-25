"""One analytic slice, three marks. Exact rational arithmetic and uniform bounds."""
from fractions import Fraction as F
from math import prod

assert __debug__
def add(*ps):
    return [sum((p[i] if i < len(p) else F(0)) for p in ps)
            for i in range(max(map(len,ps)))]

def times(a, b):
    c = [F(0)] * (len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c

def scale(a,t):
    return [x*t for x in a]

def deriv(p):
    return [i*x for i,x in enumerate(p) if i]

def at(p,r):
    return sum(x*(r-2)**i for i,x in enumerate(p))

def bound(p):
    return sum(map(abs,p))  # |r-2| <= 1

def interpolate(data):
    # Solve derivative constraints in powers of r-2, using rational elimination.
    m=sum(len(row) for row in data)
    rows=[]
    for r,values in enumerate(data,1):
        for j,v in enumerate(values):
            row=[F(prod(range(i-j+1,i+1))*(r-2)**(i-j)) if i>=j else F(0)
                 for i in range(m)]
            rows.append(row+[F(v)])
    for j in range(m):
        idx=next(i for i in range(j,m) if rows[i][j])
        rows[idx],rows[j]=rows[j],rows[idx]
        rows[j]=[v/rows[j][j] for v in rows[j]]
        for i in range(m):
            if i != j:
                rows[i]=[v-rows[i][j]*w for v,w in zip(rows[i],rows[j])]
    return [row[-1] for row in rows]

# tr y + 2 Q(x) + (q^2 + |k|^2)/2 + 1 = 0, q > 0.
# At matched q = 2, Y = X^2 - 1. Choose a rational point on each conic.
targets=[]
for r in (1,2,3):
    if r==1:
        x,p=F(1),F(1)
    else:
        t=r*r+F(1,200)*(-1 if r==2 else 1)
        x=1+2*(r*r-t)/(t*t-r*r)
        p=1+t*(x-1)
    y=x*x-1
    assert p*p==1+r*r*y and p>0
    targets.append((r,x,y,p))
S=interpolate([(r,p,y*r) for r,x,y,p in targets])
A=interpolate([(x,0) for r,x,y,p in targets])
dS=deriv(S)
ddS=deriv(dS)
dA=deriv(A)
# S ~ r, A ~ 1. Bound all interstitial states, including the clock radicand.
bs=bound(add(S,[-2,-1]))
bd=bound(add(dS,[-1]))
ba=bound(add(A,[-1]))
assert bs<1 and bd<1
bb=ba+(3+bs)*bound(dA)/(2*(1-bd))
# Y_r=(S'^2-1)/S^2 and Y_t=S''/S. 2Q=A^2-4AB.
tr_bound=bd*(2+bd)/(1-bs)**2+2*bound(ddS)/(1-bs)
delta=2*(tr_bound+ba*(2+ba)+4*(ba+bb+ba*bb))
assert delta < 4
print("One connected analytic annulus. Uniform bounds at all 1 <= r <= 3.")
print("S >",float(1-bs)-1e-7," S' >",float(1-bd)-1e-7,
      " q^2 >",float(4-delta)-1e-7)
# B=A+S*A'/(2*S'). Test the polynomial numerator of the momentum constraint.
bnum=add(scale(times(A,dS),2),times(S,dA))
assert not any(add(times(S,dA),scale(times(A,dS),2),scale(bnum,-1)))
# Contracted Bianchi identity after clearing S^3.
curv=add(times(dS,dS),[-1])
assert not any(add(times(S,deriv(curv)),scale(times(curv,dS),-2),
                   scale(times(dS,add(curv,scale(times(S,ddS),-1))),2)))
marks=[]
for r,x,y,p in targets:
    s,d,dd,a,da=[at(f,r) for f in (S,dS,ddS,A,dA)]
    b=a+s*da/(2*d)
    yr,yt=(d*d-1)/(s*s),dd/s
    q2=-2*(yr+2*yt+a*a-4*a*b+1)
    assert s==r and d==p and yr==yt==y and a==b==x and q2==4
    e=x*x/4
    marks.append((y,e))
    print("r",r,"Y",y,"E^2",e,"q^2",q2)

(y0,e0),(y1,e1),(y2,e2)=marks
slope=(e1-e0)/(y1-y0)
pred=e0+slope*(y2-y0)
assert pred==e2 and slope==F(1,4)
print("Slope from first pair",slope,"exact third residual",e2-pred)
# Tensor mode: g_T = 2 p and p_T = Laplacian(g)/8 in the clock units.
assert slope==2*F(1,8)
print("Principal tensor coefficient",2*F(1,8),"speed",F(1,2))
for clock in [F(1,3),F(1),F(5,3),F(-2)]:
    for lapse in [F(1,5),F(-1),F(7)]:
        rates=[(-2*lapse*x/(2*lapse*clock*2))**2 for _,x,_,_ in targets]
        assert rates[2]==pred/clock**2
        assert (rates[1]-rates[0])/(y1-y0)==slope/clock**2
# Two-scalar negative control at the third mark. Switch (2,0) to (6/5,8/5).
u,w=F(6,5),F(8,5)
assert u*u+w*w==4
fake=targets[-1][1]**2/u**2
assert fake!=pred
print("Same energy, different matter. False-match third residual",fake-pred)
w0=F(1,4)
w1=1/u**2
assert w1==F(25,36)
assert 3*(fake/w1-y2)==3*(e2/w0-y2)==3
assert 3*(fake/w0-y2)!=3
for scale0 in (F(1,7),F(1),F(-3),F(4,9)):
    for scale1 in (F(3,4),F(-1,9),F(1)):
        obs0=(e0/scale0**2)/(w0/scale0**2)
        obs1=(fake/scale1**2)/(w1/scale1**2)
        assert obs1-obs0==y2-y0
print("Speed before and after clock mismatch",F(1,2),F(1)/u)
print("Local correction recovers source",3*(fake/w1-y2),"at both marks. 12 independent clock scalings.")
print("PASS. Exact constructed initial data, no empirical measurements.")
