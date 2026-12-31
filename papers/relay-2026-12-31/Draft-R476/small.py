"""Small phase readers, exact integer propagation of R474 W.

Every array element in a moving state is a Python integer. Two indices
store 1, sqrt(5), and another two store 1, i. The common denominator
grows by 24 each step. Floating point is not used in any comparison.
"""
from fractions import Fraction as F
from math import isqrt
import numpy as np

ROUTE = np.array([2, 1, 1, 1, 1], dtype=object)[None, None, None, None, :, None]


def times_i(w):
    return np.stack((-w[:, :, 1], w[:, :, 0]), axis=2)


def times_root(w):
    return np.stack((5*w[:, 1], w[:, 0]), axis=1)


def tick(w, tape):
    # Shape (orbit, radical, imaginary, lifted position, route, spin).
    # In the conserved positive spin sector chi is the spin exchange.
    p = tape[:, None, None, :]
    v = np.empty_like(w)
    v[..., 0, :] = 3*w[..., 0, ::-1]
    v[..., 1:3, :] = -3*w[..., 1:3, ::-1]
    v[..., 3, 0] = -3*np.roll(w[..., 3, 1], -1, axis=-1)
    v[..., 3, 1] = -3*np.roll(w[..., 3, 0], 1, axis=-1)
    a, b = w[..., 4, 0], w[..., 4, 1]
    v[..., 4, 0] = p*times_root(a)-(3-abs(p))*b
    v[..., 4, 1] = -(3-abs(p))*a-p*times_root(b)
    y = 3*w+times_i(v)
    return 4*y+times_i(4*y-ROUTE*(ROUTE*y).sum(axis=4, keepdims=True))


def norm(w):
    x, y = w[:, 0], w[:, 1]
    return int((x*x+5*y*y).sum()), int(2*(x*y).sum())


def weight(w, scale):
    a, b = norm(w)
    return F(a, scale), F(b, scale)


def lower(x, y):
    # Rational lower enclosure for x+y*sqrt(5).
    q = 10**24
    return x+y*F(isqrt(5*q*q)+int(y < 0), q)


def floor_string(bound, digits):
    z = bound*10**digits
    a, b = divmod(z.numerator//z.denominator, 10**digits)
    return ("%d.%0"+str(digits)+"d") % (a, b)


def pulse(n, m, source, phase, left, right):
    # left and right contain positions and ten exact Gaussian integers each.
    # Input phase is the ratio of |-+> to |+->. Small Gaussian integers in the
    # inputs are exact binary64 pairs, converted before any evolution.
    tape = np.zeros((2,n), dtype=object)
    tape[:,0] = (1,-1)
    tape[:,1] = (-1,1)
    tape[:,m] = source
    tape = np.concatenate((tape, -tape), axis=1)
    w = np.zeros((2,2,2,2*n,5,2), dtype=object)
    for branch in (0,1):
        for side, data in enumerate((left,right)):
            coeff = 1 if branch == side else phase
            for z, vec in data:
                assert (m<z<n or z==0) if not side else (2<=z<=m)
                x = z+n if z>m else z
                for j, r in enumerate(vec):
                    u = coeff*r
                    assert u.real==int(u.real) and u.imag==int(u.imag)
                    w[branch,0,:,x,j//2,j%2]=(int(u.real),int(u.imag))
    length, rad = norm(w)
    assert length > 0 and rad == 0
    return tape,w,length


def short(n, m, source, phase):
    a = [0]*10
    b = [0]*10
    a[6], b[7] = 1, 1
    tape, w, length = pulse(n,m,source,phase,[(0,a)],[(2,b)])
    answers = []
    for _ in range(4):
        w = tick(w,tape)
        length *= 24**2
        assert norm(w)==(length,0)
        answers.append(weight(w[:,:,:,1::n],length))
    return answers


def quick():
    all_cases={(m,s,p):short(9,m,s,p) for m in (3,6) for s in (-1,1)
               for p in (1,-1,1j,-1j)}
    for t in range(4):
        values = []
        for phase in (1,-1,1j,-1j):
            p = all_cases[3,1,phase][t]
            for m,s in [(3,-1),(6,1),(6,-1)]:
                assert all_cases[m,s,phase][t]==p
            values.append(p)
        (a,b),(c,d),(u,v),(x,y) = values
        assert b==d==0 and u+x==a+c and v+y==0
        print("tick",t+1,"middle probabilities symmetric",a,"antisymmetric",c,
              "imaginary off-diagonal", (x-u)/2,"+",(y-v)/2,"sqrt(5)")
        if t<2:
            assert a==c and (u,v)==(x,y)
        if t==2:
            assert a-c==F(1,32) and (u,v)==(x,y)
        if t in (2,3):
            if t==3:
                assert a==F(1792271,4718592) and c==F(135255,524288)
                assert x==u and y-v==F(1,6144)
            # R475 pair at any certified free tick. The off-diagonal Bloch
            # components satisfy |Y| <= 0.09 and intended X >= 0.996.
            imag=abs((x-u)/2)+abs((y-v)/2)*F(9,4)
            guarantee = F(1,2)+F(996,1000)*(a-c)/2-F(9,100)*imag-F(4,10**6)
            print("source recovery lower bound",floor_string(guarantee,7))
            assert guarantee > (F(5155,10**4) if t==2 else F(5606,10**4))


def long():
    # Sites on either side of the stored pair. Integer launch data.
    arm_l = (8,15,21,22,23,20,14,9,5)
    arm_r = (10,15,20,22,22,21,16,9,3)
    coin_l = (3-20j,-39-12j,-8+1j,3-4j,-8+1j,3-4j,-8+1j,2-5j,-8+1j,3-4j)
    coin_r = (-15+3j,-5+9j,2-10j,20+6j,2-10j,20+6j,1-10j,20+6j,2-10j,20+6j)
    left = [(z, [a*r for r in coin_l]) for z,a in zip([*range(11,19),0],arm_l)]
    right = [(z, [a*r for r in coin_r]) for z,a in zip(range(2,11),arm_r)]
    mask = [(x%19==0 or x%19>10) for x in range(38)]
    for phase in (1,-1):
        tape, w, length = pulse(19,10,1,phase,left,right)
        vals=[]
        for t in range(1,134):
            w=tick(w,tape)
            length*=24**2
            if t>=114:
                assert norm(w)==(length,0)
                wanted = mask if phase==1 else [not b for b in mask]
                values = weight(w[:,:,:,wanted],length)
                vals.append(lower(*values))
                if t==124:
                    print("19 sites, phase %+d, tick 124, lower"%phase,floor_string(vals[-1],9))
        print("ticks 114 through 133 lower",floor_string(min(vals),9))
        assert min(vals)>F(95,100)


def sign_test():
    # Two spatial profiles per arm, each times an internal route vector.
    def arm(positions, f, u, g, v):
        return [(x,[a*r+b*s for r,s in zip(u,v)]) for x,a,b in zip(positions,f,g)]
    left = arm([*range(11,19),0],
        (8+5j,11-4j,-22-5j,-8+10j,32,-11-9j,-16+5j,10+2j,3-2j),
        (-11-1j,-8+11j,-14+12j,-3+6j,-14+12j,-3+6j,-8+10j,-1+2j,-14+12j,-3+6j),
        (-14j,7+11j,-4+15j,-10-27j,11,3+25j,-10-14j,2-5j,2+4j),
        (-7-14j,-8-15j,4+5j,5+2j,4+5j,5+2j,-8-4j,2-7j,4+5j,5+2j))
    right = arm(range(2,11),
        (7-4j,14+4j,-27+6j,-10j,28,-13+7j,-14-2j,11-3j,4+1j),
        (-8+9j,-10-4j,-3+7j,-15+12j,-3+7j,-15+12j,-1+2j,-9+9j,-3+7j,-15+12j),
        (-7+9j,15-7j,4-13j,-26+20j,14,13-15j,-13+5j,-3+6j,5-3j),
        (-17+1j,-14-1j,4-3j,5-2j,4-3j,5-2j,-5-5j,-8+5j,4-3j,5-2j))
    for phase in (1,-1):
        tape, w, length = pulse(19,10,1,phase,left,right)
        keep=np.array([tape[j,z//19*19]*(-1 if z%19>0 else 1)==phase
                       for j in (0,1) for z in range(38)])
        vals=[]
        for t in range(1,251):
            w=tick(w,tape)
            length*=24**2
            if t>=190:
                assert norm(w)==(length,0)
                by_site=w.transpose(0,3,1,2,4,5).reshape(76,2,2,5,2)
                vals.append(lower(*weight(by_site[keep],length)))
                if t==220:
                    print("19 sites, sign phase %+d, tick %d, lower"%(phase,t),floor_string(vals[-1],9))
        print("ticks 190 through 250 lower",floor_string(min(vals),9))
        assert min(vals)>F(9057,10000)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    quick()
    long()
    sign_test()
