"""R240. Geometry with material area, dynamical transverse rods and clock.
Run python -B gravity.py with SymPy and NumPy. No local imports."""
import numpy as np
import sympy as s
from math import pi, sqrt, exp


def zero(x):
    y=s.simplify(s.expand(x))
    if y != 0:
        raise AssertionError(y)


def geometry():
    u,v,x,w=s.symbols("u v x w",real=True)
    A,P,H,Y=(s.Function(j)(u,v) for j in ('area','shape','sigma','clock'))
    i4=range(4)
    q=(u,v,x,w)
    m=s.exp(2*H)
    g=s.Matrix([[0,m/2,0,0],[m/2,0,0,0],
                [0,0,-A*s.exp(P),0],[0,0,0,-A*s.exp(-P)]])
    gi=g.inv()
    zero(g.det()+m**2*A**2/4)
    G={}
    for i in i4:
        for j in i4:
            for k in i4:
                G[i,j,k]=s.simplify(sum(gi[i,h]*
                    (g[h,j].diff(q[k])+g[h,k].diff(q[j])-g[j,k].diff(q[h]))
                    for h in i4)/2)
    ric=s.Matrix(4,4,lambda a,b: s.simplify(sum(
        G[k,a,b].diff(q[k])-G[k,a,k].diff(q[b])+
        sum(G[k,k,j]*G[j,a,b]-G[k,b,j]*G[j,a,k] for j in i4)
        for k in i4)))
    O=H+s.log(A)/4
    a,T=s.symbols("a T",positive=True)
    # Distinct symbols for F(u), G(v). They are squared signal slopes.
    F=s.Function("F")(u)
    J=s.Function("J")(v)
    rhs=s.zeros(4)
    rhs[0,0]=Y.diff(u)**2+F/A
    rhs[1,1]=Y.diff(v)**2+J/A
    rhs[0,1]=rhs[1,0]=Y.diff(u)*Y.diff(v)
    rhs[2,2]=a+T*s.exp(P)
    rhs[3,3]=a+T*s.exp(-P)
    # Rod stress from differentiating rho(m1,m2) in a diagonal frame.
    m1,m2=s.symbols('m1 m2',positive=True)
    rho=a*(m1+m2)/2+T*s.sqrt(m1*m2)
    zero(m1*rho.diff(m1)+m2*rho.diff(m2)-rho)
    zero(2*rho.diff(m1)-a-T*s.sqrt(m2/m1))
    zero(2*rho.diff(m2)-a-T*s.sqrt(m1/m2))
    D=m*(a*s.cosh(P)+T)/2
    low=A.diff(u)*P.diff(v)+A.diff(v)*P.diff(u)
    evol={A.diff(u,v):D,
          P.diff(u,v):-(low+a*m*s.sinh(P))/(2*A),
          Y.diff(u,v):-(A.diff(u)*Y.diff(v)+A.diff(v)*Y.diff(u))/(2*A),
          H.diff(u,v):-D/(2*A)+A.diff(u)*A.diff(v)/(4*A**2)
          -P.diff(u)*P.diff(v)/4-Y.diff(u)*Y.diff(v)/2}
    def constraint(z,f):
        return A.diff(z,2)-2*O.diff(z)*A.diff(z)+A*(P.diff(z)**2/2+Y.diff(z)**2)+f
    for z,r,f in ((u,v,F),(v,u,J)):
        C=constraint(z,f)
        test=C.diff(r).xreplace({A.diff(z,z,r):D.diff(z)}).xreplace(evol)
        zero(test.rewrite(s.exp))
        evol[A.diff(z,2)]=s.solve(C,A.diff(z,2))[0]
        # Along each null geodesic d/dlambda = exp(-2 sigma) d/dz.
        radius=s.sqrt(A)
        focus=2/m*(radius.diff(z)/m).diff(z)+(radius*(P.diff(z)**2/2+Y.diff(z)**2)+f/radius)/m**2
        zero(focus.xreplace(evol))
    for val in ric-rhs:
        zero(val.xreplace(evol).rewrite(s.exp))
    zero((O.diff(u,v)+D/(4*A)+P.diff(u)*P.diff(v)/4+Y.diff(u)*Y.diff(v)/2).xreplace(evol))
    for j in range(2):
        theta=s.Function("theta")(q[j])
        zero(sum((m*A/2/A*gi[k,l]*theta.diff(q[l])).diff(q[k]) for k in i4 for l in i4))
        zero(sum((m*A/2*gi[k,j+2]*rhs[j+2,j+2]).diff(q[k]) for k in i4))
    wave=sum((m*A/2*gi[k,l]*Y.diff(q[l])).diff(q[k]) for k in i4 for l in i4)
    zero(wave.xreplace(evol))
    print("All 16 Einstein components, two propagated constraints and both affine focusing laws passed")
    print("Rod homogeneity, two label divergences, null signals and clock equation passed")
    # Both longitudinal and transverse field directions are varied in the action.
    U,V,Z=s.symbols("U V Z",positive=True)
    zero((s.diff(-T*U*s.sqrt(1-Z/T),Z)).subs(Z,0)-U/2)
    zero(s.diff(-T*U*s.sqrt(1-Z/T),U).subs(Z,0)+T)


def cum(x,h,axis):
    y=np.moveaxis(x,axis,-1)
    result=np.zeros_like(y)
    result[...,1:]=np.cumsum((y[...,:-1]+y[...,1:])*(h/2),axis=-1)
    return np.moveaxis(result,-1,axis)



def inference():
    a,T,A,F,G,H,d,q,r=s.symbols("a T A F G H d q r",positive=True)
    # e^P = d. q is the derivative of the clock in its own rest frame.
    # Boost independent longitudinal null covectors by reciprocal factors.
    k=s.Matrix([1,-1]); l=s.Matrix([1,1])
    longitudinal=s.diag(q**2,0)+H/A*(F*r**2*k*k.T+G/r**2*l*l.T)
    rx=(T+a/d)/A
    rw=(T+a*d)/A
    zero(longitudinal[0,0]-longitudinal[1,1]-q**2)
    zero(longitudinal[1,1]**2-longitudinal[0,1]**2-4*H**2*F*G/A**2)
    zero((d*rx-rw/d)/(d-1/d)-T/A)
    zero((rw-rx)/(d-1/d)-a/A)
    zero((rx-rw).subs(d,1))
    print("Comoving Ricci capacity test passed with arbitrary boost, clock speed and nonzero shape")


def grid(N,a=1.,T=.5,p=.08,c=.22,train=None):
    L=.25
    h=L/N
    r=np.linspace(0.,L,N+1)
    f=.00025
    l=1/16
    width=1/8
    k=np.clip((r-l)/width,0,1)
    signal=2*pi*f/width*30*k**2*(1-k)**2
    if train is not None: signal=train(r)
    F=signal**2
    mu=sqrt(p*p/2+c*c)
    C=np.cos(mu*r)
    S=np.sin(mu*r)
    I=cum(C*F,h,0)
    J=cum(S*F,h,0)
    U=C+.15*S/mu-(S*I-C*J)/mu
    Ur=-mu*S+.15*C-C*I-S*J
    b=np.array([U,r*p,r*0,r*c])
    d=np.array([Ur,r*0+p,r*0,r*0+c])
    free=b[:,:,None]+b[:,None,:]-b[:,0,None,None]
    du=d[:,:,None]
    dv=d[:,None,:]
    state=free
    for it in range(25):
        A,P,O,Y=state
        Au,Pu,_,Yu=du
        Av,Pv,_,Yv=dv
        e2=np.exp(2*O)/np.sqrt(A)
        D=e2*(a*np.cosh(P)+T)/2
        mixed=np.array([D,-(Au*Pv+Av*Pu+a*e2*np.sinh(P))/(2*A),
                        -D/(4*A)-Pu*Pv/4-Yu*Yv/2,-(Au*Yv+Av*Yu)/(2*A)])
        nextu=d[:,:,None]+cum(mixed,h,2)
        nextv=d[:,None,:]+cum(mixed,h,1)
        nxt=free+cum(nextu-d[:,:,None],h,1)
        error=max(np.max(np.abs(nxt-state)),np.max(np.abs(nextu-du)),np.max(np.abs(nextv-dv)))
        state,du,dv=nxt,nextu,nextv
        if error<2e-14:
            break
    else:
        raise AssertionError("Picard iteration")
    A,P,O,Y=state
    Au,Pu,Ou,Yu=du
    Av,Pv,Ov,Yv=dv
    assert np.all((A>=1)&(A<=1.125))
    assert np.max(np.abs(P))<.045 and np.max(np.abs(O))<.015
    assert np.min(Yu)>.17 and np.min(Yv)>.17
    assert Y[3*N//4,3*N//4]<.084 and Y[-1,-1]>.092
    e2=np.exp(2*O)/np.sqrt(A)
    E=cum(cum(e2,h,0),h,1)[-1,-1]/2
    defect=A[-1,-1]-A[0,-1]-A[-1,0]+A[0,0]
    tv=cum(signal,h,0)[-1]
    if train is not None:
        return state,du,dv,signal,E,defect
    assert abs(tv-2*pi*f*(1-(2/N)**4))<1e-15
    strength=2*signal[:,None]*signal[None,:]/e2
    assert np.max(strength)<.00125
    if T:
        assert T*E>tv**2
        assert defect >= (a+T)*E-2e-13
        def area_int(z):
            return cum(cum(z*e2/2,h,0),h,1)[-1,-1]
        cap=area_int(T-strength)
        shape=area_int(a*(np.cosh(P)-1))
        assert abs(cap-T*E+tv**2)<1e-13
        assert abs(defect-(1+a/T)*(tv**2+cap)-shape)<2e-13
    assert np.max(np.abs(state-state.transpose(0,2,1)))<1e-13
    # Independent centered difference in the two constrained directions.
    uu=(Au[2:]-Au[:-2])/(2*h)
    vv=(Av[:,2:]-Av[:,:-2])/(2*h)
    ru=uu+(-2*Ou*Au+A*(Pu*Pu/2+Yu*Yu)+F[:,None])[1:-1,:]
    rv=vv+(-2*Ov*Av+A*(Pv*Pv/2+Yv*Yv)+F[None,:])[:,1:-1]
    residual=max(np.max(np.abs(ru)),np.max(np.abs(rv)))
    return np.array([defect,Y[-1,-1],E,float(np.max(strength)),residual])



def sharpness():
    # Small endpoint ramps on a sequence of nearly saturated squares.
    a,T,f=1.,.5,.00025
    L0=2*pi*f*sqrt(2/T)
    print("Sharpness sequence, numerical test only")
    print("ramp fraction  initial area   peak S/T  defect/lower bound")
    for eps in (.125,.0625,.03125,.015625):
        A0=1/eps
        L=L0*(1+2*eps)
        n=256
        h=L/n
        u=np.linspace(0,L,n+1)
        r=np.minimum(1,np.minimum(u/L,1-u/L)/eps)
        pulse=2*pi*f/(L*(1-eps))*r**3*(10-15*r+6*r**2)
        assert abs(cum(pulse,h,0)[-1]-2*pi*f)<1e-14
        I=pulse**2
        slope=1+cum(I,h,0)[-1]
        mu=1/A0
        co=np.cos(u*mu)
        si=np.sin(u*mu)
        J=cum(I*co,h,0)
        K=cum(I*si,h,0)
        axis=A0*co+(slope*si-si*J+co*K)/mu
        initial=axis[:,None]+axis[None,:]-A0
        du=-A0*mu*si+slope*co-co*J-si*K
        Au,Av=du[:,None],du[None,:]
        A=initial
        Yu=Yv=mu
        O=0.
        for _ in range(10):
            e2=np.exp(2*O)*np.sqrt(A0/A)
            D=(a+T)*e2/2
            M=-D/(4*A)-Yu*Yv/2
            W=-(Au*Yv+Av*Yu)/(2*A)
            O=cum(cum(M,h,0),h,1)
            A=initial+cum(cum(D,h,0),h,1)
            Au,Av=du[:,None]+cum(D,h,1),du[None,:]+cum(D,h,0)
            Yu,Yv=mu+cum(W,h,1),mu+cum(W,h,0)
        assert np.min(Yu)>0 and np.min(Yv)>0
        strength=np.max(2*pulse[:,None]*pulse[None,:]/(T*e2))
        ratio=(A[-1,-1]-initial[-1,-1])/((1+a/T)*(2*pi*f)**2)
        assert 0<strength<1<ratio
        assert abs(ratio-(1+2*eps)**2)<.002
        print("%.6f        %4d          %.6f    %.6f"%(eps,A0,strength,ratio))


def scan():
    print("Normalized rods, a=1 T=1/2, shear slope .08 and clock slope .22")
    print("N     area defect    clock at exit  quotient area  peak strength  max constraint residual")
    rows=[]
    for n in (32,64,128,256):
        row=grid(n)
        print("%3d   %.10f   %.10f   %.10f   %.10f   %.4e"%(n,*row))
        rows.append(row)
    assert all(.20<new[-1]/old[-1]<.32 for old,new in zip(rows,rows[1:]))
    for p in (-.08,0,.08):
        for c in (.2,.22):
            grid(64,p=p,c=c)
    P0=grid(64,p=0.)
    P1=grid(64,a=1.25,T=.25,p=0.)
    assert max(abs(P1-P0))<1e-13
    print("Two isotropic parameter pairs agree on the grid while threshold differs by two")
    print("Two clock rates and three initial shape slopes passed")
    canonical=grid(128,T=0)
    print("Canonical geometry only, T=0, area defect %.10f (no square-root law at zero T)"%canonical[0])


if __name__=="__main__":
    geometry()
    inference()
    scan()

    sharpness()

