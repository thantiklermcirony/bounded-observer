"""Finite clock and twist calibration. Standard library only. See Packets.md."""
from math import exp, expm1, sin, cos, pi, sqrt, sinh
from fractions import Fraction as F


def bounds(s,c,d,K,exact=False):
    # Initial radial speed, clock strength, curvature times duration,
    # wave number times duration. Rational certificates use exp(x)<=1/(1-x).
    assert 0 < s <= 1 and c > 0 and d > 0 and K > 0
    def growth(x):
        if not exact:return exp(x)
        assert isinstance(x,F) and 0<=x<1
        return 1/(1-x)
    W=growth(c/(2*s*s))/s
    R=1+W*d
    U=growth(c*(1-1/R**2)/(2*s*s))/s
    h=s+(U-s)*(R-1)/R
    J=h*U
    G=h*h
    RJ=max(J-1,1-1/R**2)
    RG=max(G-s*s,s*s*(1-1/R**2))
    Cs=J
    Cr=3*(J-s*s/R**2)
    L=d*d/K
    xs,xr=Cs*L,Cr*L
    zlo,zhi=s/U,s*h
    m=(1-2*zhi)/R**4
    slope=max(0,m)*(max(0,1-2*xs) if exact else exp(-2*xs))
    drift=4*(RJ+RG)+(R*R-1)*(J+2*G)/4
    phase=Cs*min(1,xs)+Cr*min(1,xr)
    return dict(R=R,h=h,U=U,J=J,Cs=Cs,Cr=Cr,L=L,xs=xs,xr=xr,
                zlo=zlo,zhi=zhi,slope=slope,drift=drift,phase=phase)


def base(s,p):
    return p*(1-p*s*s)+3*(1-s*s)


def certificates():
    p=F(3,8)
    d,c,K=F(1,10000),F(1,8),F(32)
    small=bounds(F(1,2),c,d,K,True)
    large=bounds(F(1),c,d,K,True)
    e=large['drift']+large['phase']
    assert base(1,F(3,5))-base(1,p)>2*e
    assert base(1,p)-base(1,F(13,20))>2*e
    assert large['zlo']>F(1,2)
    assert small['zhi']<F(1,2)
    assert small['slope']>F(49,100)
    assert small['phase']<F(1,500000000)
    dx=base(F(1,2),F(1,2))-base(F(1,2),p)
    assert dx>2*(small['drift']+small['phase'])
    print("Rational certificates. delta 1/10000, clock 1/8, K 32")
    for name,B in [('low',small),('high',large)]:
        print("%s z envelope %.8f to %.8f   drift %.8f   wave %.4e   slope floor %.8f" %
              (name,B['zlo'],B['zhi'],B['drift'],B['phase'],B['slope']))
    print("High-expansion exact duplicate for p=3/8 occurs within (3/5,13/20).")
    print("Low-expansion normalized separation 1/2 versus 3/8 exceeds %.8f" %
          (dx-2*(small['drift']+small['phase'])))


def rk4(fun,state,n):
    h=1/n
    def step(x,y,h):
        return [a+h*b for a,b in zip(x,y)]
    for j in range(n):
        t=j/n
        k1=fun(t,state)
        k2=fun(t+h/2,step(state,k1,h/2))
        k3=fun(t+h/2,step(state,k2,h/2))
        k4=fun(t+h,step(state,k3,h))
        state=step(state,[a+2*(b+c)+d for a,b,c,d in zip(k1,k2,k3,k4)],h/6)
    return state


def trial(s,c,d,K,p,n=512):
    # Scaled unwrapped phases, avoiding subtraction of rapid carriers.
    L=d*d/K
    B=bounds(s,c,d,K)
    def rhs(t,y):
        r,h,f=y[:3]
        J=h*f/(r*r)
        G=h*h/(r*r)
        den=1+p*(r*r-1)
        u=p*r*r/den
        S=J*u-G*u*u
        V=3*(J-G)
        g=r*r*(J-2*G*u)/(den*den)
        ans=[d*h,d*h*(f-h)/r,d*c*f/(h*r**3),1/r**2,S+V]
        for ch,U in enumerate((-S,V)):
            for j in (0,1):
                i=5+6*ch+3*j
                theta=t*K-j*pi/2+L*y[i]
                z=cos(theta)
                ans.extend([U*z*z,L*U*z*sin(theta),g*(exp(y[i+1])*z)**2])
        return ans
    y=rk4(rhs,[1.,s,1/s,0.,0.]+[0.]*12,n)
    r,h,f,ratio,mean=y[:5]
    assert 1+s*d-1e-12 <= r <= B['R']+1e-12
    assert s-1e-12 <= h <= B['h']+1e-12 and 1/s-1e-12 <= f <= B['U']+1e-12
    assert 1+s*d-1e-12 <= 1/ratio <= B['R']+1e-12
    for j in (5,11):
        a=exp(y[j+1]+y[j+4])*cos(L*(y[j]-y[j+3]))
        assert abs(a-1)<2e-9
    out=y[11]+y[14]-y[5]-y[8]
    slope=sum(y[j+2]*exp(-2*y[j+1]) for j in (5,8))
    if B['slope']>0:assert slope>=B['slope']-1e-10
    assert abs(out-mean)<=B['phase']+1e-10
    assert abs(mean-base(s,p))<=B['drift']+1e-10
    return out,slope,ratio


def independent(s,c,d,K,p,n=2048,raw=False):
    # Raw unweighted signal and unreduced flux. Different background
    # equations. No phase equations. Units A0=D0=duration=1.
    def rhs(t,y):
        A,Q,D=y[:3]
        W2=1+p*(A-1)
        dx=[Q,2*d*d*D,D*(2*d*d*(D+c/A)/Q-Q/(2*A))]
        for j in (3,5):
            g,w=y[j:j+2]
            dx.extend([w,-p*Q/W2*w-K*K*g])
        for j in (7,9):
            g,w=y[j:j+2]
            dx.extend([w,Q/A*w-(K*K+2*d*d*D/A)*g])
        return dx
    sig=s*d
    z=rk4(rhs,[1.,2*sig,1.,1.,-p*sig,0.,K,1.,sig,0.,K],n)
    A,Q=z[:2]
    if raw:return z
    r=sqrt(A)
    W=sqrt(1+p*(A-1))
    cols=[]
    for j in (3,5,7,9):
        v,w=z[j:j+2]
        q,dq=(W*v,W*w+p*Q*v/(2*W)) if j<7 else (v/r,(w-Q*v/(2*A))/r)
        cols.append(complex(q,-dq/K))
    def angle(i):
        from cmath import phase
        return phase(cols[i+2]/cols[i])
    return (angle(0)+angle(1))*K/(d*d),cols


def comparisons():
    for s in (.5,1.):
        params=(s,.125,.0001,32.)
        print("s =",s)
        for p in (.375,.5,.6,.65):
            val,grad,eta=trial(*params,p)
            print("p %.3f   comparison %.8f   derivative %.8f   flat-clock phase error %.6g" %
                  (p,val,grad,32*(1-eta)))
        if s==1.:
            target=trial(*params,.375)[0]
            a,b=.6,.65
            for i in range(27):
                p=(a+b)/2
                if trial(*params,p,n=256)[0]>target:
                    a=p
                else:
                    b=p
            assert abs(trial(*params,p)[0]-target)<2e-9
            print("Second parameter at equal comparison, numerical %.7f"%p)
    count=0
    for s in (.5,.8,1.):
        for c in (.06,.2):
            for d in (.01,.04):
                for K in (2.,8.):
                    for p in (.25,.5,.75):
                        args=s,c,d,K
                        out,grad,_=trial(*args,p,n=160)
                        a=trial(*args,p+.0001,n=160)[0]
                        b=trial(*args,p-.0001,n=160)[0]
                        assert abs((a-b)/.0002-grad)<1e-6
                        check,cols=independent(*args,p,n=512)
                        assert abs(out-check)<3e-7,(args,p,out,check)
                        B=bounds(*args)
                        for i,col in enumerate(cols):
                            x=B['xs' if i<2 else 'xr']
                            free=complex(cos(K),sin(K))*(-1j)**(i%2)
                            assert abs(col-free)<expm1(x)+1e-8
                        count+=1
    print(count,"raw mode and phase comparisons including derivative and transfer tests.")


def packets():
    # Sine packets in a finite interval. Keep the raw derivatives.
    # Add a time-dependent common gain and change the clock endpoint rate.
    n=0
    for s,c,d in [(.5,.125,.02),(.8,.1,.04),(1.,.25,.1)]:
        for p in (.05,.375,.5,.95):
            signal=twist=weight=0.
            for j,w2 in enumerate((.15,.5,1.,.35,.2,.15,.08),1):
                K=.8*j
                A,Q,D,u,a,v,b,x,h,y,g=independent(s,c,d,K,p,n=384,raw=True)
                weight+=w2
                signal+=w2*(u*b-a*v)*A/K
                twist+=w2*(x*g-h*y)*A/K
                # Multiply readings by gain(t) with gain(0)=1 and
                # replace the clock derivative by 1.7 times its old value.
                gain,slope,rate=.8,-.2,1.7
                def obs(q,w):return gain*q,rate*(slope*q+gain*A*w)
                u,a=obs(u,a)
                v,b=obs(v,b)
                x,h=obs(x,h)
                y,g=obs(y,g)
                assert abs(((x*g-h*y)/(u*b-a*v)/A-1)/(A-1)-p)<1e-7
            signal/=weight
            twist/=weight
            x=sqrt(twist)
            assert abs(x-A)<1e-8
            assert abs((x/signal-1)/(x-1)-p)<1e-7
            n+=1
    print(n,"finite sine packets and 84 clock/gain changes recover the input kinetic weight.")
    # Exact propagation of +/-1e-4 in each transfer at x=5/4, p=1/2.
    d=F(1,10000)
    x=F(5,4)
    y=x/(1+(x-1)/2)
    lo,hi=F(12499,10000),F(12501,10000)
    assert lo*lo<=x*x-d and x*x+d<=hi*hi
    a=(lo/(y+d)-1)/(lo-1)
    b=(hi/(y-d)-1)/(hi-1)
    assert a>F(499,1000) and b<F(501,1000)
    print("Rational two-transfer error interval, rounded display %.7f through %.7f"%(a,b))


def soft():
    s,c,d,K,p=.5,.125,.3,.0001,.5
    B=bounds(s,c,d,K)
    R=B['R']
    umax=p*R**2/(1+p*(R**2-1))
    eta=sqrt(p*(1-umax)/(2*R**2))
    assert K/d < eta
    floor=d*eta/K*sinh(d*eta)
    assert floor>1
    _,cols=independent(s,c,d,K,p)
    assert abs(cols[0])>=floor
    print("Soft control. Norm floor %.4f, first column norm %.4f, mixing floor %.4f" %
          (floor,abs(cols[0]),(floor-1/floor)/2))
    print("Scaling. epsilon, radius drift ceiling, canonical transfer, physical derivatives, ell")
    for eps in (.25,.125,.0625):
        K=1/eps
        B=bounds(.5,.125,eps**5,K)
        x=max(B['xs'],B['xr'])
        fail=expm1(x)+eps**6*B['h']*exp(x)
        print("%.4f  %.5e  %.5e  %.5e  %.5e"%(eps,B['R']-1,expm1(x),fail,B['L']))
        assert fail<eps**4
        N=1+K
        low=N*(x+(eps**6)*B['h'])*exp(N*x)
        assert low<eps**4


if __name__=='__main__':
    certificates()
    comparisons()
    packets()
    soft()
