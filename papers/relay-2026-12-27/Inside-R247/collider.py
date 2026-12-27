"""Threshold cross-check, not a new fit. TeV unless marked otherwise."""
from decimal import Decimal as D,getcontext
getcontext().prec=60
m=D('0.51099895')/D(10)**6
def coeff(E):
    y=(2*m/E)**2
    return -y/(2-y)
def speed(k):
    return ((1-k)/(1+k)).sqrt()

for x in ['2.000','2.218','2.500']:
    E=D(x);k=coeff(E);r=speed(k)
    assert abs(E-((E/r)**2+4*m*m).sqrt())<D('1e-50')
    print("Threshold",x,"TeV, kappa %.8g, photon speed minus one %.8g"%(k,r-1))
assert abs(coeff(D('2.218'))/D('-1.06e-13')-1)<D('.005')
k=coeff(D('2.218'))
r=speed(k)
print("Collinear energy slack at hypothetical total energy, setting threshold = 2.218 TeV.")
for x in ['2.000','2.218','2.500']:
    E=D(x)
    residual=E-((E/r)**2+4*m*m).sqrt()
    if abs(residual)<D('1e-45'):residual=D(0)
    print(x,"TeV, signed slack %.8g eV"%(residual*D(10)**12))
# Minimum total removed energy for a pair plus a zero-momentum gap.
for w in [D(0),D('.01'),D('.05'),D('.1')]:
    a=w*D(10)**(-12)
    beta=1-1/(r*r)
    cut=(a+(a*a/(r*r)+beta*4*m*m).sqrt())/beta
    assert abs(cut-a-((cut/r)**2+4*m*m).sqrt())<D('1e-45')
    print("Extra gap %.2f eV requires removed energy >= %.8g TeV"%(w,cut))
print("Model inputs from Amram et al. (arXiv:2312.11307). No event data or detector simulation.")
