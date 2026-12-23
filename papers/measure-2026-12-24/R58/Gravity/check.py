"""Conditional transfer bounds from the recorder's uniform first-write estimates."""
from flint import arb as A, ctx
ctx.prec = 160
pi = A.pi()
T = A("1.27")
start = A("1.23")
width = A(".12")
duration = T-start
mu = A(256)/1575
Q = A(131072)/546975*3
e = Q-mu**2
a, b, c = A(".00001"), A(".000032"), A(".00116")  # U & r, w, v
fdelta = A(".04")*A(".00002304")  # |f chi| <= 1, g(v)=v
amp = (width*T*(1+duration/T+duration**2/(2*T*T))).sqrt()
R2 = (2*a*a+b*b+c*c)*amp**2
dE = 2*e.sqrt()*amp*b + R2
dU = dE/(4*pi**2)
# w charge is identical, U,r,v charges differ by at most T*width*bound.
da, dc = T*width*a, T*width*c
dbeta = da+(2*da**2+dc**2)/2
print("T =",T.str(4), "norm factor",amp.str(10))
print("energy error", dE.str(10), "slope error", (dE/2).str(10))
assert dE/2 < A(".000011")
assert dbeta < A(".00000155")
assert e+dE < A(".70") and 1+mu**2+2*dbeta < A("1.04")
assert 2*(A(".000092")-dE/2) > A(".000162")
# Change induced in the mean metric up to gate exit.
def during():
    energy = ((2*a+4*b)+(2*a**2+b**2+c**2)/2
              + fdelta*(4+b)**2/2)
    # Base w satisfies |w_t +- w_x| <= 4.
    return (T*T-start*start)*width*energy/2

d0 = during()
print("exit metric mean error", d0.str(10), "log-drift error", dbeta.str(10))
assert d0 < A(".000001")
# Finite one-period read compared directly with the unperturbed solution.
u, z = A(8), A(9)
dmean = d0+(z+T)*dE/2+(1/T+1/u)*dU/4+dbeta*(z/T).log()
factor = 1+1/(4*pi*u)
w0 = (e*factor+mu**2/u).sqrt()
dw = amp*b*factor.sqrt()
dall = R2*factor + (2*da**2+dc**2)/u
# The primitive annihilates the constant part of t*delta r_t.
dosc = (w0*dw+amp*a/u.sqrt()+dall/2+z.sqrt()*amp*a*factor.sqrt())/2
diff = dmean+dosc
print("metric difference on [8,9] mean", dmean.str(10), "spatial", dosc.str(10))
print("total pointwise difference",diff.str(10))
assert diff < A(".000132")
# On [8,9] convert back to R57 via a known background:
# ln(rate_base) = ln(rate_receiver)+(t^2-1)/4+ln(t)/2 + delta A.
# Samples use actual t to this accuracy, NOT an entire bin in t.
bins = 8192
etime = A(".000005")
jitter = (A("4.5")+(1+A("0.27"))/8)*etime
rerr = A(".0001")
err = A(".00004414")+(A(".703")/bins+diff+rerr/(1-rerr)+jitter)/A("8.5")
print("finite read error incl gate, timing, sampling and rate", err.str(10))
assert err < A(".000092")
rmin = A(".009")*(-20-A(9).log()/2-diff).exp()
print("rate lower bound over [8,9]", rmin.str(10))
assert rmin>A("6e-12")
# All-station large-time read of [A-(t^2-1)/4]/t.
s=A(100000)
ec=A(".70")
bc=A(".27")
# mean constant from t=T.
Ec = 1+Q/2
Cpos = (Ec/2-A(".25"))*(T*T-1) + ec/(16*pi**2*T)
Cneg = T.log()/4+T*ec/2
assert Cneg < A(".51") and Cpos < A(".51")
point = ((bc*(s/T).log()+A(".51")+ec/(16*pi**2*s)
          +(A("1.04")/s+ec*(1+1/(4*pi*s)))/4)/s
         + amp*a*((1+1/(4*pi*s))/s).sqrt()/2)
print("slope read error t>=100000",point.str(10))
assert point < A(".00004")

# Replace the wound mark by its two real components, each perturbed by a.
k = 2*pi
t0 = A(5)/4
Ep = t0 + 1/(2*t0*k**2)
Sp = pi*k*t0**2/4*((k*t0).bessel_j(1)**2+(k*t0).bessel_y(1)**2)
R2p = R2+a**2*amp**2
dEp = 2*(e.sqrt()*amp*b+(2*Ep).sqrt()*amp*a)+R2p
dUp = dEp/(4*pi**2)
dbp = dbeta+da**2/2
d0p = d0 + ((A(2).sqrt()*A("1.03")-1)*a+a*a/2)*width*(T*T-start*start)/2
print("pair mark slope", Sp.str(20), "slope error", (dEp/2).str(10))
assert Ep < A("1.261") and dEp/2 < A(".000018")
dmp = d0p+(z+T)*dEp/2+(1/T+1/u)*dUp/4+dbp*(z/T).log()
dallp = R2p*factor + (3*da**2+dc**2)/u
dsp = (w0*dw+amp*a/u.sqrt()+dallp/2+(2*Ep).sqrt()*amp*a*factor)/2
dp = dmp+dsp
print("pair metric difference on [8,9]", dp.str(10))
assert dp < A(".000194")
assert Ep*factor/2 < A(".64")
errp = A(".00004414")+(A(".703")/bins+dp+rerr/(1-rerr)
                        +(A(".64")+A("1.27")/8)*etime+A(".00001"))/A("8.5")
mark = t0*t0*t0.log()/2 + Ep/2*(z-t0+(z/t0).log()/(4*pi))
rp = A(".009")*(-mark-A(9).log()/2-dp).exp()
print("pair finite read error", errp.str(10), "rate lower bound", rp.str(10))
assert errp < A(".000092") and rp > A(".000015")
