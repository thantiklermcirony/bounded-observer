"""Period numerical inputs only. The later observational comparisons
are outside this calculation. Unit convention G=c=1 except for angles."""
import math,csv
import numpy as np
from fractions import Fraction as Q

asec=180*3600/math.pi


def deflect(x,mode,n=64):
    # x=m/r0. Set u=r0/r=1-t^2 in the exact static null-ray integral.
    # Subtract the flat integrand before integration to reduce cancellation.
    t,w=np.polynomial.legendre.leggauss(n)
    t=(t+1)/2
    u=1-t*t
    q=1 if mode=="quadratic" else 0
    A=1-2*x*u+q*x*x*u*u
    C=A if mode!="clock_only" else np.ones_like(A)
    F=(1+u)-2*x*(1+u+u**2)+q*x*x*(1+u+u**2+u**3)
    assert np.all(A>0) and np.all(C>0) and np.all(F>0)
    return float(2*np.sum(w*(np.sqrt(A/(C*F))-1/np.sqrt(1+u))))


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    rows=[]
    clocks=[]
    for k in [Q(20445,1000),Q(20255,1000)]:
        alpha=Q(959788,1000)
        small=float(k**2/alpha)
        print("k",float(k),"arcsec; angular radius",float(alpha),
              "leading full",4*small,"leading clock only",2*small)
        x=small/asec
        # Circular-orbit benchmark. The supplied unit is a 365.25-day year.
        year=365.25*86400.
        light_time=float(k)/asec*year/(2*math.pi)
        solar_time=(float(k)/asec)**2*light_time
        assert abs(solar_time/(light_time*float(alpha)/asec)-x)<1e-16
        # Differential roundtrip delay for impact b versus twice b.
        diff=8*solar_time*math.log(2)
        full=4*solar_time*math.log(4/(float(alpha)/asec)**2)
        print("shift ppm",x*1e6,"GM/c^3 us",solar_time*1e6,
              "two-way log term us",full*1e6,"differential us",diff*1e6)
        clocks.append(dict(k=float(k),alpha=float(alpha),year_seconds=year,
             leading_redshift_ppm=x*1e6,solar_time_us=solar_time*1e6,
             logarithmic_term_us=full*1e6,differential_us=diff*1e6))
        for mode in ['standard','clock_only','quadratic']:
            lead=2 if mode=='clock_only' else 4
            for factor in (1.,10.,100.,1000.,10000.):
                z=factor*x
                angle=deflect(z,mode)
                diff=abs(deflect(z,mode,96)-angle)
                assert diff<2.e-14
                if factor==1:
                    assert abs(angle/z-lead)<.00004
                    print(mode,"angle",round(angle*asec,8),"coefficient",round(angle/z,8))
                rows.append(dict(k=float(k),alpha=float(alpha),mode=mode,x=z,
                    numerical_arcsec=angle*asec,leading_arcsec=lead*z*asec,
                    coefficient=angle/z,convergence_rad=diff))
    with open('sky.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    with open('clocks.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(clocks[0]))
        w.writeheader()
        w.writerows(clocks)
    print("PASS  Two quadrature orders. Factor sweeps beyond 1 are synthetic compactness changes.")
