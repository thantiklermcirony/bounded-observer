"""R66. Algebraic and nonlinear launch tests for the pointwise constrained sector."""
from math import cos, cosh, sin, sinh, sqrt
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root

# Closed-form jets use u = epsilon^2.
M,M1,D,D1,D2=F(19,16),-F(49,128),F(51,512),-F(9,32),F(9,16)
P=M-D
l=(D1-D/3)/P
l1=(D2-D1/3+D/3-l*(M1-D1))/P
c=l1+l*l+(M1/M+F(2,3))*l
assert P==F(557,512) and l==-F(161,557) and c==F(83582231,141473544)
assert 3*(c-F(3,2)/(4096*P))+l*(F(39,32)+F(3,64))>1
print('Transverse sector, rational jet margin > 1 over 0 <= epsilon <= 1/8, |bias| <= 1.')

# Flat initial metric, y-angle wave with normal velocity v, x propagation.
# Kyy=Kzz=T. Momentum equations (-2T)'=-v u', Kxy'=-e v.
for e in [1/4,1/8,1/32]:
    for A in [1/64,1/8]:
        H=sqrt((1+2*e**2)/3)
        for x in np.arange(257)*(2*np.pi/257):
            u=A*cos(x)
            ux=-A*sin(x)
            v=A*cos(x)
            W=-e*A*sin(x)
            T=-H+u*u/4
            rho=1+2*e*e+(ux**2+v**2)/2
            S=(rho-T*T+W*W)/(2*T)
            K=np.array([[S,W,0.],[W,T,0.],[0.,0.,T]])
            assert abs((K.trace()**2-(K@K).trace())/2-rho)<1e-14
            assert abs(-2*(u*ux/2)+v*ux)<1e-14 and abs(-e*A*cos(x)+e*v)<1e-14
print('1,542 flat-slice standing-wave samples satisfy the Hamiltonian and momentum constraints.')

def material(V,e,beta):
    F=(2-V)**3
    s=V-1
    return 15/16+F/16+s*s/256,3*(F/16+1/256),1.5*beta*e**4*F*s*s

def launch(e,K,beta):
    # V as coordinate, u=sigma/e, v=P/e. All winding profiles have the same launch.
    f,g={-1:(cosh,sinh),0:(lambda s:1.,lambda s:0.),1:(cos,lambda s:-sin(s))}[K]
    def rhs(V,z):
        x,p,u,v=z[:3],z[3:6],z[6],z[7]
        U,S,b=material(V,e,beta)
        W=e**2*V**(4/3)*np.exp(-2*x)*np.array([f(e*u)**2,1.,1.])
        D=V*(U+S*(x@x)/2+b*x[0])+(p@p+e**2*v*v+sum(W))/2
        s_force=-e*V**(4/3)*np.exp(-2*x[0])*f(e*u)*g(e*u)
        force=W-W.mean()-V*S*x-V*b*np.array([2.,-1.,-1.])/3
        return np.r_[p,force,v,s_force]/(V*np.sqrt(3*D))
    def clock(V,z):return z[6]-1/8
    clock.terminal=True
    o=solve_ivp(rhs,[1,2],np.r_[np.zeros(7),1.],events=clock,
                max_step=.02,rtol=3e-13,atol=1e-15,method="DOP853")
    assert o.success and len(o.t_events[0])==1
    V=o.t[-1]
    x,p,u,v=o.y[:3,-1],o.y[3:6,-1],o.y[6,-1],o.y[7,-1]
    assert abs(u-1/8)<1.e-13
    assert e*v/V>e/2 and 1<V<2
    return V,V**(1/3)*np.exp(x),e*v/V,f(e*u)**2

def elastic(e,beta,a,v):
    B=(np.diag(a**(-2)) if a.ndim==1 else a)-np.outer(v,v)
    h,R=np.linalg.eigh(B)
    assert min(h)>0
    m=1/np.sqrt(h.prod())
    assert 1<m<2
    lm=np.log(h)
    X=R@np.diag(-.5*(lm-lm.mean()))@R.T
    U,S,b=material(m,e,beta)
    E=U+S*np.sum(X*X)/2+b*X[0,0]
    d=2-m
    s=m-1
    Ev=-3*d**2/16+s/128-9*d*d/32*np.sum(X*X)+1.5*beta*e**4*(2*d**3*s-3*d**2*s*s)*X[0,0]
    Ex=S*X+b*np.diag([2.,-1.,-1.])/3
    # Divided difference of log is stable even with a repeated eigenvalue.
    H=(h[:,None]-h[None,:])/h[None,:]
    G=np.divide(np.log1p(H),H,out=np.ones_like(H),where=H!=0)/h[None,:]
    J=(E-m*Ev)*np.diag(1/h)-G*(R.T@Ex@R)
    J=R@J@R.T/m
    assert np.min(np.linalg.eigvalsh(J))>.5
    p=J@v
    return p,E/m+v@p,J,E/m

print('Intrinsic-clock impulse, nonlinear material momentum and normal energy checks')
print('epsilon    range of V at trigger      signed speed gaps divided by epsilon^3, K = -1, 0, +1')
for e in [1/8,1/16,1/32,1/64]:
    gaps=[]; vols=[]
    for K in [-1,0,1]:
        for beta in [-1,0,1]:
            V,a,u,Fx=launch(e,K,beta)
            vols.append(V)
            rho0=elastic(e,beta,a,np.zeros(3))[1]
            for weight in [.125,.5,1.]:
                d=e*weight/8
                kick=np.array([d,0.,d])
                target=-e*kick
                fun=lambda v:elastic(e,beta,a,v)[0]-target
                res=root(fun,target,tol=1e-11)
                assert max(abs(fun(res.x)))<1e-13
                p,rho,_,_=elastic(e,beta,a,res.x)
                assert abs(2*(rho-rho0))<=e**2/64
                chi=kick/np.array([Fx,1.,1.])
                assert max(abs(e*kick+p))<1e-13
                v2=u*u-kick@chi-2*(rho-rho0)
                assert v2>=3*e**2/16
                assert abs(.5*v2+.5*kick@chi+rho-(.5*u*u+rho0))<1e-14
                assert abs(chi[2]/chi[0]-Fx)<1e-14
                if weight==1 and beta==0:gaps.append((chi[0]-chi[2])/e**3)
    assert gaps[0]<-1/2048 and gaps[1]==0 and gaps[2]>1/2048
    print('1/%-3d       %.7f to %.7f     '%(round(1/e),min(vols),max(vols))+'  '.join('%+.8f'%g for g in gaps))
print('108 finite impulses checked across 36 incoming histories. Floating point, no detector noise model.')

def pulse(r):
    x=32*r-4
    if x<=0 or x>=1:return 0.,0.
    w=np.exp(4-1/(x*(1-x)))/2
    return w,32*w*(1-2*x)/(x*(1-x))**2

def plateau(e,K,beta):
    f,g={-1:(cosh,sinh),0:(lambda s:1.,lambda s:0.),1:(cos,lambda s:-sin(s))}[K]
    # Incoming metric, mixed expansion tensor, scaled scalar momentum.
    def rhs(V,z):
        x,p,u,v=z[:3],z[3:6],z[6],z[7]
        U,S,b=material(V,e,beta)
        W=e**2*V**(4/3)*np.exp(-2*x)*np.array([f(e*u)**2,1.,1.])
        D=V*(U+S*(x@x)/2+b*x[0])+(p@p+e**2*v*v+sum(W))/2
        force=W-W.mean()-V*S*x-V*b*np.array([2.,-1.,-1.])/3
        return np.r_[p,force,v,-e*V**(4/3)*np.exp(-2*x[0])*f(e*u)*g(e*u)]/(V*np.sqrt(3*D))
    def clock(V,z):return z[6]-1/8
    clock.terminal=True
    o=solve_ivp(rhs,[1,2],np.r_[np.zeros(7),1.],events=clock,
                max_step=.02,rtol=3e-13,atol=1e-15,method="DOP853")
    assert o.success and len(o.t_events[0])==1
    V=o.t[-1]
    x,p,u,v=o.y[:3,-1],o.y[3:6,-1],o.y[6,-1],o.y[7,-1]
    h=np.diag((V**(1/3)*np.exp(x))**2)
    rate=1/rhs(V,o.y[:,-1])[6]*v/V
    T=np.diag((p+rate/3)/V)
    m=np.array([1.,0.,1.])
    y0=np.r_[h.ravel(),T.ravel(),v,0.,np.zeros(6)]
    def step(r,z,test=False):
        h=z[:9].reshape(3,3)
        T=z[9:18].reshape(3,3)
        P,L=z[18:20]
        U,Y=z[20:23],z[23:26]
        V=sqrt(np.linalg.det(h)); inv=np.linalg.inv(h)
        a=f(r*e); b=g(r*e)
        F=np.array([a*a,1.,1.])
        w,wp=pulse(r)
        # Reduced angle velocities, material label velocities from nonlinear momentum.
        vel=m*L/(V*F)
        mom=-e*e*m*L/V
        vY=mom.copy()
        for _ in range(4):
            py,E,J,E0=elastic(e,beta,inv,vY)
            if max(abs(py-mom))<1e-14:break
            vY=np.linalg.solve(J,mom)
        assert np.max(abs(py-mom))<1e-13
        Q=m@(U-Y)
        matter=inv@J-E0*np.eye(3)
        drive=e**2*w*Q
        stress=inv@np.diag(e**2*F)+matter+np.eye(3)*((E-matter.trace())/2-drive)
        dT=stress-T.trace()*T
        ds=V*(e*a*b*(vel[0]**2-inv[0,0])+wp*Q)
        if test:
            assert np.max(abs(h-h.T))<1.e-10
            assert np.max(abs(h@T-T.T@h))<1.e-10
            rho=E-drive+e**2*((P/V)**2+F@(vel**2+inv.diagonal()))/2
            err=abs((T.trace()**2-(T@T).trace())/2-rho)
            assert err<1e-9 and P>0.8 and V<2 and max(abs(e*(U-Y)))<.1
            return V,L/V,(vel[0]-vel[2])/e**2,err
        return V/P*np.r_[(2*h@T).ravel(),dT.ravel(),ds,V*w,vel,vY]
    r1=3/16
    o=solve_ivp(step,[1/8,r1],y0,rtol=5e-12,atol=1e-14,method='DOP853',max_step=1/1024)
    assert o.success
    vals=[step(r,z,True) for r,z in zip(o.t,o.y.T)]
    V,l,gap,_=vals[-1]
    assert abs(gap-l*(1/f(e*r1)**2-1)/e**2)<1e-12
    return V,l,gap
print('Smooth pulse plateau with a full homogeneous metric, testing the constraints at accepted steps')
print('K   bias     epsilon        V_read      speed3 / epsilon   (speed1-speed3) / epsilon^3')
for e in (1/8,1/32):
    for K,beta in [(-1,1),(0,-1),(1,0)]:
        V,l,gap=plateau(e,K,beta)
        print('%2d    %2d         1/%-2d       %.7f   %.9f         %+.10f'%(K,beta,round(1/e),V,l,gap))
        assert l>.004 and (gap==0 if K==0 else K*gap>1e-4)
print('Smooth pulse checks cover the homogeneous core, without the transition region or a detector.')
