"""R109 Stability. Dimensionless examples with a=1, T0=1, area=1, wake factor normalized out.
All bounds are for the disturbance on its initial slice, not total ADM energy.
"""
from math import sqrt, log

def orbit(t, d, l):
    y = sqrt(t)
    h = sqrt(1-(d/y)**2)
    c = (d/y)**2/(2*(1+h))
    denom = 1+c*l
    X = 1-d*l/denom
    ynew = y*sqrt(1+l)/denom
    Xs = -d*(1+l)/denom**2
    ps = 1-2*c*(1+l)/denom
    assert abs(ps**2+(Xs/ynew)**2-1) < 2e-14
    # Exact geodesic equations in logarithmic time.
    Xss = Xs*(1-2*c*(1+l)/denom)
    pss = -2*c*(1+l)*(1-c)/denom**2
    assert abs(Xss-ps*Xs) < 2e-13
    assert abs(pss+0.5*(Xs/ynew)**2)<2e-14
    return X, ps, 2/(d-2*c)

def row(t,d,width):
    x,ps,L = orbit(t,d,width/t)
    assert 0 < L < width/t and x < -1 and ps > 0
    assert abs(orbit(t,d,L)[0]+1) < 2e-14
    # Pure added X velocity instead of a rotation. Same normalized orbit
    # with geodesic time and speed rescaled. Positive extra stress.
    nu = sqrt(1+d*d/t)
    alt_lag = (1+width/t)**nu-1
    x2,ps2,L2 = orbit(t,d/nu,alt_lag)
    assert L2 < alt_lag and x2 < -1 and ps2 > 0
    delta_B = 0.75*d*d/t*log(1+width/t)
    assert delta_B > 0
    bound = 4*width*d*d/(sqrt(t)*t*t)
    print(f"{t:11.3g} {d:11.3g} {width:11.3g} {L:14.8g} {x:12.6g} {bound:14.7g}")
    return bound

print("T*          d           W           crossing L      X(edge)     error-energy upper")
print("Fixed reader, later disturbance")
prev = float("inf")
for t in [10**4,10**6,10**8,10**10,10**12]:
    b = row(t,8,t/3)
    assert b<prev
    prev=b
print("Fixed slice, deeper in the wake")
prev = float("inf")
for d in [1e-1,1e-2,1e-3,1e-4,1e-5]:
    b=row(1,d,3/d)
    assert b<prev
    prev=b
print("PASS")
