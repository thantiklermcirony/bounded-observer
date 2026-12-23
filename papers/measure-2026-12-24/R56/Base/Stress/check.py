"""R55 scalar stress action and advanced identity. Python standard library only."""
from fractions import Fraction as F
from math import cos, exp, pi, sin, sqrt
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


def algebra():
    # Off shell after imposing the scalar momentum constraint (nonzero)
    # or lapse constraint (zero). Keep the total derivative terms.
    rng = Random(551)
    for i in range(100):
        b = F(rng.randrange(5,18),5)
        h,K = 1+2/b**3,6/b**3
        for k2 in (0,1,13,97):
            D = -k2/(3*h*b*b)
            f,df,q,dq,g,mu,z,dz,tr,pl = [F(rng.randrange(-30,31),11) for _ in range(10)]
            if not k2:
                z,dz,mu,pl = q,dq,F(0),F(0)
            Q,dQ = q-f,dq-df
            phi = (dz-mu)/h if k2 else (dq+K*Q-g)/h
            R,threeP = 2*h*K*f,2*K*(K*f-df)
            e = 2*h*g
            raw = (dz**2-2*dz*dq-h*h*phi**2+2*h*phi*(dq+K*q)-K*K*q*q
                   +k2*(z*z+2*phi*z)/(3*b*b)-phi*(R+e)
                   +q*(threeP+3*pl)+z*(tr-3*pl))
            # dg3 and dm3 denote (d/dt+3h)G and (d/dt+3h)mu.
            dg3,dm3 = K*g-tr/2-D*mu,-3*pl/2
            edge = -2*K*f*df-2*dg3*z-2*g*dz
            if k2:
                x,dx = z-f,dz-df
                edge += -2*dm3*Q-2*mu*dQ-(h+K)*D*z*z-2*D*z*dz
                reduced = (dx*dx-(dx-mu-K*Q)**2+K*D*z*z+K*K*f*f
                           +2*K*g*z-3*pl*x+2*g*mu)
            else:
                edge += 2*K*Q*dQ
                reduced = (K*f+g)**2
            assert raw==reduced+edge
    print("400 exact rational action identities passed, including zero modes and endpoints.")


def point_obstruction():
    # v+2 log(v) increases. Positive series for 2 log(v) with geometric remainder.
    def interval(v):
        x = (v-1)/(v+1)
        lo = v+4*sum(x**j/j for j in range(1,102,2))
        return lo,lo+4*x**103/(103*(1-x*x))
    assert interval(F(23,10))[1]<4<interval(F(232,100))[0]
    assert interval(F(11))[1]<16
    assert F(132,100)**3<F(23,10)
    assert F(132,100)**2*2/F(432,100)>F(89,100)**2
    assert F(8*11**2,13**3)<F(88,100)**6
    print("Static point-load endpoint inequalities passed.")


def integrate(rhs,t0,t1,n,initial):
    dt = (t1-t0)/n
    state = initial
    for i in range(n):
        t = t0+i*dt
        def add(rate,w):
            return tuple(x+w*y for x,y in zip(state,rate))
        k1 = rhs(t,*state)
        k2 = rhs(t+dt/2,*add(k1,dt/2))
        k3 = rhs(t+dt/2,*add(k2,dt/2))
        k4 = rhs(t+dt,*add(k3,dt))
        state = tuple(x+dt*(a+2*b+2*c+d)/6 for x,a,b,c,d in zip(state,k1,k2,k3,k4))
    return state


def trial(k,n):
    # One normalized real torus harmonic. The signed test load is specified
    # through G and mu. Define trace and longitudinal stress by conservation.
    end = .45
    def data(t):
        v = 3*exp(3*t)-2
        b,h,K = v**(1/3),1+2/v,6/v
        D = -k*k/(3*h*b*b)
        G = .13*cos(4*t)
        dG = -.52*sin(4*t)
        mu = .004*cos(9*t) if k else 0.
        dm = -.036*sin(9*t) if k else 0.
        pl = -2*(dm+3*h*mu)/3
        tr = -2*(dG+(3*h-K)*G+D*mu)
        s = t/end
        W = (4*s*(1-s))**3
        dW = 12*(1-2*s)*(4*s*(1-s))**2/end
        return b,h,K,D,G,mu,pl,tr,W,dW

    def forward(t,q,dq,x,dx,*_):
        b,h,K,D,G,mu,pl,tr,W,dW = data(t)
        ddq = -(2*h-K)*dq+K*D*q-h*G-tr/2
        ddx = -3*h*dx+K*D*x+K*G-1.5*pl if k else 0.
        return dq,ddq,dx,ddx,W*dq,W*(G+D*x),-dW*q

    def backward(t,y,dy,*_):
        b,h,K,D,G,mu,pl,tr,W,dW = data(t)
        B = b*b*h
        ddy = -(2*h-K)*dy+K*D*y-dW/B
        return dy,ddy,-B*(h*G+tr/2)*y,-B*G*dy-k*k*mu*y/3

    b,h,_,_,g,m,*_ = data(0)
    state = integrate(forward,0,end,n,(0.,g,0.,m,0.,0.,0.))
    y,dy,c,d = integrate(backward,end,0,n,(0.,0.,0.,0.))
    angles = (*state[4:],b*b*h*g*y-c,-d)
    return angles[0],max(angles)-min(angles),b*b*h*g*y


if __name__=="__main__":
    algebra()
    point_obstruction()
    print("Single-harmonic RK4, action prefactor set to 1.")
    print("k/(10pi)    forward phase    five-way spread  mesh change   launch term")
    for r in (0,1,sqrt(2),10):
        old = trial(10*pi*r,512)[0]
        angle,spread,launch = trial(10*pi*r,1024)
        assert spread<2e-10 and abs(angle-old)<2e-9
        print(f"{r:8.4f} {angle: .12e}   {spread:.3e}    {abs(angle-old):.3e}  {launch: .7e}")
    print("Agreement compares the clock, constrained wave, work, advanced and flux forms.")
    print("Numerical checks use manufactured conserved sources, not observations.")
