"""Independent probabilities, exact ratio and perturbations with finite detuning."""
from fractions import Fraction as F
from math import sqrt, sin, pi
def cross(p):
    x,y,z,t=p
    return (x-y)*(z-t)/((x-z)*(y-t))
def test():
    for E,r in [([1672,1648,1656,1632],F(3,2)),([2172,2064,2148,2040],F(9,2))]:
        errors=[]; deviations=[]
        for g in (1,3,5):
            for delta in (1,7,91,530):
                for rate in (3,80,153):
                    omega=[sqrt(delta**2+4*g*g*x) for x in E]
                    p=[F(1,8)+F(2,3)*F(2*g*g*x,delta**2+rate**2+4*g*g*x) for x in E]
                    assert cross(p)==r*r
                    base=517
                    masses=[base+(omega[0]+k*t)/2 for k in (-1,1) for t in omega[1:3]]
                    ratio=sorted(1/(base/m)-1 for m in masses)
                    a,b,c,d=ratio
                    errors.append(abs((b*c/(a*d))**2-float(cross(p))))
                    assert abs(a+d-b-c)<1.e-13
                    q=[4*g*g*x/o**2*sin(pi*o/(3*omega[0]))**2 for x,o in zip(E,omega)]
                    deviations.append(abs(cross(q)/float(r*r)-1))
        assert max(errors)<1e-7 and max(deviations)>1e-6
        print('48 settings, target',r,'internal ratio',r*r,'sorted external ratio squared within 1e-7')
        print('fixed-time relative cross-ratio discrepancy, largest %.5g'%max(deviations))
        off=[E[0],E[1],E[2],E[3]+1]
        assert F((off[0]-off[1])*(off[2]-off[3]),(off[0]-off[2])*(off[1]-off[3]))!=r*r
    print('PASS unknown affine readout and common scales, clock and rectangle perturbations')
test()
