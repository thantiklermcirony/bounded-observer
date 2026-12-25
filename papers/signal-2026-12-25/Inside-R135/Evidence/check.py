"""R135. Exact arithmetic on published inputs, no external data files.

Run with python -B check.py and assertions enabled. See README for units,
references and the hypotheses required to interpret each comparison.
"""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")
def nums(s):
    return tuple(map(F, s.split()))

def corners(function, values, widths):
    assert len(values) == len(widths)
    outputs = [function(*(x+i*w for x,w,i in zip(values,widths,signs)))
               for signs in product((-1,1), repeat=len(values))]
    return min(outputs), max(outputs)

# Cyclotron frequency ratios. E is an electron ratio, not an energy.
P,D,T,E = trap = nums("0.503776367670 1.0070527379117 0.9992316600030 0.00027436518589")
err_trap = nums("17e-12 85e-13 43e-13 58e-14")
# H2+ dissociation to H+p, plus H ionization. Wavenumbers in inverse cm.
nu = F("21379.37")+F("109678.7717")
err_nu = F(".0801")
c = 299792458
h = F("6.62607015e-34")
q = F("1.602176634e-19")
hc = h*c/q  # eV m, for display
B = 100*nu*hc
def fraction(p,d,t,e):
    return (2*p+e-d/t)/6  # defect relative to bare carbon
f = fraction(*trap)
assert f>0
# Direct null value for the effective energy per reference inertia.
def required(p,d,t,e,v):
    return 100*v*hc/fraction(p,d,t,e)
v_trap = trap+(nu,)
s_trap = err_trap+(err_nu,)
lo,hi = corners(required,v_trap,s_trap)
print("MOLECULAR COMPARISON")
print("Hydrogen ion binding %.8f eV" % B)
print("Measured inertia deficit / bare carbon %.12g" % f)
print("Zero offset would require bare-carbon scale %.6f GeV" %
      (required(*v_trap)/10**9))
print("Input box for required scale [%.6f, %.6f] GeV" % (lo/10**9,hi/10**9))
print("Neutral atomic mass or assumed nuclear mass-energy law absent so far.")

# Historical neutral mass differences in u and effective wavelengths in pm.
A,S,Z,L,R,W = nuclear = nums(".00825690198 .00843729682 -.00154828629 .146318275 .143472991 .557341007")
err_nuclear = nums("24e-11 30e-11 40e-11 86e-9 54e-9 98e-9")
P05 = 10**15*F('3.990312716e-10')/c
def cross(a,s,z,l,r,w):
    return (a+z)/(s+z)*(1/r-1/w)/(1/l-1/w)-1
cr = cross(*nuclear)
lo,hi = corners(cross,nuclear,err_nuclear)
assert lo<0<cr<hi
print("NUCLEAR COMPARISON")
print("Si/S relative scale difference %+.6f ppm, input box [%+.6f, %+.6f] ppm" %
      (cr*10**6,lo*10**6,hi*10**6))
# Recoil sensitivity uses laboratory photon wavelengths from Dewey Table VII.
rawD = F(".557671328")
for name,a,l,photons in (
    ("Si",A,L,nums(".35034013 .25128808")),
    ("S", S,R,nums("1.47429265 .52103883 .228730944"))):
    x = a+Z
    y = 1/l-1/W
    raw = sum(1/t for t in photons)-1/rawD
    print("%s trap %.11f u, photon equivalent %.11f u" % (name,x,P05*y))
    print("  1-ratio %+.6f ppm, without recoil adjustments %+.6f ppm" %
          ((1-x/(P05*y))*10**6,(1-x/(P05*raw))*10**6))
    assert abs(1-x/(P05*y))<F('1e-6') and 1-x/(P05*raw)>F('1e-4')


# Independent of the nuclear data and any external mass scale.
# This part requires theoretical energy inputs, see README.
J = F("1.007310263905")
HD = F("131224.6841650")*100*hc
carbon = F("392.09056")+F("489.99320779")
def solve(p,d,t,e,v,j,hd,bc):
    rho = j/4
    a = fraction(p,d,t,e)
    b = (p+d+e)/6-rho*(1+e/3)
    bh = 100*v*hc
    denom = b-(1-rho)*a
    assert denom<0
    K = (hd-rho*bc-(1-rho)*bh)/denom
    shift = (a*K-bh)/2
    assert K>0 and b*K+rho*(bc+2*shift)==hd+2*shift
    # Forward reconstruction in scaled energy units
    Wp,Wd,We = [K*r/6 for r in (p,d,e)]
    Wm = Wd/t
    W4 = K+2*We-bc-2*shift
    Wj = W4*rho
    assert 2*Wp+We-Wm==bh+2*shift
    assert Wp+Wd+We-Wj==hd+2*shift
    return K,shift
vals = v_trap+(J,HD,carbon)
widths = s_trap+(F('20e-12'),F('6e-7')*100*hc,F('.00004022'))
print("JOINT MODEL, one common offset, external binding inputs")
for i,unit,label in [(0,10**9,"K GeV"),(1,1,"offset eV")]:
    x = solve(*vals)[i]
    lo,hi = corners(lambda *z: solve(*z)[i], vals,widths)
    print("%s %+.7f, input box [%+.7f, %+.7f]" % (label,x/unit,lo/unit,hi/unit))
    if i==1: assert lo<0<hi
for shift in nums("-123e-13 -162e-13"):
    alt=vals[:2]+(T+shift,)+vals[3:]
    print("  alternative assignment offset %+.6f eV" % solve(*alt)[1])

# Per-species offsets. A conserved vector survives.
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
assert dot((1,1,-1,-1),(1,1,1,1))==0
molecule=(2,1,-1)
assert dot(molecule,(1,1,1))==2
assert dot(molecule,(1,-1,1))==0    # electric charge
assert dot(molecule,(1,0,2))==0     # proton count
assert dot(molecule,(0,1,1))==0     # electron count
print("Common offset coefficients 0 in each neutral row, 2 in the molecular row.")
print("Sensitivity boxes only. No joint probability or unrestricted offset bound.")
