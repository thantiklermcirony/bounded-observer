"""Finite check. Synthetic population data, no upstream or apparatus data."""
from math import atan, pi, hypot, cos, sqrt, log
from fractions import Fraction as F


def point(law,l,u):
    z=y=0
    for d,r,p in law:
        weight=p*l/((d-u)**2+r*r+l*l)
        z+=l*weight
        y+=r*weight
    return z,y


def scan(law,l,L,U):
    x=y=0
    for d,r,p in law:
        a=hypot(r,l)
        k=p*(atan((U-d)/a)-atan((L-d)/a))/(pi*a)
        x+=l*k
        y+=r*k
    return x,y


def main():
    # Opposite ends of an oriented difference spectrum, with equal endpoint mass.
    # This is the R420 two-energy distribution. The stop rate jumps for D>0.
    law=[(d,F(1,5) if d<=0 else F(5),F(p,8))
         for d,p in zip(range(-2,3),[1,2,2,2,1])]
    a,b=point(law,1,-1)
    c,d=point(law,1,2)
    det=abs(a*d-b*c)
    assert det>F(23,1000)
    # Each measured component has a possible additive error e.
    e=F(1,100)
    # For all real boxes around exact data. A rank-one explanation is impossible.
    gap=det-e*(abs(a)+abs(b)+abs(c)+abs(d))-2*e*e
    assert gap>0
    print('Two detunings. Exact determinant',det,'minimum magnitude under 0.01 component errors >',round(float(gap)-1e-8,8))
    # Directional integral example. Fixed target l=r=1. Uniform random detunings.
    near=[(-1,1,.49),(1,1,.49),(1000,7,.02)]
    ideal=scan(near,1,-100,100)
    lower=sum(ideal)/sqrt(2)
    upper=(1-lower)/(1-cos(pi/6))
    assert .02<upper<.22
    print('Scan mean %.6f. Ideal upper bound %.6f for 30-degree outlier probability.'%(lower,upper))
    # Distribution-free one-sided concentration for a separately specified experiment.
    n=10**9
    eta=(400/pi)*sqrt(log(100)/(2*n))
    assert eta<.0062
    print('At 1e9 trials with one tilted pointer axis, 99 percent one-sided directional allowance %.7f.'%eta)
    full=scan(near,1,-float('inf'),float('inf'))
    # Bypass denominators only for the independent check of the analytic integral.
    exact=sum(p/hypot(1,r) for d,r,p in near)
    assert abs(full[0]-exact)<1.e-12
    assert abs(full[1]-sum(p*r/hypot(1,r) for d,r,p in near))<1.e-12
    print('Full directional sum matches the rate mixture after removing detuning.')


if __name__=='__main__':
    main()
