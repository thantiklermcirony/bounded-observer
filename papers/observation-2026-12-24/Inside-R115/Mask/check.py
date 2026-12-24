"""R115 density-history ambiguity. Exact launch checks and a two-pass RK4 replay."""
from fractions import Fraction as Q
from math import exp

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def algebra():
    mu,lam,B,w,c=Q(1,1000),Q(1,2),Q(1,4096),Q(1,3),Q(1,2000)
    d=mu*(1-2*lam*B)-c
    J=20**2+Q(200,23)**2
    assert d+c+2*mu*lam*B==mu
    assert d-2*mu*lam*B*J>Q(38,100)*mu
    assert c*w*(1-Q(23,200)*w)>Q(16,100)*mu
    print("Exact global clock and rest margin (d - 2 mu lambda B J) / mu =", (d-2*mu*lam*B*J)/mu)
    ha,h,kappa=Q(607,1920),Q(1,12),Q(3,2)
    F,L,Z,K,P=Q(1,3),Q(1,4),Q(1,96),Q(89,6000),Q(3,20)
    rho=mu/6+(P**2+F*(K+2*Z*L)+L/5)/2
    assert 2*ha*h+h*h==kappa*rho
    theta=ha+2*h
    E=P**2*L
    dP=-theta*P-F*K/2
    dE=2*L*P*(dP-ha*P)
    det=F*(3*dE+F*Z*P*L*L)+3*F*P*E
    assert det==F*P*L*(6*P*P-6*(theta+ha)*P-3*(P*P+F*K)+F*Z*L)<0
    for eta in [Q(1,100),Q(1),Q(11,3),Q(6),Q(12)]:
        W2=2*K*Q(1,100)/3
        assert -4*eta*E*W2/theta**2<0
        W2b=F*W2/(F+eta*E)
        assert (F+eta*E)*W2b==F*W2
        third=-3*F*P*(W2b-W2)+eta*(3*dE+F*Z*P*L*L)*W2b
        assert third==eta*det*W2/(F+eta*E)<0
        assert -4*third/theta**3>0
        assert kappa*eta*E*W2b>0
    print("Exact launch constraint, cubic and delayed quartic material differences passed")


# Fixed k=0 and k=1 waves, positions divided by the respective launch velocities.
MASS=89/6000
P0=.15
MU=.001
LOAD=.5/4096
H=607/1920
W1,W2=.05,.115
EPS=.01
DATA=(.25,1/3,H,1/12,1/12,1/3,P0,0.,1.,0.,1.,0.)


def material(s,first,second):
    # Endpoint flags choose one-sided second derivatives.
    a,b=max(0.,1-s/W1),max(0.,1-s/W2)
    clock=(MU*LOAD*(a*a+b*b),-2*MU*LOAD*(a/W1+b/W2),
           2*MU*LOAD*(first/W1**2+second/W2**2))
    gas=MU*.5*exp(-s/3)
    cold=MU*(.5-2*LOAD)
    return (cold+gas+clock[0],-gas/3+clock[1],gas/9+clock[2])


def field(y,eta,eps):
    A,B,h,i,j,F,m,x0,v0,x1,v1,t=y
    K=MASS*((1-eps)*v0**2+eps*v1**2)
    W=B*MASS*eps*x1**2
    D=eta*A*W
    P=m/(1+D)
    S=(A*(.2+F/96),F*W,D*P*P)
    return K,W,D,P,S


def rates(y,eta,eps,theta,V,G,fields):
    A,B,h,i,j,F,m,x0,v0,x1,v1,t=y
    K,W,D,P,S=fields
    speed=B*(1-eta*A*P*P/F)
    damp=P-theta
    mrate=-theta*m-.5*F*(1/(96*(V*F)**2)+K-W-A/96)
    g=[-2*A*h,-2*B*i,1.5*(S[0]+G/2)-theta*h,1.5*(S[1]+G/2)-theta*i,
       1.5*(S[2]+G/2)-theta*j,-F*P,mrate,v0,damp*v0,v1,damp*v1-speed*x1,1.]
    return tuple(value/theta for value in g)


def check_state(y,V,u,fields,theta):
    A,B,h,i,j,F,m,x0,v0,x1,v1,t=y
    K,W,D,P,S=fields
    rho=u/V+.5*(m*P+F*(K+W+1/(96*(V*F)**2)+A/96)+A/5)
    assert min(A,B,h,i,j,F,P)>0 and abs(h+i+j-theta)<5e-13
    assert abs(h*i+h*j+i*j-1.5*rho)<3e-13


def trace_derivative(y,dy,eta,eps,fields):
    A,B,h,i,j,F,m,x0,v0,x1,v1,t=y
    K,W,D,P,S=fields
    dA,dB,dF,dm,dx=dy[0],dy[1],dy[5],dy[6],dy[9]
    dW=MASS*eps*(dB*x1**2+2*B*x1*dx)
    dD=eta*(dA*W+A*dW)
    dP=(dm-P*dD)/(1+D)
    return dA*(.2+F/96)+A*dF/96+dF*W+F*dW+dD*P*P+2*D*P*dP


def pair(s,both,eta,eps,diagnose=False):
    # Prescribe theta from the reference. Solve for the material correction.
    y,z,e=both[:12],both[12:24],both[-1]
    theta=sum(y[2:5])
    V=6*exp(s)
    u,du,_=material(s,True,True)
    G=(u+du)/V
    f0,fb=field(y,0.,EPS),field(z,eta,eps)
    dg=(2/3)*(sum(f0[-1])-sum(fb[-1]))
    dy=rates(y,0.,EPS,theta,V,G,f0)
    dz=rates(z,eta,eps,theta,V,G+dg,fb)
    de=V*dg-e
    if not diagnose:
        return dy+dz+(de,)
    check_state(y,V,u,f0,theta)
    check_state(z,V,u+e,fb,theta)
    d2e=e+(2/3)*V*(trace_derivative(y,dy,0.,EPS,f0)-trace_derivative(z,dz,eta,eps,fb))
    return e,de,d2e


def jump(both,eta,eps):
    # Extract the 1/theta coefficient in S' at fixed trace-free rates.
    theta=sum(both[2:5])
    def coefficient(y,eta,eps):
        def value(mult):
            z=list(y)
            for j in (2,3,4):
                z[j]+=(mult-1)*theta/3
            f=field(z,eta,eps)
            dz=rates(z,eta,eps,mult*theta,6*exp(W1),0.,f)
            return trace_derivative(z,dz,eta,eps,f)
        return 2*theta*(value(1)-value(2))
    db=coefficient(both[12:24],eta,eps)-coefficient(both[:12],0.,EPS)
    return -1.5*db*(2*MU*LOAD/W1**2)/theta**3


def step(s,y,ds,rhs):
    def at(v,h):
        return tuple(u+h*d for u,d in zip(y,v))
    a=rhs(s,y,0)
    b=rhs(s+ds/2,at(a,ds/2),1)
    c=rhs(s+ds/2,at(b,ds/2),1)
    d=rhs(s+ds,at(c,ds),2)
    return tuple(u+ds*(i+2*j+2*k+l)/6 for u,i,j,k,l in zip(y,a,b,c,d))


def build_table(eta,eps,N):
    both=DATA+DATA+(0.,)
    table=[]
    def rhs(s,y,_):
        return pair(s,y,eta,eps)
    for n in range(23*N+1):
        s=n/(200*N)
        e,d,d2=pair(s,both,eta,eps,True)
        # Check gas alone and total, both sides of each cutoff.
        bg=.5*MU*exp(-s/3)
        fluids=[(bg+e,-bg/3+d,bg/9+d2)]
        flags=[(n<10*N,n<23*N)]
        if n in (10*N,23*N):
            flags.append((n<=10*N,n<=23*N))
        for m1,m2 in flags:
            u,u1,u2=material(s,m1,m2)
            fluids.append((u+e,u1+d,u2+d2))
        for u,u1,u2 in fluids:
            assert u>0 and 0 < -u1/u < 1 and 0 < (u2-u1)/(u-u1) < 1
        table.append((s,e,d,d2,both[11],both[2],both[14]))
        if n==10*N:
            jump4=jump(both,eta,eps)
        if n<23*N:
            both=step(s,both,1/(200*N),rhs)
    return table,jump4


def forward(eta,eps,table,mask):
    # Free trace. Only a cubic Hermite table of the material is supplied.
    z=DATA
    tgap=hgap=0.
    for row,nxt in zip(table,table[1:]):
        s,a,b=row[:3]
        stop,c,d=nxt[:3]
        ds=stop-s
        mid=(a+c)/2+ds*(b-d)/8
        slope=1.5*(c-a)/ds-(b+d)/4
        Gcorr=(a+b,mid+slope,c+d) if mask else (0.,0.,0.)
        def rhs(q,y,idx):
            V=6*exp(q)
            u,du,_=material(q,True,True)
            G=(u+du+Gcorr[idx])/V
            return rates(y,eta,eps,sum(y[2:5]),V,G,field(y,eta,eps))
        z=step(s,z,ds,rhs)
        tgap=max(tgap,abs(nxt[4]-z[11]))
        hgap=max(hgap,abs(nxt[5]-z[2]))
        if mask:
            assert abs(nxt[6]-z[2])<1e-12
    return tgap,hgap


def replay():
    print("Numerical replay, k=1 share 1/100 at reference. Uniform s steps, cutoffs on nodes.")
    print("eta  launch    max |du|     max |du_s|   max |du_ss|  unmasked dt  masked dHa   jump du_ssss")
    for eta in [1.,6.,12.]:
        for delayed in [False,True]:
            eps=EPS/(1+eta*P0**2*.75) if delayed else EPS
            coarse,j0=build_table(eta,eps,4)
            fine,j1=build_table(eta,eps,8)
            assert abs(j0-j1)<1e-14 and abs(j1)>1e-12
            assert max(abs(a-b) for x,y in zip(coarse,fine[::2])
                       for a,b in zip(x[1:],y[1:]))<2e-12
            raw,_=forward(eta,eps,fine,False)
            fit,anisotropy=forward(eta,eps,fine,True)
            assert raw>1e-12 and fit<1e-13 and anisotropy>1e-12
            extrema=[max(abs(x[n]) for x in fine) for n in (1,2,3)]
            name="retuned" if delayed else "fixed"
            print(f"{eta:2.0f}   {name:8}",*(f"{v:.5e}" for v in [*extrema,raw,anisotropy,j1]))
    print("du denotes the rival minus reference material energy per coordinate volume.")
    print("All masked max |dt| < 1e-13. Node constraints and both sound-speed limits passed.")
    print("The mesh checks are numerical. The small-excitation proof is analytic.")


if __name__=="__main__":
    algebra()
    replay()
    print("PASS")
