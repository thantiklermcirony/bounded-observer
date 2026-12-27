"""R244. Internal controls, null focusing and a closed pulse.
Standard library only. Run python -B gravity.py with assertions enabled.
Generate a table in memory and replay it with the scalar clock.
"""
from fractions import Fraction as R
from itertools import product
from math import exp, cosh, sinh, pi, tan, cos, sin
from bisect import bisect_right

def envelope():
    # alpha=mu=1/2. A<=1.2, 1.8<=Q<=2.5, D'/D>=-.2,
    # |L'|<=10, L<=6, |s'|<=.2, K<=30. Duration <=1/20.
    A, B, Q = R(6,5), R(11,10), R(9,5)
    r, factor = R(1,60), R(32,31)
    Lmin = 2*Q-A/5
    c0 = Lmin+Q/(4*B)
    c1 = factor*B*10
    c2 = B*((2*factor-1)*6+R(5,2)+2*A/5)*30
    gamma = 2*c0-2*r*c1-r*r*c2
    chi = B*30*r*r
    assert gamma > 7 and chi < R(1,100)
    print("Rational envelope. Clock coefficient >= %.6f, frequency cost <= %.6f."
          % (float(gamma),float(chi)))

def work_identity():
    # Pointwise algebra before dropping boundary terms. The ratio
    # f(q)/f'(q) and its q derivative may be specified independently.
    n = 0
    for A,Q,D,dD,K,g,q,dq in product([R(1),R(5,4)], [R(-2),R(1),R(3)],
            [R(1),R(7,6)], [R(3,4),R(-1,5)], [R(2),R(7)],
            [R(1,2),R(3,4)], [R(-3,5),R(0),R(2,3)],
            [R(-1,5),R(11,6)]):
        mu = 1-g
        B = mu+g*A
        dQ,ddD,dK,ddq,d3q = R(7,5),R(1,6),R(-2),R(13,8),R(2,3)
        L = 2*Q+A*dD/D
        dL = 2*dQ+Q*dD/D+A*(ddD/D-(dD/D)**2)
        p,dp = B*dq,B*ddq+g*Q*dq
        j,dj = dp+K*q,B*d3q+2*g*Q*ddq+g*dQ*dq+K*dq+dK*q
        for ell,slope in [(q,1),(q+q**3,1+3*q*q)]:
            rate = A*ell*(dj-(Q/A+dD/D)*j)+A*(slope-1)*dq*j
            # Derivative of A*ell*j - A*B*dq^2/2 - A*K*q^2/2 - L*ell*p
            boundary = (Q*ell*j+A*slope*dq*j+A*ell*dj
                        -(Q*B+A*g*Q)*dq*dq/2-A*B*dq*ddq
                        -(Q*K+A*dK)*q*q/2-A*K*q*dq
                        -dL*ell*p-L*slope*dq*p-L*ell*dp)
            bulk = ((L*slope*B+mu*Q/2)*dq*dq+dL*ell*p
                    +(Q*K+A*dK)*q*q/2-L*K*ell*q)
            assert rate == boundary+bulk
            n += 1
    print(n,"exact work identities including all boundary terms.")

# kappa=H=1, alpha=g=a=T=1/2, k=2*pi.
end,amp = .03,.001
def pulse(t):
    x=min(1.,max(0.,t/end))
    b,b1,b2=4*x*(1-x),4*(1-2*x)/end,-8/end**2
    return (amp*b**6,6*amp*b**5*b1,amp*(30*b**4*b1*b1+6*b**5*b2),
            amp*(120*b**3*b1**3+90*b**4*b1*b2))

def step(f,t,X,h):
    def plus(X,a,h):
        return [x+h*y for x,y in zip(X,a)]
    a=f(t,X)
    b=f(t+h/2,plus(X,a,h/2))
    c=f(t+h/2,plus(X,b,h/2))
    d=f(t+h,plus(X,c,h))
    return [x+h*(i+2*j+2*k+l)/6 for x,i,j,k,l in zip(X,a,b,c,d)]

# State: A,Q,D,s,A*s',Y,y,q,p; quadratures follow.
def model(t,X,control=None,details=False):
    A,Q,D,s,w,Y,y,q,p=X[:9]
    B,K=(1+A)/2,2*pi*pi*D*exp(-2*s)
    Hs,ds=(1+cosh(2*s))/2,w/A
    if control is None:
        q,dq,ddq,d3q=pulse(t)
        p=B*dq
        j=B*ddq+Q*dq/2+K*q
        F=j/(D*A*cos(q))
    else:
        F,FY=control(Y)
        j,dq=D*A*F*cos(q),p/B
    dY=y/A
    pot=K*q*q/2
    ell=tan(q)
    dQ=2*(D*Hs+pot-j*ell)
    dOm=(dQ+A*dY**2+B*dq**2+2*A*ds**2)/(2*Q)
    dlnD=2*dOm-Q/(2*A)
    dD=D*dlnD
    dw=pot-D*sinh(2*s)/2
    dK=K*(dlnD-2*ds)
    if control is None:
        dj=B*d3q+Q*ddq+dQ*dq/2+dK*q+K*dq
        FY=(dj-j*(dlnD+Q/A-ell*dq))/(D*A*dY*cos(q))
    dy=D*A*FY*sin(q)
    dp=j-K*q
    L=A*dlnD+2*Q
    dL=2*dQ+dq*dq/2-2*j*ell
    if details:
        return F,FY,(A,Q,dlnD,abs(dL),L,abs(ds),K)
    focus=1/(D*A**.5)
    kinetic=B*dq*dq/2
    bulk=((L*B*(1+ell**2)+Q/4)*dq*dq+dL*ell*p
           +(Q*K+A*dK)*q*q/2-L*K*ell*q)
    grav=-Q*dOm+A*ds**2
    controller=A*dY**2/2-D*Hs
    signal=kinetic-pot+j*ell
    ddOm=-ds**2-dQ/(4*A)-(dY**2+dq**2/2)/2-j*ell/A
    return [Q,dQ,dD,ds,dw,dY,dy,dq,dp,kinetic,pot,j*q/2,bulk,
            focus*(A*dY*dY+2*A*ds*ds+B*dq*dq),grav+controller+signal,
            ddOm,1/B,focus*B*dq*dq,signal,j*(ell-q)]

# Cubic Hermite interpolation in physical clock Y, not in t.
def interpolate(table):
    times=[a[0] for a in table]
    def select(y):
        i=bisect_right(times,y)-1
        if i<0 or i+1>=len(table):
            return 0.,0.
        a,f,df=table[i]
        b,g,dg=table[i+1]
        h=b-a
        t=(y-a)/h
        u=(g-f)/h
        c,d=3*u-2*df-dg,df+dg-2*u
        return f+h*t*(df+t*(c+t*d)),df+t*(2*c+3*t*d)
    return select

def run(n):
    h=end/n
    start=[1.,2.,1.,0.,0.,0.,1.,0.,0.]+[0.]*11
    X=start[:]
    table=[]
    for i in range(n+1):
        f,fy,(A,Q,dlnD,dL,L,ds,K)=model(i*h,X,details=True)
        assert X[6]>0 and 1<=A<=1.2 and 1.8<=Q<=2.5 and dlnD>=-.2
        assert dL<=10 and L<=6 and ds<=.2 and K<=30, (i,dL,L,K)
        table.append((X[5],f,fy))
        if i<n:
            X=step(model,i*h,X,h)
    A,Q,D,s,w,Y,y,q,p,P,S,theta,bulk,focus,act,change,span,sig,phase,corr=X
    # Trace equation, focusing, action, work and the two signal phases.
    dOm0=(2+1)/(2*2)
    dOm1=(2*D*(1+cosh(2*s))/2+y*y/A+2*w*w/A)/(2*Q)
    err=max(abs((y*y-1)/2-bulk),abs(2-Q/(D*A**.5)-focus),
            abs(act+Q-2),abs(theta-(S-P)),abs(dOm1-dOm0-change),
            abs(phase-theta-corr))
    assert (y*y-1)/2>7*P and theta<0 and sig>0
    control=interpolate(table)
    fld=start[:]
    def direct(t,x):
        return model(t,x,control)
    for i in range(n):
        fld=step(direct,i*h,fld,h)
    mismatch=max(abs(x-z) for x,z in zip(fld[:7],X[:7]))
    residual=max(abs(fld[7]),abs(fld[8]))
    print("%5d    %.3e   %.3e    %.3e"% (n,err,mismatch,residual))
    return err,mismatch,residual,theta,P,(y*y-1)/2,sig,act,span,corr

if __name__=="__main__":
    envelope()
    work_identity()
    print("steps    identities   clock replay  pulse residue")
    rows=[run(n) for n in (128,256,512,1024)]
    err,mis,res,theta,P,gain,sig,act,span,corr=rows[-1]
    assert max(err,mis,res)<1e-8
    assert max(err,mis,res)<max(rows[0][:3])/100
    print("Force diagnostic %.10f   integrated kinetic term %.10f"%(theta,P))
    print("Clock charge gain %.10f   signal focusing cost %.10f"%(gain,sig))
    print("Full reduced action %.10f   rescaled duration %.10f"%(act,span))
    print("Sine action correction %.5e"%corr)

# Independent conformal variables for the rounded common controls of
# echo.py at scale 20. These printed constants are not the exact root.
def compare(g,n):
    c=(9.7605302,-5.8769156,15.0915431,-2.7561086,5.9028098)
    duration=.32
    def source(y):
        x=2*y/duration-1
        v=1-x*x
        b=(1,x,2*x*x-1,4*x**3-3*x,8*x**4-8*x*x+1)
        a=(0,1,4*x,12*x**2-3,32*x**3-16*x)
        z=sum(w*f for w,f in zip(c,b))
        dz=sum(w*f for w,f in zip(c,a))
        return z*v**4,2*(dz*v**4-8*x*v**3*z)/duration
    def ode(Y,x):
        from math import sqrt
        A,Q,D,s,w,y,q,p=x[:8]
        ds=w/A
        k=4*pi
        F,FY=source(Y)
        H=(1+cosh(2*s))/2
        L=(k*q)**2*exp(-2*s)/A
        m=p/(A*sqrt(D))
        if g==.5:
            root=sqrt(1+2*L)
            t=.5*(root+1/A)
            v=m/sqrt(t*t+2*m*m)
            h=sqrt(1-2*v*v)
            G=.25*(1-root*h+(1-h)/A)
            ge=.5*h/root
            B=A*t/h
        else:
            B=(1+A)/2
            v=A*m/B
            G=(B*v*v/A-g*L)/2
            ge=g
        dY=y/A
        dq=v*sqrt(D)
        K=k*k*D*ge*exp(-2*s)
        j=D*A*F*cos(q)
        kin=p*dq/2
        sp=K*q*q/2
        src=D*A*F*sin(q)
        dQ=2*(D*(H-A*G)-src+kin)
        dOm=(dQ+y*y/A+2*kin+2*A*ds*ds)/(2*Q)
        dD=D*(2*dOm-Q/(2*A))
        dw=sp-D*sinh(2*s)/2
        dy=D*A*FY*sin(q)
        foc=1/(D*sqrt(A))
        act=-Q*dOm+A*ds**2+y*y/(2*A)+D*(A*G-H)+src
        out=(Q,dQ,dD,ds,dw,dy,dq,j-K*q,kin,sp,j*q/2,
             2*foc*kin,act,foc*(2*kin+y*y/A+2*A*ds**2),
             q*q/B,1/B,src-j*q,D*A*G-kin+sp)
        return [val/dY for val in out]
    vec=[1.,2.,1.,0.,0.,1.,0.,0.]+[0.]*10
    for i in range(n):
        vec=step(ode,i*duration/n,vec,duration/n)
    A,Q,D,s,w,y,q,p,P,S,theta,sig,act,foc,W,delta,src,nl=vec
    gain=(y*y-1)/2
    err=max(abs(act+Q-2),abs(foc+Q/(D*A**.5)-2),
            abs(S-P-theta-p*q/2))
    assert err<1e-9 and max(abs(q),abs(p))<2e-8,(err,q,p)
    assert P>S and gain>0 and sig>0
    return 2*w/y,gain,theta,sig,act,err,(W/(2*P))**.5,delta/pi,src,nl

if __name__=="__main__":
    for g,ref in [(.375,6.362759e-6),(.5,8.999292e-6)]:
        series=[compare(g,n) for n in (512,1024,2048)]
        shear,gain,theta,sig,act,err,r,rmax,src,nl=series[-1]
        assert abs(shear-ref)<2e-11
        assert max(abs(a-b) for a,b in zip(series[-1][:5],series[-2][:5]))<1e-10
        print("Rounded echo g %.3f  shear/clock %.7e  clock charge %.7e"%(g,shear,gain))
        print("  force diagnostic %.7e  signal focusing %.7e  total action %.9f"%(theta,sig,act))
        print("  effective width %.7f  Poincare ceiling %.7f"%(r,rmax))

# Exact root brackets for the sharp small-window cost in Gravity section 5.
# The spherical Bessel recurrence here is used only at rational arguments.
# Enclose sin, cos by Taylor's theorem. Poincare comparison gives spacing
# at least pi, so a grid of width 1/2 finds the first sign change.
def sine_cosine(x):
    assert x>0
    s,c=R(0),R(0)
    term=R(1)
    for j in range(120):
        if j%2:
            s+=term*(-1)**(j//2)
        else:
            c+=term*(-1)**(j//2)
        term=term*x/(j+1)
    return s,c,term

def root_sign(l,x):
    s,c,e=sine_cosine(x)
    # a,b are coefficients in front of sine and cosine in x*j_l(x).
    a,b,u,v=R(0),R(1),R(1),R(0)
    for j in range(l+1):
        z=(2*j+1)/x
        a,b,u,v=u,v,z*u-a,z*v-b
    w=a*s+b*c
    assert abs(w)>(abs(a)+abs(b))*e
    return 1 if w>0 else -1

def ratio(l):
    lo,hi=R(0),R(1,2)
    while root_sign(l,hi)>0:
        lo,hi=hi,hi+R(1,2)
        assert hi<20
    for _ in range(42):
        mid=(lo+hi)/2
        if root_sign(l,mid)>0:
            lo=mid
        else:
            hi=mid
    return lo,hi

if __name__=="__main__":
    print("n     m      sharp small-window cost factor")
    for n in range(1,6):
        m=2*n-2
        a,b=ratio(m-1)
        c,d=ratio(m)
        assert b<c and 4*a*a>4*m*(m+1)
        assert 4*(b*b-a*a)<R(1,10**9)
        assert round(4*a*a,6)==round(4*b*b,6)
        print("%d     %d      %.6f"%(n,m,4*a*a))
