"""Six massive fields, local readout and reaction bounds. Python standard library."""
from fractions import Fraction as Q
from math import factorial, prod, sqrt, pi

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def q(x):
    return Q(str(x))


def atan_part(x, last):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(last+1))


# Outward bounds from Machin's identity and the alternating series.
assert 16*atan_part(Q(1,5),3)-4*atan_part(Q(1,239),0) > q(3.14159)
assert 16*atan_part(Q(1,5),4)-4*atan_part(Q(1,239),1) < q(3.1416)
pi_hi = q(3.1416)
n = 6
z = [Q(j*(j+1),42) for j in range(1,n+1)]
c = [prod(u/(u-t) for u in z if u != t) for t in z]
for k in range(n):
    assert sum(a*t**k for a,t in zip(c,z)) == int(k == 0)
assert sum(a/t for a,t in zip(c,z)) == 36
H = sum(abs(a)/t for a,t in zip(c,z))
budget = Q(1,8)
eps2 = [budget*abs(a)/(t*H) for a,t in zip(c,z)]
assert H == q(66.9) and sum(eps2) == budget
unscaled = sum((a/t)**2/b for a,t,b in zip(c,z,eps2))
assert unscaled == H**2/budget and (8*pi_hi)**2*unscaled < 4756**2
print("Squared mass   coefficient   squared coupling   coupling     weight")
for t,a,b in zip(z,c,eps2):
    print("%12s %13s %18s   %.8f %11.4f" %
          (t,a,b,sqrt(b),8*pi*float(a/t)/sqrt(b)))
print("Moments 0 through 5 verified. Weight norm %.6f" % (8*pi*sqrt(unscaled)))

# Enlarge the windows and the ball as in Autonomous-Reader/Bound.md.
lam = Q(1,10**6)
radius, length = q(1.01), q(1.03)
vol = 4*pi_hi*radius**3*length/3
St, Sr, Dt, Dr = map(q, (5.2,2.6,398,441))
assert vol*St < 24 and vol*length < q(2.15)**2
assert q(2.9)-q(1.51) > radius+Q(1,4)
rem = prod(z)*Q(9,4)**n/(factorial(n)*factorial(n+1))
err = Q(6,10**7)
assert 24*rem < err
print("Uniform interpolation allowance / x^2 %.10e" % (24*rem))
single_z_max = err/24/Q(45,64)
assert (8*q(3.14159))**2/(single_z_max**2*budget) > 1990000000**2
print("Single-mass necessary upper bound on squared mass for the same")
print("pointwise kernel tolerance %.10e" % single_z_max)

# Bound sinh(1.51)/1.51 by a rational tail.
a = q(1.51)
sinhc = sum(a**(2*k)/factorial(2*k+1) for k in range(6))
sinhc += a**12/factorial(13)/(1-a*a/(14*15))
assert sinhc < q(1.43)
amp = 1+budget*q(1.43)
early, slab = q(.131), q(.776)
assert q(.51)**2/2 < early
assert q(.51)*a-q(.51)**2/2+q(.52)**2/2 < slab
assert slab*Dt*amp*lam < q(.05) and slab*Dr*lam < q(.05)
cone = q(1.041)
assert length*radius < cone
tail = length*radius**3/6
assert cone+tail < q(1.22)
assert (cone+budget*q(1.22))*St*lam < q(.01)
assert cone*Sr*lam < q(.01)
# The time derivative of the interior tail adds a boundary and a volume term.
dtB = cone*Dt+(length+length*radius**2/2+tail)*St
dtT, dtR = cone*Dt+length*St, cone*Dr+length*Sr
assert dtB < 425
assert lam**2*(dtT**2+dtR**2+budget*dtB**2) < q(.001)**2
gradS = (cone+budget*q(1.22))*Dt
assert lam**2*((dtT+budget*dtB)**2+dtR**2+gradS**2+(cone*Dr)**2)<q(.002)**2
print("Through t=4, scaled velocity bounds T %.5f, R %.5f, B/epsilon %.5f" %
      (dtT,dtR,dtB))

# Use the earlier inverse, label-source, projection and transfer estimates.
gain = q(1.42)*q(1.34)*(early+slab)*(8*St*amp+q(5.2)*Sr)
dg = slab*(q(6.3)*St*amp+q(3.15)*Sr)
diff = q(2.15)*q(2.2)*dg
extra = q(2.15)**2*((1+budget)*St**2+Sr**2)/2
assert gain < 110 and diff < 172 and extra < 86
print("Coefficients of x^2 in gain, energy norm, label energy")
print("%.8f %.8f %.8f" % (gain,diff,extra))
lo = (q(.097)-172*lam)**2/2
hi = (q(.0951)+172*lam)**2/2+86*lam
assert lo > q(.004687) and hi < q(.004625)
print("Unrounded charge estimates displayed to 12 decimals %.12f %.12f" % (lo,hi))
light, heavy, threshold = q(.004687), q(.004625), q(.00465)
assert (light-err)/(1+110*lam)**2 > q(.004685)
assert (heavy+err)/(1-110*lam)**2 < q(.004627)
tau, x0 = q(.0003), q(.0009)
a = (light-err-threshold*(1+tau)**2)*x0**2
b = (threshold*(1-tau)**2-heavy-err)*x0**2
assert a > q(2.72e-11) and b > q(1.75e-11)
assert q(3.5e-15)*4756 < min(a,b)
print("Decision margins allowing 0.03 percent probe error %.10e %.10e" % (a,b))
# Classical Fourier extension. The free masses of the new fields remain
# on the left, so only the clock-argument map stretches force derivatives.
K0 = q(.022)
y = Q(8,3)
mass_kernel = sum(y**(2*k)/factorial(2*k+1) for k in range(8))
mass_kernel += y**16/factorial(17)/(1-y*y/(18*19))
assert 4*mass_kernel < q(10.8)
assert (1+4*length*q(.106))**2+2*(length*q(10.8)*q(.153))**2 < q(2.81)**2
assert q(5.9)**2+2*q(4.61)**2+lam*((1+budget)*Dt**2+3*Dr**2)<100
assert q(2.15)*10*q(.001) < K0
assert q(1.061)**2 > 1+budget
assert q(.53)+17*q(1.061)*q(.01)+2400*(1+budget)*q(.01)**2 < 1
assert q(.00281)+K0/5000+q(.12)*3300*K0/(5000**3) < q(.003)
assert 216*pi_hi*14*1260*K0 < 264000
assert 4756*14*1260*K0 < 1846000
print("All inequalities checked with fractions. Display values rounded.")
