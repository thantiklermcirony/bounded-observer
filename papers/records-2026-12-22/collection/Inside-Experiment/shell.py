"""Two spherical inputs, a massive clock and a radiating reply. G=c=1.
Standard Python, no external data. Reported central estimates are numerical.
The final section bounds the timing decisions separately with integer arithmetic.
"""
from math import sqrt, expm1, isqrt

M = 1.0           # total rest mass of the reader, including clock and reserve
OUT = 2.0         # final exterior mass before a reply is sent
R0 = 10.0
V = 6.0
L, H = .15, .85
TOL = 4e-10


def motion(R, inner, outer, m=M):
    E = (outer-inner)/m
    beta = E - m/(2*R)
    speed = sqrt(E*E-1+(inner+outer)/R+(m/(2*R))**2)
    assert beta > 0
    assert abs((beta+m/R)**2-(speed*speed+1-2*inner/R)) < TOL
    return -speed, beta+speed


def crossing(R, inner, outer, jump):
    speed, K = motion(R, inner, outer)
    assert R > 2*(outer+jump)
    d = jump/(R*K)
    new_inner = inner+jump+M*d
    new_outer = outer+jump
    speed2, K2 = motion(R, new_inner, new_outer)
    assert abs(speed2-speed+d) < TOL and abs(K2-K) < TOL
    assert abs(jump/K-(new_inner-inner)/(K+M/R)) < TOL
    # Ordinary-region mixed DTR product, incoming orientation.
    before = ((outer-inner)/M-M/(2*R)-speed)
    after = ((new_outer-new_inner)/M-M/(2*R)-speed2)
    assert abs((before+M/R)*after/(before*(after+M/R))-1) < TOL
    return new_inner, new_outer


def rk(duration, state, deriv, N=768):
    h = duration/N
    def inc(x, step, k):
        return tuple(a+step*b for a,b in zip(x,k))
    for _ in range(N):
        a = deriv(*state)
        b = deriv(*inc(state,h/2,a))
        c = deriv(*inc(state,h/2,b))
        d = deriv(*inc(state,h,c))
        state = inc(state,h/6,(w+2*x+2*y+z for w,x,y,z in zip(a,b,c,d)))
    return state


def gap(w, duration=V, N=768):
    a,b = crossing(R0,0,1,w)
    k0 = motion(R0,0,1)[1]
    R,K,T = rk(duration,(R0,k0,0.),
               lambda r,k,t: ((1-2*b/r-k*k)/2,k*(b-M*k/2)/r**2,k),N)
    assert abs(K-motion(R,a,b)[1]) < TOL
    return R,K,T,a,b


def interval(lo,hi,a,b,m=M,N=512):
    def inv(r):
        return -1/motion(r,a,b,m)[0]
    h = (hi-lo)/N
    return h/3*(inv(lo)+inv(hi)+sum((2 if i%2==0 else 4)*inv(lo+h*i) for i in range(1,N)))


def emit(R,a,b,mu):
    v,K = motion(R,a,b)
    P = (M*M-mu*mu)/(2*M)
    alpha = (M*M+mu*mu)/(2*M*mu)
    h = P/mu
    bin_ = (b-a)/M+M/(2*R)
    new_v = alpha*v-h*bin_
    new_b = a+mu*(alpha*bin_-h*v)-mu**2/(2*R)
    W = P*(1-2*b/R)/K
    assert 0 < W and a < new_b < b
    assert abs(b-new_b-W) < TOL
    assert abs(motion(R,a,new_b,mu)[0]-new_v) < TOL
    assert abs(M-mu*alpha-P) < TOL
    # Retarded-coordinate derivative relation at the split.
    new_beta = (new_b-a)/mu-mu/(2*R)
    assert abs(new_beta+new_v-(mu/M)*(1-2*b/R)/K) < TOL
    return W,new_b


def run(w,delay=1.,mu=.9):
    R,K,T,a,b = gap(w)
    assert max(abs(x-y) for x,y in zip(gap(w,N=384),(R,K,T,a,b))) < TOL
    ci,co = crossing(R,a,b,OUT-b)
    rem = interval(2*co,R,ci,co)
    assert abs(rem-interval(2*co,R,ci,co,N=256)) < TOL
    if delay >= rem:
        raise ValueError("Reply misses the exterior escape deadline")
    X,Y = rk(delay,(R,K),lambda r,k: ((1-2*co/r-k*k)/(2*k),(co-M*k/2)/r**2))
    assert abs(Y-motion(X,ci,co)[1]) < TOL
    assert abs(interval(X,R,ci,co)-delay) < TOL
    W,new_b = emit(X,ci,co,mu)
    after = interval(2*new_b,X,ci,new_b,mu)
    return R,K,T,ci,rem,X,W,new_b,after

def smooth(w, width=.2, N=256):
    # Mid-gap in advanced time V, measured from leading edge to leading edge.
    # Integrate both internal clock samplers, retaining the response of gravity.
    def block(state,duration,dB,index,n):
        def deriv(R,K,t,q1,q2,B):
            drag=(B-M*K/2)/R**2
            return ((1-2*B/R-K*K)/2, K*drag,K, 0.,0.,0.)
        if index==0:
            return rk(duration,state,deriv,n)
        def right(R,K,t,q1,q2,B,z):
            norm = 6*z*(1-z)/duration
            return ((1-2*B/R-K*K)/2, K*(B-M*K/2)/R**2,K,
                    (index==1)*norm*t,(index==2)*norm*t,dB*norm,1/duration)
        return rk(duration, (*state,0.),right,n)[:6]
    y=block((R0,motion(R0,0,1)[1],0.,0.,0.,1.),width,w,1,N)
    y=block(y,V-width,0.,0,2*N)
    R,K,t,q1,q2,B=block(y,width,OUT-1-w,2,N)
    assert abs(B-OUT)<TOL and R>2*B
    return R,K,t,q1,q2,q2-q1

def run_demo():
    cases=[run(w) for w in [L,H]]
    print("w  R2 K2 T_between interior_mass after_to_trap launch_R W_infty exterior_mass remnant_to_trap")
    for w,row in zip([L,H],cases):
        print("%.2f"%w," ".join("%.9f"%x for x in row))
    k0 = motion(R0,0,1)[1]
    lam = 1/(4*OUT)
    bound = k0*(H-L)/R0**2*(V/lam+expm1(-lam*V)/lam**2)
    diff = cases[1][2]-cases[0][2]
    assert diff > bound > .12 and cases[0][4]>4>cases[1][4]
    assert cases[0][6]>cases[1][6]>0
    print("proper gap contrast %.9f rigorous formula evaluated %.9f"%(diff,bound))
    print("omit gravitational transfer: missed constraint, first heavy crossing %.9f"%(M*H/(R0*k0)))
    assert cases[0][6] < .030 < .032 < run(H,mu=.8)[6]
    print("feedback W_low %.9f W_high %.9f"%(cases[0][6],run(H,mu=.8)[6]))
    try:
        run(H,delay=4.)
    except ValueError:
        assert run(L,delay=4.)[6]>0
        print("delay four: light first escapes, heavy first misses")
    else:raise AssertionError("late launch should have failed")
    print("finite pulse width, read_light, read_heavy, contrast, end radii")
    for width in (.2,.02,.002):
        lo,hi=[smooth(w,width) for w in (L,H)]
        for w,row in zip([L,H],(lo,hi)):
            alt=smooth(w,width,512)
            assert max(abs(x-y) for x,y in zip(row,alt)) < TOL
        assert hi[-1]>lo[-1] and hi[0]<lo[0] and hi[1]>lo[1]
        print("%.3f %.8f %.8f %.8f %.8f %.8f"%(width,lo[-1],hi[-1],hi[-1]-lo[-1],lo[0],hi[0]))
    assert abs(hi[-1]-lo[-1]-diff)<.001

# A separate plane-symmetric check for the response laws in Selection.md.
# The spherical experiment above does not use this constitutive freedom.
def corner(alpha,eps,n,alternate=False):
    from math import log,exp
    r0=1.
    U0=.2
    V0=.1
    x0=4*U0*V0/r0**2
    P=.04
    Q=.03
    def mass(x):return x+alpha*x*x
    def inverse(z):return 2*z/(1+sqrt(1+4*alpha*z))
    def W(x):return 2*log(x)+4*alpha*x
    def h(x):return .5/(1+2*alpha*x)
    x10=inverse(mass(x0)-2*V0*P/r0**3)
    x01=inverse(mass(x0)-2*U0*Q/r0**3)
    target=W(x10)+W(x01)-W(x0)
    lo,hi=0.,x0
    for _ in range(70):
        t=(lo+hi)/2
        if W(t)>target:hi=t
        else:lo=t
    limit=-.5*log(hi*x0/(x10*x01))
    assert abs(W(hi)-target)<1e-12
    d=1/n
    def shape(i,second):
        z=(i+.5)*d
        if alternate:z=1-z
        if second:return 30*z**2*(1-z)**2
        return 60*z**2*(1-z)**3
    p=[P*shape(i,False) for i in range(n)]
    q=[Q*shape(i,True) for i in range(n)]
    for a,rhs in ((p,P),(q,Q)):
        norm=sum(a)*d
        for i in range(n):a[i]*=rhs/norm

    def edge(w,u0,v0):
        us=[u0]
        vs=[v0]
        rs=[r0]
        for pulse in w:
            r,u,v=rs[-1],us[-1],vs[-1]
            rr,uu,vv=r,u,v
            for _ in range(4):
                x=4*uu*vv/rr**2
                F=3*h(x)*mass(x)-x
                rr,uu,vv=(r+eps*d*uu/2, u-d*pulse*h(x)/(2*rr),
                          v-eps*d*rr*F/4)
            us.append(2*uu-u)
            vs.append(2*vv-v)
            rs.append(2*rr-r)
        return rs,us,vs
    rs,U,V=edge(p,U0,V0)
    rt,Vs,Us=edge(q,V0,U0)
    # U at u-midpoints along v=0. V at v-midpoints along u=0.
    us=[(U[i]+U[i+1])/2 for i in range(n)]
    vs=[(Vs[i]+Vs[i+1])/2 for i in range(n)]
    phi=[0.]*(n+1)
    for j in range(n):
        rn=[rt[j+1]]
        pn=[0.]
        v=vs[j]
        for i in range(n):
            u=us[i]
            r=rs[i]
            phi0=phi[i]
            uu,vv,rr,ph=u,v,r,phi0
            for _ in range(4):
                e=exp(2*ph)
                x=4*uu*vv/(e*rr**2)
                H=h(x)
                Hp=-4*alpha*H**2
                F=3*H*mass(x)-x
                Fp=3*Hp*mass(x)+.5
                G=-F+2*(x+F)*Fp
                D=-e*rr*F/2
                L=eps**2*e*G/4-2*H*Hp*p[i]*q[j]/(e*rr**4)
                R11=rs[i+1]+rn[i]-r+d*d*eps**2*D
                phi11=phi[i+1]+pn[i]-phi0+d*d*L
                rr=(r+rs[i+1]+rn[i]+R11)/4
                ph=(phi0+phi[i+1]+pn[i]+phi11)/4
                uu,vv=u+eps*d*D/2,v+eps*d*D/2
            rn.append(R11)
            pn.append(phi11)
            us[i]=2*uu-u
            v=2*vv-v
        rs,phi=rn,pn
    return phi[-1],limit

def corner_check():
    print("Separate plane experiment: alpha width computed corner limit absolute error")
    for a in (0.,3.):
        prev=1.
        for eps in (.02,.004,.0008,.00016):
            phase,limit=corner(a,eps,80)
            err=abs(phase-limit)
            assert err<prev
            prev=err
            print("%g %.5f %.10f %.10f %.4g"%(a,eps,phase,limit,err))
        refined=corner(a,eps,160)[0]
        alt=corner(a,eps,80,True)[0]
        assert abs(refined-phase)<1.e-7
        assert abs(alt-limit)<2.e-6 and abs(refined-limit)<2.e-6
        if a==0:assert abs(limit)<1.e-12
        else:assert abs(limit)>.001
        print("refined %.10f reversed asymmetric profile %.10f"%(refined,alt))

# Independent certificate. All values below are scaled by Z, including
# mass and radius. Integer division rounds down, ceildiv rounds up.
Z=10**16
def ceildiv(a,b):return -((-a)//b)

def limits(r,s,e,f,b):
    """R in [r,s], E in [e,f]. Enclose inward speed u and K, for m=1."""
    lo=e-ceildiv(Z*Z,2*r)
    hi=f-Z*Z//(2*s)
    u=isqrt(lo*lo-Z*Z+2*b*Z*Z//s)
    v=isqrt(hi*hi-Z*Z+ceildiv(2*b*Z*Z,r))+1
    assert lo>0 and u>0
    return u,v,lo+u,hi+v

def bracket(r,s,e,f,b,n=20000):
    """Cellwise interval enclosure of integrals dR/u and dR/(K*u)."""
    assert (s-r)%n==0
    h=(s-r)//n
    l=t=j=k=0
    for x in range(r,s,h):
        u,v,p,q=limits(x,x+h,e,f,b)
        l+=h*Z//v
        t+=ceildiv(h*Z,u)
        j+=h*Z*Z//(v*q)
        k+=ceildiv(h*Z*Z,u*p)
    return l,t,j,k

def certificate():
    _,_,k0,k1=limits(10*Z,10*Z,Z,Z,Z)
    print("Certified intervals in thousandths. w_percent T_low T_high trap_low trap_high")
    for percent,rmin,rmax in [(15,7169,7170),(85,6320,6321)]:
        w=percent*(Z//100)
        b=Z+w
        e=Z-ceildiv(w*Z,10*k0)
        f=Z-w*Z//(10*k1)
        r,s=rmin*(Z//1000),rmax*(Z//1000)
        low=bracket(r,10*Z,e,f,b)
        high=bracket(s,10*Z,e,f,b)
        assert low[2]>6*Z>high[3]
        _,_,p,q=limits(r,s,e,f,b)
        g=e-ceildiv((Z-w)*Z*Z,r*p)
        h=f-(Z-w)*Z*Z//(s*q)
        assert g>Z//8
        left=bracket(4*Z,r,g,h,2*Z)[0]
        right=bracket(4*Z,s,g,h,2*Z)[1]
        print(percent,high[0]*1000//Z,ceildiv(low[1]*1000,Z),
              left*1000//Z,ceildiv(right*1000,Z))
        # Feedback uses a smaller reserve for the low clock reading.
        # A separate timing error of 0.1 is allowed in the launch.
        x,y,loss=(658,674,10) if percent==15 else (563,581,20)
        x*=Z//100
        y*=Z//100
        assert bracket(x,r,g,h,2*Z)[0] > 11*Z//10
        assert bracket(y,s,g,h,2*Z)[1] < 9*Z//10
        _,_,j,k=limits(x,y,g,h,2*Z)
        P=Z*(10000-(100-loss)**2)//20000
        low_flash=P*Z*(x-4*Z)//(x*k)
        high_flash=ceildiv(P*Z*(y-4*Z),y*j)
        print("feedback W in millionths",low_flash*10**6//Z,ceildiv(high_flash*10**6,Z))
        if percent==15:assert high_flash<30*Z//1000
        else:assert low_flash>32*Z//1000
        if percent==15:assert low[1]*1000<7775*Z and left>4*Z
        else:assert high[0]*1000>7975*Z and right<4*Z and left>1*Z

if __name__=='__main__':
    run_demo()
    certificate()
    corner_check()
