"""RadialEnergy.md. Rational margins and a nonlinear ADM mass check."""
from math import sqrt, exp, log
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Enable assertions.")


def margins():
    k, t = Q(1,1000), Q(32,1000)
    assert t**2 > k
    # exp(x) <= 1/(1-x) for 0 <= x < 1.
    assert 1/(1-Q(7,10)*k) < 1+Q(71,100)*k
    assert Q(34,100)/(1-Q(68,100)*k) < Q(341,1000)
    assert 1/(1-Q(866,1000)*k) < 1+Q(9,10)*k
    assert 1/(1-Q(2248,1000)*k) < 1+Q(23,10)*k
    assert (1+Q(71,100)*k)/(1-Q(68,100)*k) < Q(1002,1000)

    # All quantities below are dimensionless and J(U)=1.
    assert Q(409,1000)**2 > Q(1,6) and Q(71,100)**2 > Q(1,2)
    assert Q(31,100)**2 > Q(3,4)*Q(35,100)**2
    assert Q(1002,1000)*Q(409,1000)+Q(31,100)*t < Q(42,100)
    assert Q(1401,1000)*Q(409,1000)+Q(35,100)*Q(71,100)*t < Q(59,100)
    assert Q(106,100)*Q(409,1000)+Q(35,100)*Q(71,100)*t < Q(45,100)

    # Coefficients multiplying k J^2 in the bag/scalar/surface remainder.
    terms = [
        Q(87,100),
        (Q(71,100)+Q(1001,1000)*Q(59,100)*(2+Q(59,100)*k))/3,
        Q(2),
        2*Q(42,100)*Q(71,100)*t,
        2*Q(35,100)*Q(42,100)*t,
        Q(1001,1000)*Q(42,100)**2,
        Q(35,100)/3,
        Q(53,100)*Q(58,100)*t,
    ]
    assert sum(terms)<4
    assert Q(53,100)**2 > Q(1,36)+Q(1,4)
    assert 3*Q(71,100)+Q(45,100)*t < Q(215,100)
    spring = 2*Q(53,100)*Q(45,100)+Q(215,100)**2/6
    assert spring < Q(125,100)
    assert sum(terms)+spring < 6
    assert Q(58,100)**2 > Q(1,3)
    assert 4*k+Q(58,100)*t < Q(3,100)
    print("Rational estimates checked.")
    print(f"Remainder coefficients, bag {float(sum(terms)):.6f}, "
          f"clocks {float(spring):.6f}, combined {float(sum(terms)+spring):.6f}")
    for kk in (.001,.0001,1e-32):
        loss = 4*kk+.58*sqrt(kk)
        print(f"k={kk:g}: worst-case coercivity loss <= {loss:.9g}, "
              f"form remainder <= {6*kk:.5g}")


def integrate(rhs,start,end,state,n):
    """Standard explicit RK4. Split at the density jump before calling."""
    h=(end-start)/n

    def shifted(vec,derivative,step):
        return tuple(x+step*y for x,y in zip(vec,derivative))

    for j in range(n):
        x=start+j*h
        k1=rhs(x,state)
        k2=rhs(x+h/2,shifted(state,k1,h/2))
        k3=rhs(x+h/2,shifted(state,k2,h/2))
        k4=rhs(x+h,shifted(state,k3,h))
        state=tuple(z+h/6*(a+2*b+2*c+d)
                    for z,a,b,c,d in zip(state,k1,k2,k3,k4))
    return state


def example(n,sigma,amplitude,step=.002):
    """Compare Hessian to exact time-symmetric constraint on a dilation.
    R=4*pi*G=1. The surface follows the label r=1 to 1+eta.
    """
    k=.001
    K,beta=1-sigma,sqrt(sigma)
    assert K>0
    scale=sqrt(k)
    # State: Einstein mass coordinate, lapse log, canonical scalar
    # derivative, normalized enthalpy, normalized trace magnitude.
    def interior(r,state):
        mu,nu,S,V,W=state
        if r==0:
            return 0.,0.,beta*k*W/3,0.,0.
        F=1-2*mu/r
        E,P=k*(W+3*V)/4,k*(V-W)/4
        dmu=K*r*r*(E+F*S*S/2)
        dnu=(mu+K*r**3*(P+F*S*S/2))/(r*r*F)
        dL=(dmu-mu/r)/(r*F)
        dS=beta*k*W/F-(2/r+dnu-dL)*S
        return dmu,dnu,dS,-4*V*dnu,4*beta*S*W

    # Exterior variable z=1/r, S=dphi/dz.
    def exterior(z,state):
        mu,nu,S=state
        F=1-2*z*mu
        dmu=-K*F*S*S/2
        dnu=-(mu+K*z*F*S*S/2)/F
        dL=(mu+z*dmu)/F
        return dmu,dnu,(dL-dnu)*S

    def exterior_start(inner):
        return inner[0],inner[1],-inner[2]

    # Solve for V=W=1 at the edge. Determine the additive constant
    # of nu by a further integration to infinity.
    Vc,Wc=1.,1.
    for _ in range(10):
        init=(0.,0.,0.,Vc,Wc)
        surface=integrate(interior,0.,1.,init,n)
        if max(abs(v-1) for v in surface[3:])<5e-14:
            break
        Vc/=surface[3]
        Wc/=surface[4]
    else:
        raise AssertionError("Background shooting")
    bg=integrate(exterior,1.,0.,exterior_start(surface),n)
    nu_inf=bg[1]
    etas=(0.,-step,step,-step/2,step/2)
    amp=amplitude*scale
    y=.25*scale
    C,kap,m2=1/6,.3,40.

    def coupled_in(r,state):
        deriv=interior(r,state[:5])
        if r==0:
            return deriv+(0.,)*(1+len(etas))
        mu,nu,S,V,W=state[:5]
        dm,dn,dS,_,_=deriv
        nu-=nu_inf
        F=1-2*mu/r
        L=exp(nu)/sqrt(F)
        dL=(dm-mu/r)/(r*F)
        g=amp/(1+r*r)
        gp=-2*r*amp/(1+r*r)**2
        # Eulerian f from the Lagrangian scalar perturbation g.
        f,fp=g-r*S,gp-S-r*dS
        P=k*(V-W)/4
        ell=K*r*(-k*V*r/F+S*f)
        u=3+ell+(dL-3*dn)*r
        d=scale*(u+3*((dn+beta*S)*r+beta*f))
        bulk=F*(fp*fp-2*S*ell*fp)+k*V*u*u/3
        bulk+=4*beta**2*k*W*f*f+2*beta*k*W*ell*f
        bulk-=(1+2*K*r*r*P)*ell*ell/(K*r*r)
        hess=r*r*(L*bulk+C*d*d-2*kap*y*d+m2*y*y)
        trial=[]
        for t,mut in zip(etas,state[6:]):
            a=1+t
            Ft=1-2*mut/(a*r)
            dt=scale*(3*log(a)+3*beta*t*g-.5*log(Ft/F))
            spring=.5*C*dt*dt-kap*t*y*dt+.5*m2*(t*y)**2
            rho=k/4*(a**3*W*exp(4*beta*t*g)+3*V*(Ft/F)**(2/3)/a)
            rho+=sqrt(Ft)*exp(beta*t*g-nu)*spring
            rho+=.5*a*Ft*(S+t*gp)**2
            trial.append(K*r*r*rho)
        return deriv+(hess,)+tuple(trial)

    def coupled_out(z,state):
        mu,nu,S=state[:3]
        deriv=exterior(z,state[:3])
        F=1-2*mu*z
        L=exp(nu-nu_inf)/sqrt(F)
        g=amp*z*z/(1+z*z)
        gp=2*amp*z/(1+z*z)**2
        f,fp=g+z*S,gp+S+z*deriv[2]
        ell=-K*z*S*f
        hess=L*(F*(fp*fp-2*S*ell*fp)-K*S*S*f*f)
        trial=tuple(-.5*K*(1+t)*(1-2*mut*z/(1+t))*(S+t*gp)**2
                    for t,mut in zip(etas,state[4:]))
        return deriv+(-hess,)+trial

    edge=integrate(coupled_in,0.,1.,init+(0.,)*(len(etas)+1),n)
    mu,nu,S=edge[:3]
    boundary=exp(nu-nu_inf)/sqrt(1-2*mu)*k*(
        interior(1.,surface)[1]+beta*S+2*beta*(amp/2-S))
    end=integrate(coupled_out,1.,0.,exterior_start(edge)+(edge[5]+boundary,)+edge[6:],n)
    hess=end[3]
    vals=[m/K for m in end[4:]]
    assert abs(bg[0]/K-vals[0])<1e-14
    center,minus,plus,halfminus,halfplus=vals
    slope=(4*(halfplus-halfminus)/step-(plus-minus)/(2*step))/3
    d2=(4*(halfplus+halfminus-2*center)/(step/2)**2
        -(plus+minus-2*center)/step**2)/3
    return hess,d2,slope,boundary


if __name__=="__main__":
    margins()
    print("Nonlinear ADM mass check, k=0.001; units R=4*pi*G=1.")
    print("sigma   grid   amplitude  Hessian/4pi    mass curvature/4pi  relative error    first derivative/4pi    boundary/4pi")
    for sig,amp in [(0.,0.),(1/80000,1.),(.5,-1.),(.5,1.),(.99,.5)]:
        for grid in ((64,256,1024) if sig==.5 and amp>0 else (512,)):
            hess,d2,slope,edge=example(grid,sig,amp)
            diff=abs(hess-d2)/abs(hess)
            print(f"{sig:8g} {grid:4d}  {amp:6.2f}   {hess:14.10g} {d2:16.10g}     "
                  f"{diff:.4g}          {slope: .5g}             {edge: .5g}")
            assert hess>0
            assert diff<5e-6 and abs(slope)<5e-9
