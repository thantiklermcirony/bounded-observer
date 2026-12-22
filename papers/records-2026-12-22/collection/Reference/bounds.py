"""Leading-order benchmarks. No collider event or likelihood fit."""
from math import pi, sqrt, exp, asin, acosh, hypot, ceil
mh,MZ,GF,s=125.38,91.1876,1.1663787e-5,.23122
cms,down,cap=1.10,.08,1.10
ell=cms-3*down
L=hypot(1,2/pi)
b=sqrt(2+pi**2/4)
eps=6*exp(-2*(1+b))*(b/exp(1)+exp(-2))
r=(mh/4/MZ)**2
pref=GF*MZ**3/(sqrt(2)*pi)
beta=sqrt(1-4*r)
per=pref*beta**3*(sqrt(2)-1)*s/3
outer=pref*beta**3*(1+2*r)/(1-r)*(4*s/3)**2

def loop(m):
    t=(2*m/mh)**2
    f=asin(1/sqrt(t))**2 if t>=1 else (pi/2+1j*acosh(1/sqrt(t)))**2
    return 1.5*t*(1+(1-t)*f)
def proj(y):
    return y.real+2/pi*y.imag

if __name__=='__main__':
    print("CMS comparison floor %.3f, assumed reference cap %.3f"%(ell,cap))
    # Fixed illustrative mass convention, not a running-mass fit.
    ref=sum(map(loop,[172.5,4.18,1.27,.093,.0047,.0022]))
    print("Illustrative reference %.7f %+.7fi, abs %.7f"%(ref.real,ref.imag,abs(ref)))
    assert abs(ref)<=cap
    print("Analytic projection lower bound -%.9f"%eps)
    grid=[mh/4*10**(i/10000) for i in range(-60000,20001)]
    print("Numerical projection minimum %.9f, at/above cutoff %.9f"%
          (min(proj(loop(m)) for m in grid), min(proj(loop(m)) for m in grid if m>=mh/4)))
    assert all(proj(loop(m))>=(-eps if m<mh/4 else 1) for m in grid)
    print("Minimum ordinary extra Z width per unit light kappa %.5f MeV"%(1000*per))
    print("Minimum outer Z width per light quark %.5f MeV"%(1000*outer))
    print("Ordinary families, kappa below mh/4, minimum extra states, extra MeV")
    for g in (3,4,5):
        light=(2*g-L*cap/ell)/(1+eps)
        extra=max(light-5,0.)
        print(g,"%.6f"%light,ceil(extra),"%.5f"%(extra*1000*per))
        if g>=4:assert extra*per>.034
    amp=(2-8*eps)/L
    print("Both outer sectors heavy enough: amplitude floor %.6f, ratio ceiling %.6f"%(amp,cap/amp))
    assert cap/amp<.682 and outer>.101
    # Sensitivity across the displayed comparison range
    print("floor, cap, four-family minimum additional MeV, shifted heavy ratio ceiling")
    for fit in (.73,.80,.86):
        for refmax in (1.10,1.15):
            excess=(8-L*refmax/fit)/(1+eps)-5
            print("%.2f %.2f %.4f %.4f"%(fit,refmax,1000*per*excess,refmax/amp))
