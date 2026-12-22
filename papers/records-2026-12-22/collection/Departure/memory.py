"""Memory.md. Exact checks and a finite closed hierarchy in the early-time regime.
No survey or transfer files are required. Run with Python, NumPy and SciPy.
"""
from fractions import Fraction as Q
from math import log, sqrt, cos, sin
import numpy as np
from scipy.integrate import solve_ivp

A,C,W=0.00080594,0.00033987793462,1.e-7
rd=147.76460497
L=2997.92458
r_gamma=2.4729027417213614e-5*(rd/L)**2
r_rad=r_gamma*(1+7/8*(4/11)**(4/3)*3.044)
c_b=.02237*(rd/L)**2
fnu=1-r_gamma/r_rad


def moments():
    # Leading coefficients per unit input, initial slip, and weighted integrals
    # for three free radiation fractions. The derivation works for any a>0.
    for f in [Q(1,10),Q(5,32),Q(41,100),Q(1)]:
        a=Q(8,5)*f
        z=6+a
        W0=-(4+a)/z
        q0=-1/z
        v0=-a/(3*z)
        u0=-1-W0
        assert -3*W0-2+a*q0==0 and u0==2*q0
        assert -3*v0+a*q0==0 and W0-a*q0==2*u0
        w_i,q_i,v_i=-1-W0,-q0,-v0
        iw=q_i
        iq=(iw-w_i)/a
        iv=v_i+a*iq
        assert -iw+a*iq==-w_i and -iv+a*iq==-v_i
        assert u0/6+iw/3==0 and v0/2-iv==Q(-1,2)
        for n in (2,4,19,31999):
            ell=n*(n+2)
            r=Q(1,ell)
            wr=(2-a)*r/z
            qr=-4*r/z
            vr=(1+a*qr)/3
            assert -3*wr+r+a*qr==-2*qr-r-wr==-3*vr+1+a*qr==0
            # The projected overlap calculation also in adjusted variables.
            assert (u0+3*v0/ell)/6+(iw-3*iv/ell)/3==Q(-1,2*ell)
    print("Indicial coefficients and the order-xi_i^2 projection passed exact checks.")


def comparison():
    print("Imprint case 1: R, f_nu, log frequency",
          "%.10g %.8f %.8f"%(r_rad,fnu,sqrt(8*fnu/5-.25)))
    print("start     b      xi_i      k/H_i    perfect radiation amplitude   irregular coefficient")
    for y in (10600,100000,1000000,2000000):
        for b in (2.5,5.,9.6,30.):
            xi=b/(sqrt(r_rad)*y)
            x=b/sqrt(A/y**2+C*y+r_rad*y**2)
            t=xi/sqrt(3)
            ca=(2*t*sin(t)+(2-t*t)*cos(t))/(2+t*t)
            cb=(2*t*cos(t)+(t*t-2)*sin(t))/(2+t*t)
            amp=sqrt(4+t**4)/(2+t*t)
            assert abs(ca**2+cb**2-amp**2)<1.e-14
            # phi and its log derivative on the actual initial slice
            a1,b1=sin(t)-t*cos(t),cos(t)+t*sin(t)
            assert abs(ca*a1+cb*b1-t**3/(2+t*t))<2.e-14
            assert abs(ca*sin(t)+cb*cos(t)-2*t/(2+t*t))<2.e-14
            print("%7d %5.1f %10.6g %10.6g     %.9f             % .9f"%(y,b,xi,x,amp,cb))


class Hierarchy:
    """Variables (z_n,z_g,z_c,R,d,c,W,Q,V,Y_3,...Y_n); W here is a potential."""
    def __init__(self,n):
        self.n=n
        self.ell=n*(n+2)
        self.b=sqrt(W*self.ell)
        self.j=np.arange(3,n+1)
        self.coeff=self.j*np.sqrt((self.ell+1-self.j**2)/((4*self.j**2-1)*self.ell))
        self.a=8*fnu/5

    def params(self,xi):
        t=xi*sqrt(r_rad)/self.b  # 1/y
        h=r_rad+C*t+A*t**4
        x2=xi*xi*r_rad/h
        Dn=2*(r_rad-r_gamma)/h
        Dg=(2*r_gamma+1.5*c_b*t)/h
        Dc=1.5*(C-c_b)*t/h
        D=Dn+Dg+Dc
        B=3*c_b*t/(4*r_gamma)
        return x2,Dn,Dg,Dc,D,B

    def vector(self):
        return np.zeros(self.n+7)

    def rhs(self,t,state,offset):
        # offset stores the regular center limit. Evolve its small changes directly.
        zn,zg,zc,R=state[:4]+offset
        d,c,w,q,V=state[4:9]
        x2,Dn,Dg,Dc,D,B=self.params(np.exp(t))
        r=R/self.ell
        P=w-3*V/self.ell
        zb=(Dn*zn+Dg*zg+Dc*zc)/D
        zgap=state[0]-state[1]
        zcold=state[0]-state[2]
        eta=(Dg*(zgap+d)+Dc*(zcold-c)-x2*P/3)/D
        un=-w-r-zn+eta
        ug,uc=un-d,un+c
        pi=.8*Dn*q
        grad=x2*(1-3/self.ell)*.8*q/3
        out=np.empty_like(state)
        out[:4]=[-x2*un/3,-x2*ug/3,-x2*uc/3,-x2*V]
        out[4]=(1-D)*d+zgap+B/(1+B)*(eta-zgap-d)-grad
        out[5]=-D*c-eta+grad
        out[6]=-(1+D)*w-D*zb+(3-D)*r+pi-x2*P/3
        out[7]=-2*(D-1)*q+un
        out[8]=-(1+D)*V+R+pi
        if self.n>=3:
            out[7]+=self.coeff[0]*x2*state[9]
            out[9:]=-self.j*(D-1)*state[9:]
            out[9]-=self.coeff[0]*q
            out[10:]-=self.coeff[1:]*state[9:-1]
            out[9:-1]+=x2*self.coeff[1:]*state[10:]
        return out

    def evolve(self,x0,x1,state,offset=0):
        sol=solve_ivp(self.rhs,(log(x0),log(x1)),state,args=(offset,),
                      method="DOP853",rtol=1.e-11,atol=1.e-34,max_step=.25)
        assert sol.success
        return sol.y[:,-1]

    def regular(self,xi,z,R):
        # Analytic center data, with small finite lower endpoint for the numerical check.
        q=-(z+4*R/self.ell)/(6+self.a)
        w=((2-self.a)*R/self.ell-(4+self.a)*z)/(6+self.a)
        u=self.vector()
        u[6:9]=w,q,(R+self.a*q)/3
        for j,dj in enumerate(self.coeff,start=3):
            u[j+6]=-dj*(q if j==3 else u[j+5])/j
        return self.evolve(xi*1.e-9,xi,u,np.array([z,z,z,R]))

    def seeded_difference(self,xi,xend):
        # Actual seed minus growing, centered to avoid subtracting two near-unit z.
        init=-self.regular(xi,1.,0.)
        x2,_,_,_,D,_=self.params(xi)
        init[6]-=1/(1+x2/(3*D))
        return self.evolve(xi,xend,init)/xi**2


def test():
    print("Full finite hierarchy with massless streaming and tightly coupled photons/baryons")
    print("n  xi_i/xi_f   (R_seed-R_reg)/xi_i^2    weighted residual +rod/2    residual / sqrt(ratio)")
    for n in (2,8,18):
        h=Hierarchy(n)
        end=.001
        rod=h.regular(end,0.,1.)
        rod[3]+=1
        for ratio in (1.e-2,1.e-4,1.e-6,1.e-8):
            x=h.seeded_difference(end*ratio,end)
            res=x+.5*rod
            res[4:]*=end**2
            err=max(abs(res))
            print("%2d    %.0e      % .9f                 %.7g               %.7g"%
                  (n,ratio,x[3],err,err/sqrt(ratio)))
            if n==2:
                x2=h.params(end)[0]
                assert abs(3*x[0]+x2*x[7])<1.e-8
            assert np.isfinite(err)
        assert err<.001
    print("All checks passed, including the n=2 conserved combination.")


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Please enable assertions.')
    moments()
    comparison()
    test()
