"""Spherical equilibrium in the scale field and its adjoint. Python 3.10+.

The equations used here are the two radial Euler equations of the proposed
stationary functional. No areal-coordinate pressure or mass equation is used.
Units G=c=1, ε(n)=n+n², conserved particle count, no thin shells.
"""
from math import pi,sqrt
import json


def elastic(nc,h=0.0002,pressure=6.,track=False):
    """Pressure is the coefficient of p in the adjoint source.
    Only pressure=6 is the variational model. Other values are controls.
    """
    gamma=1+2*nc
    def density(y):
        return (gamma*y[0]/y[1]-1)*.5

    def ode(x,y):
        a,b,z,w,l,j=y  # a=ψ b=χ z=−r²ψ' w=r²χ' l=proper distance j=particle count
        n=density(y)
        p=n*n
        e=n+p
        return (-z/x**2,w/x**2,2*pi*x*x*a**5*e,2*pi*x*x*b*a**4*(e+pressure*p),
                a*a,4*pi*x*x*a**6*n)

    def advance(x,y,h):
        def add(y,dy,f):
            return tuple(a+f*b for a,b in zip(y,dy))
        k1=ode(x,y)
        k2=ode(x+.5*h,add(y,k1,.5*h))
        k3=ode(x+.5*h,add(y,k2,.5*h))
        k4=ode(x+h,add(y,k3,h))
        return tuple(a+h*(b+2*c+2*d+e)/6 for a,b,c,d,e in zip(y,k1,k2,k3,k4))

    if nc<=0: raise ValueError("nc must be positive")
    # Central series, ψ(0)=χ(0)=1 by choices of space and time units.
    u=2*pi*(nc+nc**2)/3
    v=2*pi*(nc+(1+pressure)*nc**2)/3
    x=h
    y=(1-.5*u*h*h,1+.5*v*h*h,u*h**3,v*h**3,h-u*h**3/3,4*pi*nc*h**3/3)
    history=[(0.,(1.,1.,0.,0.,0.,0.))]
    while x<10:
        if track: history.append((x,y))
        ny=advance(x,y,h)
        if density(ny)<=0:
            # Root within last step using smooth extension through n=0.
            lo,hi=0.,h
            for _ in range(47):
                mid=(lo+hi)/2
                if density(advance(x,y,mid))>0: lo=mid
                else: hi=mid
            step=(lo+hi)/2
            y=advance(x,y,step)
            x+=step
            break
        x+=h
        y=ny
    else: raise ArithmeticError("No surface found")
    a,b,z,w,l,j=y
    # Match both harmonic exteriors to their respective far-field constants.
    a_inf=a-z/x
    b_inf=b+w/x
    assert a_inf>0 and b_inf>0
    result=dict(R=x*a*a,M=2*z*a_inf,Ns=(b/a)*a_inf/b_inf,Nc=a_inf/b_inf,
                proper=l,baryons=j,iso=x*a_inf**2,
                adjoint_mass=2*w*a_inf**2/b_inf)
    if track:
        history.append((x,y))
        result["profile"]=[dict(r=X*a_inf**2,R=X*Y[0]**2,proper=Y[4],
                 psi=Y[0]/a_inf,N=Y[1]/Y[0]*a_inf/b_inf,n=density(Y)) for X,Y in history]
    return result


def print_results():
    for n in (.02,.08,.2,.4,.8):
        y=elastic(n)
        bad=elastic(n,pressure=0)
        print(f"n={n:.2f} R={y['R']:.10f} M={y['M']:.10f} Ns={y['Ns']:.10f} "
              f"Nc={y['Nc']:.10f} proper={y['proper']:.10f} B={y['baryons']:.10f}")
        print("  exterior mass mismatch",f"{y['adjoint_mass']/y['M']-1:.4g}",
              "without pressure in adjoint",f"{bad['adjoint_mass']/bad['M']-1:.6f}")
        assert abs(y['M']-y['adjoint_mass'])<1.e-8
        assert abs(y['Ns']-sqrt(1-2*y['M']/y['R']))<1.e-8
        assert abs(bad["adjoint_mass"]/bad["M"]-1)>.001


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Use assertions")
    print_results()
