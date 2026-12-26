"""Five-dimensional exception. Exact proper-time and probe calculations."""
from fractions import Fraction as Q

def pair(t):
    # Rationalize H^2=1+a^-4 on the expanding branch.
    h = (1/t+t)/2
    lapse = (1/t-t)/2             # a^-2
    s = lapse**2
    dh = -2*s
    dl = -2*h*lapse
    assert h**2 == 1+s and h>0 and lapse>0
    h2 = -h/lapse
    dh2 = (-dh/lapse+h*dl/lapse**2)/lapse
    assert h2 < 0 and h2**2 == 1+1/s and dh2 == -2/s
    def fields(rate, derivative, vol):
        density = 6*rate**2-6
        assert 3*derivative+6*rate**2-6 == 0
        assert density*vol == 6
        return -8*derivative-20*rate**2
    r = fields(h,dh,1/s)
    r2 = fields(h2,dh2,s)
    assert r == -20-4*s and s*r2 == -20*s-4
    # Return to common t. Spatial coefficient in second fit is
    # -lapse^2 / (1/a)^2 = -lapse, same as -1/a^2.
    assert lapse**2/lapse == lapse
    drift = -dl/lapse + 4*lapse*h2
    # u_read=s^(3/4) phi, so the inverse gain is a^3.
    gd = 3*h
    gdd = 3*dh+9*h*h
    assert drift+2*gd == 4*h
    c = Q(3,16)
    for m,b in [(1,1),(2,1)]:
        mm,bb = 96*b-5*m, 5*b-Q(m,4)
        assert mm>0
        assert m+(b-c)*r == gdd+drift*gd+s*(mm+(bb-c)*r2)
    return h,h2,s,r

if __name__=="__main__":
    rows=[pair(Q(i,81)) for i in range(1,81)]
    assert len({v[3] for v in rows})==80
    print("80 exact samples. Expansion and contraction both satisfy dust equations.")
    print("Identical comoving count and two full normalized wave operators.")
    h,h2,s,r=pair(Q(1,2))
    print(f"H={h} H_alt={h2} s={s} R={r}")
