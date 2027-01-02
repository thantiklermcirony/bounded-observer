"""R596 proper-time check. Integer interval jets and separate DOP853 trajectories."""
from math import isqrt
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp

A=F(1,16); C=F(3,8); M=F(999,1024); B=F(45,64)
CASES=[F(-1),F(-1,2),F(-1,3),F(0),F(1,2),F(1)]
U=10**26
Z=(0,0); ONE=(U,U)
def ball(x,y=None):
    if y is None:y=x
    return x*U//1,-((-y*U)//1)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def mul(x,y):
    a,b=x;c,d=y
    p,q,r,s=a*c,a*d,b*c,b*d
    return min(p,q,r,s)//U,-((-max(p,q,r,s))//U)
def div(x,n):
    assert n>0
    return x[0]//n,-((-x[1])//n)
def inv(x):
    assert x[0]>0
    return U*U//x[1],-((-U*U)//x[0])
def root(x):
    assert x[0]>0
    return isqrt(x[0]*U),isqrt(x[1]*U)+1
def intersect(x,y):
    q=max(x[0],y[0]),min(x[1],y[1])
    assert q[0]<=q[1]
    return q
def inside(x,y):return y[0]<x[0] and x[1]<y[1]
def pos(x):return x[0]>0

# All mixed coefficients normalised by both factorials. Multiplication
# convolves in proper time t (outer list) and parameter a (inner tuple).
def product(x,y,n,d):
    out=[]
    for i in range(d):
        lo=hi=0
        for j in range(n+1):
            t=x[j];s=y[n-j]
            # For d>3, entries 1..d-1 are independent first variations.
            for k in ((0,i) if i and d>3 else range(i+1)):
                a,b=t[k];c,e=s[i-k]
                m,p,q,r=a*c,a*e,b*c,b*e
                lo+=min(m,p,q,r);hi+=max(m,p,q,r)
        out.append((lo//U,-((-hi)//U)))
    return tuple(out)

def evolution(beta):
    # Polynomial graph. Evolution uses w=(p1²-p2²)/2, v=p1*p2,
    # z=p3, u=1/E for each quartet. n±=(n1±n2)/2.
    ops=[]
    class X:
        def __init__(self,kind='var',x=None,y=None):
            self.i=len(ops);ops.append((kind,x,y))
        def __add__(self,y):
            return X('+',self.i,y.i if isinstance(y,X) else X('const',ball(y)).i)
        __radd__=__add__
        def __neg__(self):return X('neg',self.i)
        def __sub__(self,y):return self+(-y)
        def __rsub__(self,y):return (-self)+y
        def __mul__(self,y):
            if isinstance(y,X):return X('*',self.i,y.i)
            return X('scale',self.i,ball(y))
        __rmul__=__mul__
    y=[X() for i in range(19)]
    a=X();mass=X()
    b,l=y[:3],y[3:6]
    n,d,D,light,S=y[6:11]
    th=sum(b);diff=b[0]-b[1]
    R=n*d*2
    ric=[R,-R,-2*d*d]
    f=(D-C)*(D-C)
    e=mass+a*f
    pr=2*a*D*D*(D-C)
    trace=D*e-3*pr
    press=[pr,pr,pr+D*light*B]
    streams=[]
    for j in range(2):
        w,v,z,u=y[11+4*j:15+4*j]
        weight=2*(1+(1-2*j)*beta)
        du=D*u*weight
        trace=trace+du
        sq=[l[0]*(1+w),l[1]*(1-w),l[2]*z*z]
        press=[p+du*t for p,t in zip(press,sq)]
        rot=4*l[2]*z*u
        streams.extend([rot*v,-rot*w,2*(l[1]-l[0])*v*u,
                        u*u*u*sum(t*h for t,h in zip(sq,b))])
    db=[-th*h-r+(p+trace*F(1,2))*F(1,3) for h,r,p in zip(b,ric,press)]
    rhs=db+[-2*h*t for h,t in zip(b,l)]+[diff*d-b[2]*n,diff*n-b[2]*d,
                                         -th*D,-b[2]*light,f]+streams
    outputs=[r.i for r in rhs]
    def expand(y,a,N):
        d=len(a);zero=(Z,)*d
        # Last entry of nominal tangent is an alternative, fixed-H family.
        mass=(ball(M),)+zero[1:]
        if d>3:mass=mass[:-1]+(ball(-F(25,64)),)
        table=[[q] for q in y]+[[u]+[zero]*N for u in (a,mass)]
        table.extend([] for _ in ops[len(y)+2:])
        for n in range(N):
            for i,(op,j,k) in enumerate(ops):
                if op=='var':continue
                if op=='*':z=product(table[j],table[k],n,d)
                elif op=='+':z=tuple(add(x,w) for x,w in zip(table[j][n],table[k][n]))
                elif op=='neg':z=tuple(neg(x) for x in table[j][n])
                elif op=='scale':z=tuple(mul(x,k) for x in table[j][n])
                else:
                    assert op=='const'
                    z=zero if n else (j,)+zero[1:]
                table[i].append(z)
            for i,k in enumerate(outputs):
                table[i].append(tuple(div(x,n+1) for x in table[k][n]))
        return table[:len(y)]
    return expand

def initial(a):
    # Fixed m, so the initial expansion changes with the reader coefficient.
    h=root(add(ball(F(81,64)),mul(add(a[0],ball(-A)),ball(F(25,576)))))
    hp=mul(ball(F(25,1152)),inv(h))
    hpp=neg(div(mul(mul(hp,hp),inv(h)),2))
    data=[(add(h,ball(s)),hp,hpp)[:len(a)] for s in (F(3,4),F(-3,4),0)]
    for x in (1,1,1,2,0,1,1,0,0,1,1,F(1,2),0,1,-1,F(1,2)):
        data.append((ball(x),)+(Z,)*(len(a)-1))
    return data

def coefficients(expand,y,a,h,N):
    # A first-exit test on each jet, then Taylor with Lagrange remainder.
    d=len(a)
    spread=[6*U,U,U//5] if d==3 else [6*U,U]+[40*U]*(d-3)+[U]
    box=[tuple(add(x,mul(h,(-r,r))) for x,r in zip(row,spread)) for row in y]
    for it in range(12):
        deriv=[z[1] for z in expand(box,a,1)]
        reach=[tuple(add(x,mul((0,h[1]),g)) for x,g in zip(row,v))
               for row,v in zip(y,deriv)]
        if all(inside(z,r) for t,b in zip(reach,box) for z,r in zip(t,b)):break
        def broaden(u,v):
            r=max(u[1]-u[0],v[1]-v[0])//4+1
            return min(u[0],v[0])-r,max(u[1],v[1])+r
        box=[tuple(r if inside(z,r) else broaden(z,r) for z,r in zip(t,b))
             for t,b in zip(reach,box)]
    else:raise ArithmeticError('box failed')
    assert pos(add(add(box[0][0],box[1][0]),box[2][0]))
    assert all(pos(box[i][0]) for i in (3,4,5,6,8,9,14,18))
    start=expand(y,a,N-1)
    tail=expand(box,a,N)
    return [x+[q[-1]] for x,q in zip(start,tail)]

def value(cs,h):
    r=cs[-1]
    for q in reversed(cs[:-1]):
        r=tuple(add(x,mul(v,h)) for x,v in zip(q,r))
    return r

def event(cs,h):
    cut=ball(C)
    def bracket(lower):
        i,j=0,h[1]
        while j-i>1:
            m=(i+j)//2
            low,high=value(cs[8],(m,m))[0]
            if (low>cut[1] if lower else high>=cut[0]):i=m
            else:j=m
        return i if lower else j
    r=bracket(True);s=bracket(False)
    assert r<s and value(cs[8],(r,r))[0][0]>cut[1] and value(cs[8],(s,s))[0][1]<cut[0]
    return (r,s),value(cs[10],(r,s))

def tighten(nom,wide):
    # At a fixed time Taylor's formula in the *parameter* encloses every
    # value and first derivative from the nominal jet and interval curvature.
    delta=ball(-A,A);delta2=ball(0,A*A)
    y=[]
    for (u,v,*_),(x,g,w) in zip(nom,wide):
        x=intersect(x,add(add(u,mul(v,delta)),mul(w,delta2)))
        g=intersect(g,add(v,mul(mul(w,delta),ball(2))))
        y.append((x,g,w))
    return y

def initial_modes(beta):
    # Unnormalised shape, conjugate shape, physical z+,z-,p3+,p3-.
    y=initial((ball(A),ONE))
    zero=(0,0,0)
    dirs=[(1,-1,0),(1,1,-2)]
    for j in range(8):
        q=dirs[j] if j<2 else zero
        pi=dirs[j-2] if 2<=j<4 else zero
        streams=[]
        drho=-q[2]*B
        for i in (0,1):
            sigma=1-2*i
            dp=int(j==6+i)
            streams.extend([4*int(j==4+i),0,dp,F(-sigma*dp,8)])
            drho+=(1+sigma*beta)*sigma*dp
        dh=F(4,81)*(F(3,4)*(pi[0]-pi[1])+drho)
        dy=[dh+F(x,3) for x in pi]+[-2*x for x in q]
        dy.extend([2*(q[0]+q[1]),2*(q[0]-q[1]),0,-q[2],0])
        dy.extend(streams)
        assert len(dy)==len(y)
        y=[row+(ball(x),) for x,row in zip(dy,y)]
    return [row+(Z,) for row in y]

def modes(beta,s):
    counts=[int(6+6*beta),int(6-6*beta)]
    weight=[1]*4+counts+counts
    coeff=[inv(root(ball(x))) for x in (2,6,2,6)]
    coeff+=2*[div(root(ball(3)),n) if n else Z for n in counts]
    ell=[mul(x,y) for x,y in zip(s[2:10],coeff)]
    norm2=Z
    for x,n in zip(ell,weight):norm2=add(norm2,mul(mul(x,x),ball(n)))
    return ell,norm2

def verify(beta,steps=64,N=16):
    expand=evolution(beta)
    a=(ball(A),ONE)+(Z,)*8+(ONE,)
    b=(ball(0,2*A),ONE,Z)
    nom=initial_modes(beta);wide=initial(b)
    h=ball(F(1,steps));assert h[0]==h[1]
    for i in range(steps):
        assert wide[8][0][0]>ball(C)[1]
        c=coefficients(expand,nom,a,h,N)
        e=coefficients(expand,wide,b,h,N)
        nom=[value(x,h) for x in c]
        wide=tighten(nom,[value(x,h) for x in e])
        if wide[8][0][1]<ball(C)[0]:break
    t,s=event(c,h)
    t1,s1=event(e,h)
    return add(t,ball(F(i,steps))),s,add(t1,ball(F(i,steps))),s1

def trajectory(beta,a,compensated=False):
    """Independent log-scale proper-time solve, signed gas rotations."""
    k=2.;kap=1/3;cut=.375
    b=float(B)
    p0=np.array([1.,-1.])
    weights=2*(1+float(beta)*p0)
    mass=1-a*(1-cut)**2 if compensated else float(M)
    initial_e=mass+a*(1-cut)**2
    h=np.sqrt((.75**2+kap*(initial_e+8+b))/3)
    def fields(y):
        q=y[:3];Bv=y[3:6];x=y[6:8];p=y[8:10]
        d=np.exp(-sum(q));l=np.exp(-2*q)
        g=(d-cut)**2
        n1,n2=k*d/l[:2]
        r1=(n1*n1-n2*n2)/2
        ric=np.array([r1,-r1,-.5*(n1-n2)**2])
        sin=np.sin(2*x)
        gas=np.array([1+sin,1-sin,p*p])*l[:,None]
        E=np.sqrt(1+gas.sum(axis=0))
        light=b*np.exp(-q[2])
        rho=d*(mass+a*g+light+weights@E)
        pressure=d*(gas@(weights/E)+np.array([0.,0.,light]))+2*a*d*d*(d-cut)
        accel=-sum(Bv)*Bv-ric+kap*(pressure+(rho-sum(pressure))/2)
        dx=k*l[2]*p/E
        dp=k*(l[1]-l[0])*np.cos(2*x)/E
        constraint=sum(Bv)**2-Bv@Bv+sum(ric)-2*kap*rho
        return np.r_[Bv,accel,dx,dp,g],constraint
    def cutoff(t,y):return np.exp(-sum(y[:3]))-cut
    cutoff.terminal=True
    y0=np.r_[np.zeros(3),h+.75,h-.75,h,np.zeros(2),p0,0.]
    z=solve_ivp(lambda t,y:fields(y)[0],(0,.5),y0,method='DOP853',
                rtol=3e-14,atol=2e-15,events=cutoff)
    assert z.success and z.status==1
    assert max(abs(fields(row)[1]) for row in z.y.T)<1e-12
    return z.y[-1,-1]

def central(beta,compensated):
    a=float(A);h=1/32
    x=[trajectory(beta,a+j*h,compensated) for j in (-2,-1,0,1,2)]
    return x[2],(x[0]-8*x[1]+8*x[3]-x[4])/(12*h),(
            -x[0]+16*x[1]-30*x[2]+16*x[3]-x[4])/(12*h*h)

def midpoint(x):return sum(x)/(2*U)

def report(x):
    # Coarsen outward to a 10^-16 grid.
    den=U//10**16
    return '[%d,%d]'%div(x,den)
def degeneracy(rows):
    # Distinct initial preparations may vary their reader mean independently.
    # Bound first overlap half-width by curvature and monotonicity.
    lower=F(40434010,10**11);upper=F(40434037,10**11)
    for i,(x,y) in enumerate(zip(rows,rows[1:])):
        gap=add(y[0],neg(x[0]))
        if i!=1:
            assert pos(add(gap,ball(-2*upper*F(32,10**5))))
            continue
        slope=add(y[1],x[1])
        def difference(d):
            rem=F(1,2*10**6)*d*d
            return add(add(gap,mul(slope,ball(d))),ball(-rem,rem))
        assert pos(difference(lower)) and pos(neg(difference(upper)))
    common=ball(F(3382295,10**8))
    for s in rows:
        diff=add(s[0],neg(common))
        assert inside(diff,ball(-F(318,2*10**8),F(318,2*10**8)))
    print('First possible action overlap at independent half-width in',lower,upper)
    print('All six can hit S=0.03382295 at independent mean errors below 0.005')

def main():
    print('Outward bounds scaled by 10^16')
    print('Response beta K norm_squared')
    print('Gradient beta q1 q2 pi1 pi2 Q+ Q- P+ P- (per quartet; absent 0)')
    print('Control beta K_if_mass_adjusted')
    print('Range beta K S_second (all a from 0 to 1/8)')
    rows=[]
    for beta in CASES:
        t,s,t1,s1=verify(beta)
        ell,norm2=modes(beta,s)
        assert len(ell)==8 and all(x[1]-x[0]<U//10**16 for x in ell)
        assert s[1][1]-s[1][0]<U//10**17
        assert inside(mul(ball(80*10**6),norm2),ball(501,504))
        assert inside(mul(ball(-160*10**6),s[1]),ball(51027,51041))
        assert inside(s[-1],ball(F(303,10**6),F(304,10**6)))
        curvature=mul(ball(2),s1[2])
        assert inside(s1[1],ball(-F(32,10**5),-F(318,10**6)))
        assert inside(curvature,ball(F(1075,10**8),F(1175,10**8)))
        print('Response',beta,report(s[1]),report(norm2))
        print('Gradient',beta,*map(report,ell))
        print('Control',beta,report(s[-1]))
        print('Range',beta,report(s1[1]),report(curvature),flush=True)
        val,g,c=central(beta,False)
        assert abs(val-midpoint(s[0]))<2e-14 and abs(g-midpoint(s[1]))<1e-13
        assert curvature[0]/U<c<curvature[1]/U
        assert abs(central(beta,True)[1]-midpoint(s[-1]))<1e-13
        rows.append(s)
    degeneracy(rows)
    print('Independent DOP853 finite differences agree within 1e-13 on both slopes')
    print('Hamiltonian residual < 1e-12 at accepted DOP853 nodes')
if __name__=='__main__':main()

