"""R200. Historical magnetic/electric electron data and moving ion clocks.
The endpoint exclusions use rational bounds. Only the reported decimals
and sensitivity calculations use floating-point arithmetic.
"""
from fractions import Fraction as Q
from math import atanh, sqrt, log, hypot

H = list(map(Q, ("1410.0", "1676.1", "1937.0")))
X = list(map(Q, ("2.671", "3.487", "4.341")))
C = Q("0.00299792458")  # c in cm/s divided by 10^13
Cmax = Q(".003")
dH, dX = Q(1, 3000), Q(".008")
rH, rX = Q(".05"), Q(".0005")

def boxes(i, dx=dX):
    pl, ph = (H[i]-rH)/(1+dH), (H[i]+rH)/(1-dH)
    xl, xh = (X[i]-rX)/(1+dx), (X[i]+rX)/(1-dx)
    return pl, ph, xl/(Cmax*ph), xh/(C*pl)

def moment(b, n=90):
    """H(b)=atanh(b)/b. Geometric bound on positive omitted tail."""
    assert 0 < b < 1
    # All calls here use rational arguments.
    h = sum(b**(2*j)/(2*j+1) for j in range(n))
    return h, h + b**(2*n)/((2*n+1)*(1-b*b))

def fbox(b):
    return tuple(((1+b*b)*h-1)/(2*b) for h in moment(b))

def f(b):
    return ((1+b*b)*atanh(b)-b)/(2*b*b)

p = list(map(float, H))
v = [float(x/(C*h)) for x,h in zip(X,H)]
print("Rogers et al. Table I. Speeds from electric and magnetic readings.")
for i in range(3):
    pl, ph, l, u = boxes(i)
    print(f"Line {i+1}: beta={v[i]:.7f}, enlarged range [{float(l):.7f},{float(u):.7f}]")
    assert 0 < l < v[i] < u < 1
    assert abs(v[i]-[.6318,.6938,.7475][i]) < .0002
print("First line fixes the momentum scale. Next lines withheld from calibration.")
scale = p[0]*sqrt(1-v[0]**2)/v[0]
assert 1729 < scale < 1730
for i in (1,2):
    # Predict XR directly at a measured magnetic rigidity, no rest mass input.
    a = p[i]/hypot(scale,p[i])
    xx = float(C)*p[i]*a
    diff = xx/float(X[i])-1
    print(f"Square-root line {i+1}: predicted XR/1e13={xx:.7f}, recorded {float(X[i]):.4f}, relative {100*diff:+.4f}%")
    assert abs(diff)<.0079
    assert float((X[i]-rX)/(1+dX))<=xx<=float((X[i]+rX)/(1-dX))

# Show that no nonnegative mixture of b and f(b) can do this.
_, high1, low_b, _ = boxes(0)
low3, _, _, high_b = boxes(2)
minimum = low3/high1
print(f"Minimum H3/H1 {float(minimum):.8f}")
for allowance in (Q(0), Q(".00017")):
    l, u = low_b-allowance, high_b+allowance
    ceiling = fbox(u)[1]/fbox(l)[0]
    assert u/l < ceiling < minimum
    print(f"Extra speed allowance {float(allowance):.5f}. Ratio ceiling {float(ceiling):.8f}. Gap about {float(minimum-ceiling):.8f}")

# Width of the electric box at which this endpoint separation is lost.
def gap(dx):
    a = float(boxes(0,dx)[2])
    b = float(boxes(2,dx)[3])
    return float(minimum)-f(b)/f(a)
left, right = .008, .02
assert gap(left)>0>gap(right)
for _ in range(55):
    mid=(left+right)/2
    if gap(mid)>0: left=mid
    else: right=mid
print(f"Classical endpoint inequality stops separating at XR fractional width about {100*right:.5f}%.")

# Drop the independent velocity scale by replacing f(v) with f(v/r).
ll,rr = .75,1.
target = p[2]/p[0]
def ratio(r):
    return f(v[2]/r)/f(v[0]/r)
assert ratio(ll) > target > ratio(rr)
for _ in range(55):
    r=(ll+rr)/2
    if ratio(r)>target: ll=r
    else: rr=r
r = rr
k = p[0]/f(v[0]/r)
assert abs(k*f(v[2]/r)-p[2])<1e-9
ll,rr=v[0],v[2]
for _ in range(55):
    a=(ll+rr)/2
    if k*f(a/r)<p[1]: ll=a
    else: rr=a
pred_x = p[1]*float(C)*rr
assert float((X[1]-rX)/(1+dX)) <= pred_x <= float((X[1]+rX)/(1-dX))
print(f"Freed scale r={r:.7f}. Predicted middle XR/1e13={pred_x:.7f}.")

# R199 quantum model M=K=1, J=1e-8. Rule out b_cl >= 0.99 first.
s = Q(".98")
h0,h1=moment(s,300)
s1, s2 = [((1+s*s)*h-1)/(2*s) for h in (h0,h1)]
gapToEdge = (1-s)**2/2 + (1-s*s)*h1/2 - (1-s)*s1 + Q("5e-9")*h1
assert gapToEdge < Q(".01")
assert high_b < Q(".754") and (1-high_b)**2/2 > gapToEdge
assert Q(".99")-s > Q("2e-8")
_, h99 = moment(Q(".99"),400)
assert Q("1e-8")*h99 < Q(".00017")**2
print(f"Quantum control. Upper edge slack at 0.98 is {float(gapToEdge):.8f}. Speed allowance < 0.00017.")

# Ives-Stilwell. All frequencies in MHz.
nu1, nu2 = 546455143.0, 546474960.7
nua, nup = 384225534.98, 777210326.98
epsilon = sqrt(nua*nup/(nu1*nu2))-1
se = .5*(1+epsilon)*hypot(.43/nu1,.43/nu2,1.6/nua,1.25/nup)
assert abs(epsilon*1e9-1.5)<.051 and abs(se*1e9-2.3)<.051
print(f"Lithium Doppler product. Epsilon {epsilon*1e9:.4f} ppb, diagonal uncertainty replay {se*1e9:.4f} ppb.")
beta = .338
gamma = 1/sqrt(1-beta**2)
chi = atanh(beta)
blind = (1-1/gamma)/beta
assert abs(gamma*(1-blind*beta)-1)<1e-14
print(f"Aligned null axis. Conditional exponent {-log(1+epsilon)/chi*1e9:.4f}e-9, propagated scale {se/(1+epsilon)/chi*1e9:.4f}e-9.")
print(f"Blind cosine {blind:.7f}; opposite-beam worst-direction coefficient {log(gamma):.7f}.")
for j in range(2001):
    u = (j-1000)/1000
    assert max(abs(log(gamma*(1+d*u*beta))) for d in (-1,1))>=log(gamma)-1e-13
print("Hypothetical |log square-root product| <= 5e-9 per beam direction gives |b| <= %.4ge-8."%(5e-9/log(gamma)*1e8))


# Verify the collinear finite-absorption relation on synthetic shells.
def scale(E,p,mu,b):
    return ((E*E-p*p)*(1-b)/(1+b))**((1+b)/2)/(E-mu*p)**b

def absorb(v,mu,b,direction,nu0):
    D=(1-direction*v)/sqrt(1-v*v)
    q=(1-mu*v)/sqrt(1-v*v)
    c0=1.0
    E=c0*q**b*(1/sqrt(1-v*v)+b/((1-b)*q))
    p=c0*q**b*(v/sqrt(1-v*v)+b*mu/((1-b)*q))
    assert abs(scale(E,p,mu,b)-c0)<2e-12
    nu=nu0*q**b/D
    return scale(E+nu,p+direction*nu,mu,b)
count=0
for speed in (.1,.338,.6,.8):
    for mu in (-1,1):
        for b in (-.5,-.1,0.,.15,.6):
            for sign in (-1,1):
                for line in (.001,.1):
                    assert abs(absorb(speed,mu,b,sign,line)-absorb(0.,mu,b,sign,line))<2e-12
                    count+=1
print(f"{count} collinear finite-recoil scale identities passed on synthetic levels.")
