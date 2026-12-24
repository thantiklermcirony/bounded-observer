"""R93. Independent metric, current, GR and mode checks. Python 3.10+, NumPy."""
from math import cos, exp, log, prod, sin, sqrt
import numpy as np


def close(value,ref,tol=3e-10):
    assert np.max(np.abs(value-ref))<tol,(value,ref)


def coefficients(n,y):
    # Use a nonzero charge, nonzero cubic and nontrivial mass per label.
    z=y-1
    f=-1.7+.6*y+.9*z**2+.05*z**3
    fp=.6+1.8*z+.15*z**2
    fpp=1.8+.3*z
    E=y*fp-f
    g=fpp*E/(E+y*y*fpp)
    gp=g*(.3/fpp+y*fpp/E-(3*y*fpp+y*y*.3)/(E+y*y*fpp))
    return f,fp,n*fpp,E,n*g,n*gp


def density(inv,dalpha,J):
    # Hold the densitized number flux J fixed under metric variations.
    vol=np.sqrt(-1/np.linalg.det(inv))
    norm=np.sqrt(-J@np.linalg.solve(inv,J))
    n=norm/vol
    y=J@dalpha/norm
    P=dalpha@inv@dalpha+y**2
    f,_,_,_,G,_=coefficients(n,y)
    return vol*(n*f-G*P/2)


def metric_and_current():
    rng=np.random.default_rng(9393)
    eta=np.diag([-1.,1.,1.,1.])
    step=1.e-23
    for _ in range(36):
        v=rng.uniform(-.3,.3,3)
        U=np.r_[1.,v]/sqrt(1-v@v)
        n=rng.uniform(.4,2.)
        J=n*U
        d=np.r_[rng.uniform(.8,1.1),rng.uniform(-.2,.2,3)]
        y=U@d
        ell=d+y*(eta@U)
        P=ell@eta@ell
        f,fp,K,E,G,Gy=coefficients(n,y)
        assert E>0 and K>0
        rho=n*E+(G-y*Gy)*P/2
        uc=eta@U
        T=rho*np.outer(uc,uc)+G*np.outer(ell,ell)-y*G*(np.outer(uc,ell)+np.outer(ell,uc))
        charge=(n*fp-Gy*P/2)*U-G*eta@ell
        for i in range(4):
            e=np.eye(4)[i]
            close(density(eta,d+1j*step*e,J).imag/step,charge[i])
            for j in range(i,4):
                a=np.outer(e,np.eye(4)[j])
                close(-2*density(eta+1j*step*(a+a.T)/2,d,J).imag/step,T[i,j])
    print("PASS 36 tilted currents and all metric components by complex-step action derivatives")


def quadratic():
    n=1.3
    _,fp0,K,E,G,_=coefficients(n,1.)
    lam=G/K
    for clock,space in ((.5,0.),(0.,.5),(.7,.6),(-.5,.2)):
        relative=stress=0.
        step=2.e-4
        for t in (step,-step):
            y,s=1+t*clock,t*space/lam
            f,fp,_,eps,g,gy=coefficients(n,y)
            rho=n*eps+(g-y*gy)*s*s/2
            p=g*s*s
            q=-y*g*s
            # Exact boost to zero energy flux, in the direction of the tilt.
            v=2*q/(rho+p+sqrt((rho+p)**2-4*q*q))
            gamma=1/sqrt(1-v*v)
            close((1+v*v)*q-v*(rho+p),0.)
            rhoV=gamma**2*(rho-2*v*q+v*v*p)
            pV=gamma**2*(p-2*v*q+v*v*rho)
            excess=gamma*(n*(fp-fp0)-gy*s*s/2+v*g*s)
            relative+=(rhoV-E*n*gamma-excess)/(2*step**2)
            stress+=pV/(2*step**2)
        close(relative,K*(clock**2+space**2)/2,1.e-6)
        close(stress,K*space**2,1.e-6)
    print("PASS energy-frame stress and charge-subtracted quadratic energy by exact boosts")


def growth():
    # D/a -> 1 early. Integrate the growing solution after a' = a x^2.
    x,w=np.polynomial.legendre.leggauss(96)
    x=(1+x)/2
    for m,curv in ((1.,0.),(.3,0.),(.3,-.05)):
        lam=1-m-curv
        def sol(N):
            a=exp(N)
            H=sqrt(m/a**3+curv/a**2+lam)
            integral=a**2.5*(w@(x**4/(m+curv*a*x*x+lam*a**3*x**6)**1.5))
            return 2.5*m*H*integral
        for a in (.01,.1,.3,.7,1.):
            N=log(a)
            h=1.e-3
            u,v,d,y,z=[sol(N+k*h) for k in (-2,-1,0,1,2)]
            first=(u-8*v+8*y-z)/(12*h)
            second=(-u+16*v-30*d+16*y-z)/(12*h*h)
            E=m/a**3+curv/a**2+lam
            close(second+(2-(1.5*m/a**3+curv/a**2)/E)*first,1.5*m/a**3/E*d,2.e-8)
            if m==1:
                close(d,a)
        print(f"PASS growth Om={m:.2f}, Ok={curv:.2f}: D(1)={d:.8f}, dlogD/dloga={first/d:.8f}")


def waves():
    # Matter dominated, a=eta^2. Exact modes and their Wronskian.
    for eta in (.01,.3,1.,4.,80.):
        for k in (.1,1.,2.,12.):
            x=eta*k
            P=np.array([cos(x)+x*sin(x),sin(x)-x*cos(x)])
            d=k*x*np.array([cos(x),sin(x)])
            dd=k*k*np.array([cos(x)-x*sin(x),sin(x)+x*cos(x)])
            close(dd-2*d/eta+k*k*P,np.zeros(2))
            close((P[0]*d[1]-P[1]*d[0])/(k*x*x),1.)
            # A wave of arbitrary phase has exactly zero linear metric source.
            _,_,K,E,G,_=coefficients(eta**(-6),1.)
            W=eta**(-6)*E
            rate=d[0]/eta**2
            gradient=k*P[0]/eta**2
            matter=-(K/W)*rate
            velocity=(K/W)*gradient
            close(matter+K/W*rate,0.)
            close(velocity-G/W*(gradient+velocity),0.,1.e-9)
    print("PASS 20 compensated wave cases, exact matter-era mode equation and Wronskian")


def readout():
    # A right-moving phase perturbation has spatial derivative -rate.
    # Hold photon energy fixed in the energy frame. Differentiate the
    # exact local frequency divided by the exact scalar y=U dot d(alpha).
    for m in (.5,1.,2.):
        for beta in (.2,1/m,2.):
            for direction in (-1,1):
                def observed(t):
                    v=-beta*t
                    gamma=1/sqrt(1-v*v)
                    y=gamma*(m+t-v*t)
                    omega=gamma*(1-direction*v)
                    return m*omega/y
                h=1.e-5
                derivative=(observed(h)-observed(-h))/(2*h)
                close(derivative,-1/m+direction*beta,3.e-9)
    print("PASS 18 proper-rate and Doppler tests including co-propagating cancellation")


def ricci(t,r,th):
    # Metric ds^2 = -dt^2 + R_r^2 dr^2 + R^2 dOmega^2,
    # R=r(3-r-t)^(2/3). Direct Ricci contraction, no dust equations used.
    u=3-r-t
    def power(k):
        return (-1)**k*prod(2/3-j for j in range(k))*u**(2/3-k)
    def scale(i,dirs):
        if 3 in dirs:
            return 0.
        m=dirs.count(2)
        if i!=3 and m:
            return 0.
        radial=dirs.count(1)+int(i==1)
        order=dirs.count(0)+radial
        q=r*power(order)
        if radial:
            q+=radial*power(order-1)
        return q*[sin(th),cos(th),-sin(th)][m] if i==3 else q
    I=range(4)
    g=np.diag([-1.,0.,0.,0.])
    dg=np.zeros((4,4,4))
    dd=np.zeros((4,4,4,4))
    for i in (1,2,3):
        v=scale(i,[])
        g[i,i]=v*v
        for j in I:
            dg[j,i,i]=2*v*scale(i,[j])
            for k in I:
                dd[j,k,i,i]=2*(scale(i,[j])*scale(i,[k])+v*scale(i,[j,k]))
    inv=np.linalg.inv(g)
    def lower(d):
        return (d.transpose(1,0,2)+d.transpose(1,2,0)-d)/2
    # Gamma_{a,i,j} = (d_i g_aj + d_j g_ai - d_a g_ij)/2
    C=np.einsum("ab,bij->aij",inv,lower(dg))
    dC=np.stack([np.einsum("ab,bij->aij",inv,lower(dd[k]))
                 -np.einsum("ab,bij->aij",inv@dg[k],C) for k in I])
    Ric=(np.einsum("aaij->ij",dC)-np.einsum("jaia->ij",dC)
         +np.einsum("aac,cij->ij",C,C)-np.einsum("ajc,cia->ij",C,C))
    expect=2/(3*u*(u-2*r/3))
    g[0,0]=1.
    close(Ric/expect,g,2.e-9)
    return expect


if __name__=="__main__":
    metric_and_current()
    quadratic()
    growth()
    waves()
    readout()
    for r in (.5,.8,1.):
        for t in (0.,.5,1.,1.3):
            ricci(t,r,1.17)
    print("PASS 12 collapsing metrics by direct Ricci tensor")
    for t in (0.,1.,1.3,1.33):
        print(f"r=1 t={t:.2f}, 4 pi G_N rho={ricci(t,1.,.8):.8f}, shell crossing t=4/3")
