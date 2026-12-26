"""R234. Validated enclosed clock comparison in metric quadratic gravity.
Standard library only. No external inputs or numerical integration packages.
All proof inequalities use integers or Fractions. Floats are for display only.
"""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")

# (l,u) always means the closed interval [l/P,u/P].
P=10**18
N=7
def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)
def point(x):return (floor(P*x),ceil(P*x))
def box(l,u):
    assert l<=u
    return point(l)[0],point(u)[1]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def times(k,a):
    return (k*a[0],k*a[1]) if k>=0 else (k*a[1],k*a[0])
def mul(a,b):
    v=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(v)//P,-(-max(v)//P)
def den(a,n):
    assert n>0
    return a[0]//n,-(-a[1]//n)
def div(a,b):
    assert b[0]>0
    return mul(a,(P*P//b[1],-(-P*P//b[0])))
def product(a,b,i):
    low=high=0
    for j in range(i+1):
        x,y=mul(a[j],b[i-j])
        low+=x
        high+=y
    return low,high
def series(data,n):
    # Normalized time derivatives. For y'=f(y), coefficient k+1
    # is the convolution coefficient k of f(y), divided by k+1.
    h,r,v,m=([x] for x in data)
    for i in range(n):
        hr=den(sub(times(18,r[i]),times(2,product(h,h,i))),i+1)
        rr=den(v[i],i+1)
        vr=den(sub(sub(den(m[i],3),times(3,product(h,v,i))),times(36,r[i])),i+1)
        mr=den(times(-3,product(h,m,i)),i+1)
        for arr,val in zip((h,r,v,m),(hr,rr,vr,mr)):arr.append(val)
    return h,r,v,m

def step(data,dt):
    # Trial box is inflated from the initial vector field, then validated.
    A=series(data,1)
    trial=[]
    for y in A:
        b=4*max(abs(j) for j in mul(dt,y[1]))+10**15
        trial.append(add(y[0],(-b,b)))
    for _ in range(8):
        candidate=series(trial,1)
        forward=[add(x,mul((0,dt[1]),z[1])) for x,z in zip(data,candidate)]
        if all(l<a and b<u for (l,u),(a,b) in zip(trial,forward)):break
        trial=[(min(l,a-(b-a)//2-1),max(u,b+(b-a)//2+1))
               for (l,u),(a,b) in zip(trial,forward)]
    else:
        raise ArithmeticError("Uncertified step")
    # Endpoint Taylor polynomial plus order-N Lagrange enclosure.
    start=series(data,N-1)
    tail=series(trial,N)
    final=[]
    for vals,rem in zip(start,tail):
        value=rem[N]
        for c in reversed(vals):
            value=add(c,mul(dt,value))
        final.append(value)
    return final

def evolve(data,t0,t1):
    assert t1>=t0
    n=max(1,ceil(64*(t1-t0)))
    dt=point((t1-t0)/n)
    for _ in range(n):data=step(data,dt)
    return data

ONE=point(1)
def prepare(delta,eta=F(0),R=F(2),M=F(1)):
    # r=s-1, v=(M+R-3*s*H^2+27*r^2)/(3H)
    H=box(1-eta,1+eta)
    d=box(M-eta,M+eta)
    g=box(R-eta,R+eta)
    s=add(ONE,delta)
    v=div(sub(add(add(d,g),times(27,mul(delta,delta))),
             times(3,mul(s,mul(H,H)))),times(3,H))
    return [H,delta,v,d]

targets=[F(10482107,10**8),F(28737145,10**8)]
levels=[F(3,4),F(1,2)]
window=F(1,20000)
threshold=F(1,10**6)
def test(delta,eta=threshold):
    x=prepare(delta,eta)
    t0=F(0)
    for j,(t,z) in enumerate(zip(targets,levels)):
        goal=mul(box(1-eta,1+eta),point(z))
        for sign in (-1,1):
            end=t+sign*window
            x=evolve(x,t0,end)
            t0=end
            a,b=sub(x[-1],goal)
            if sign<0 and b<0:return (j,sign,-b)
            if sign>0 and a>0:return (j,sign,a)
        # Wide boxes are split before attempting the later gate.
        if delta[1]-delta[0]>P//200:return None
    return None

def cover(eta=threshold):
    # Exhaust [-3/8,1] with dyadic splitting.
    start=[(-3*P//8+i*P//32,-3*P//8+(i+1)*P//32) for i in range(44)]
    out=[]
    while start:
        l,u=start.pop()
        match=test((l,u),eta)
        if match:
            out.append((l,u,*match))
        else:
            assert u-l>P//2**24, (l/P,u/P)
            c=(l+u)//2
            start.extend(((l,c),(c,u)))
    out.sort()
    assert out[0][0]==-3*P//8 and out[-1][1]==P
    assert all(a[1]==b[0] for a,b in zip(out,out[1:]))
    print("Certified",len(out),"continuous intervals covering s in [5/8,2].")
    for j in [0,1]:
        for sign in [-1,1]:
            match=[k for k in out if k[2:4]==(j,sign)]
            if match:
                print("Gate",1+j,"early" if sign<0 else "late",
                  len(match),"boxes, minimum integer margin",min(k[4] for k in match))

def root(x,n):
    assert 1<x<16
    l,u=P,5*P
    while u-l>1:
        mid=(l+u)//2
        if mid**n*x.denominator<=P**n*x.numerator:l=mid
        else:u=mid
    return l,u

def gr(z):
    a=root(1/z,3)
    yy=times(3,add(a,point(2)))
    sr=(root(F(yy[0],P),2)[0],root(F(yy[1],P),2)[1])
    return add(point(6),den(times(2,mul(sub(a,point(4)),sr)),3))

def tail_proof():
    h=1+threshold
    g=1-threshold
    a=targets[0]-window
    b=targets[0]+window
    # |v0| / |r0| <= M for -1<r0<=-3/8, |r0|<=1.
    corr=(3*threshold+3*(h*h-1))/(3*g)
    M=9/g+h+F(8,3)*corr
    assert M**2+36<12**2
    assert (9/g+h+corr)**2+36<12**2
    assert 9>36*b and b<F(105,1000)
    acc=h*b-F(3,8)*(9-36*b)*b**2+h*b**4/4
    assert acc<F(9,100)
    # r0>=1, v0>0 and r>0.8 up to first gate.
    assert 9/h-h-corr>0
    assert 1-(6*b)**2/2>F(4,5)
    assert 18*F(4,5)-2*g**2>0
    assert g*a>F(1,10)
    # .09 < log(4/3)/3 < .10
    assert F(1,3)-F(1,18)>3*F(9,100)
    assert F(1,3)-F(1,18)+F(1,81)<3*F(1,10)
    # For |r0|<=1 no scalar energy excursion above W=13.
    assert 13**2>12**2+2*h*13/9
    assert 3*(1+F(13,6))*F(1,100)**2+3*13*F(1,100)<g/2
    assert 1+F(3,100)*24+(F(3,100)*24)**2/2+(F(3,100)*24)**3/6>2
    print("Exterior initial states covered analytically, discrepant gate before t=24.")

def bracketing():
    for z,t in zip(levels,targets):
        lo,hi=gr(z)
        assert max(abs(F(i,P)-t) for i in (lo,hi))<F(1,10**8)
        assert (1-threshold)*(1+threshold)**2>1
        assert (1+threshold)*(1-threshold)**2<1
        assert threshold*F(hi,P)+F(1,10**8)<F(4,10**7)
        print("Dust fraction",z,"Einstein reference",f"{float(t):.8f}")
    # Examples with the same geometry through the second metric derivatives.
    for R,t in [(F(2),F(292073,10**6)),(F(5,2),F(281978,10**6))]:
        data=prepare(point(0),R=R)
        x=evolve(data,F(0),t-F(1,10**6))
        assert x[-1][0]>P//2
        x=evolve(x,t-F(1,10**6),t+F(1,10**6))
        assert x[-1][1]<P//2
        print("Initial material energy",1+R,"half-density crossing",t,"+/- 1/1000000")
    for j,lo in enumerate([8,7]):
        upper=10 if j==0 else 8
        for n in (lo,upper):
            data=prepare(point(F(n,1000)))
            for t in (targets[j]-window,targets[j]+window):
                low,high=evolve(data,F(0),t)[-1]
                if n==lo:assert low>P*levels[j]
                else:assert high<P*levels[j]
        print("One-gate exact fit by continuity, gate",j+1,"s0 in",1+F(lo,1000),1+F(upper,1000))

def measurement():
    n=22
    small=F(1,1000)
    dt=F(1,2*10**6)
    d=F(49,10**6)
    assert d<window-F(1,10**7)
    assert (1/(2**17*d)+n*small/2)**2<F(3,100)
    reject=sum((F(22,7)*(F(2)**i)*dt/2+small/2)**2 for i in range(-5,17))
    assert reject<F(4,1000)
    miss=10*F(3,100)**3
    failure=2*10*F(4,1000)**3
    assert (F(22,7)/F(10095,10**6)*F(1,10**6)/2)**2<F(25,10**9)
    assert 10*F(22,7)*2**17/2/10**10< F(1,1000)
    print("Two-gate tags",10*n,"false pass <=",miss,"false rejection <=",failure)

def check_identities():
    # Substitution checks independent of interval arithmetic.
    t=0
    for h in (F(1,3), F(2)):
        for r in (F(-3,8),F(0),F(2)):
            s=1+r
            for v in (F(-1,8),F(1,3)):
                for m in (F(1),F(1,2)):
                    g=F(2)
                    dh,dr,dv,dm,dg=18*r-2*h*h,v,m/3-3*h*v-36*r,-3*h*m,-4*h*g
                    c=3*s*h*h+3*h*v-27*r*r-m-g
                    dc=3*v*h*h+6*s*h*dh+3*dh*v+3*h*dv-54*r*dr-dm-dg
                    assert dc==-4*h*c
                    J=h+v/(2*s)
                    dj=dh+dv/(2*s)-v*v/(2*s*s)
                    de=(dj-J*v/(2*s))/s
                    assert 3*J*J/s==(c+m+g)/s**2+3*v*v/(4*s**3)+27*(1-1/s)**2
                    assert de==-(m+F(4,3)*g)/(2*s**2)-3*v*v/(4*s**3)-2*c/(3*s**2)
                    t+=1
    print("Exact constraint, frame and damping substitutions",t)

if __name__=="__main__":
    check_identities()
    tail_proof()
    bracketing()
    cover()
    measurement()
