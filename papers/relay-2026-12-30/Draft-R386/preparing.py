"""Deterministic finite checks for Preparing.md. Run with Python 3."""
from math import ceil, cos, e, hypot, log, pi, sin, sqrt
from itertools import product

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled.")

S = 512
a = S * (S + 1)
kappa = 0.1 * sqrt(2) * (2*pi)**1.5 * (12*a)**0.25
tau = 2.62 / (4*sqrt(10*a))
rho_ratio = 64**(-0.25)
assert 93 < kappa < 94 and .0004 < tau < .000405
assert sqrt(S) / (sqrt(2) * 12**.25) < 8.61
assert sqrt(13*a)/8 < 231
assert 3*.19**2 + 4.305*.19 < .979
assert 1 - 1.5*sqrt(13/a)*(1+16*sqrt(2)) > .86**2


def angle_lower(s):
    # For angles at most s, sin(angle) >= .99 * angle.
    assert 0 < s <= .014 and 1-s*s/6 > .99
    return .86*S*.99*s / (2*hypot(8.61, S*s))


assert sin(S*.003) > .99 and .19*sin(S*.003) > .188
assert angle_lower(.014) > .27
weak = .188**2 - 7*231*.003**2/8
strong = .27**2 - 7*231*.014**2/8
assert min(weak, strong) > .03
assert .03 - .02 - .02**2 >= .00959
print(f"Separated fast slabs, covariance floors {weak:.8f} and {strong:.8f}")

s = .00005
assert .19*sin(S*s) >= 24*s and angle_lower(s) >= 24*s
spread = sqrt(231)*rho_ratio*sqrt(2)
energy = sqrt(13*a/3)*sqrt(s/93)*rho_ratio**1.5*2**.75
assert spread < 7.60 and energy < .277
assert 24 - spread - energy > 16
assert 16**2 - 7.60**2 > 190
threshold = 190*s*s
assert threshold - 2e-7 - (2e-7)**2 > 2.7e-7
print(f"Two-sign contact, errors in units of s {spread:.8f} and {energy:.8f}")
print(f"Required covariance exceeds {threshold:.6g}")


def logical_test():
    # Four arbitrary unit branch vectors, ordered 00, 01, 10, 11.
    def branch(x):
        return cos(x), complex(cos(3*x), sin(3*x))*sin(x)
    w = [branch(x) for x in (.01, .17, .61, 1.23)]
    signs = (-1, 1, 1, -1)
    yy = sum(signs[i]*sum(complex(x).conjugate()*y for x,y in zip(w[i], w[3-i]))
             for i in range(4))/4
    def half_dist_sq(i, j):
        return sum(abs(x-y)**2 for x,y in zip(w[i],w[j]))/4
    assert abs(yy) > .01
    assert abs(yy-(half_dist_sq(0,3)-half_dist_sq(1,2))) < 1e-14


logical_test()
print("Logical Y times Y sign and branch normalization checked")
delta = pi/(2*700000)
v = 2*e*(12*S+1)
t_over_L = 2*s*rho_ratio/93
assert v < 33408 and v*t_over_L < .01271 and v*1.16*delta < .087
assert .01271 < .016 and .087 < .091 and .005 < .01
assert 2*(.016+.091+.01) < .24
assert .5 - (.25+.01) >= .24
assert 1 + (.25+.01)/2 + .03 <= 1.16
assert 2*1.16 + 1 < 4 and 4*delta+t_over_L < .0004
assert 700000/.98 + a < 1e6 and 93*S*1e-16 < 5e-12
assert threshold-2*(1e-7+3e-9)-(2*(1e-7+3e-9))**2 > 2.6e-7
print(f"Virtual speed {v:.6f}, setup and contact radii per L {v*1.16*delta:.8f}, {v*t_over_L:.8f}")


def line_layers(length):
    # Centre first, with the longer side starting one layer earlier.
    root = (length-1)//2
    active = {root}
    layers = 0
    while len(active) < length:
        pairs = []
        if root+layers+1 < length:
            pairs.append((root+layers,root+layers+1))
        if layers >= 1 and root-layers >= 0:
            pairs.append((root-layers+1,root-layers))
        assert pairs and len({i for pair in pairs for i in pair}) == 2*len(pairs)
        assert all(i in active and j not in active for i,j in pairs)
        active.update(j for _,j in pairs)
        layers += 1
    assert layers <= length/2 + 1
    return layers


depth = {length:line_layers(length) for length in range(1,514)}
for L in range(100,514,2):
    width = ceil(L/4)
    assert 2*depth[L]+depth[width] <= 1.16*L
    assert L/2-width >= .24*L
print("Centre-outward encoding checked through line length 513")


def odd_even(bits):
    bits = list(bits)
    for step in range(3*len(bits)):
        for k in range(step%2,len(bits)-1,2):
            if bits[k] > bits[k+1]:
                bits[k],bits[k+1] = bits[k+1],bits[k]
    assert bits == sorted(bits)


for length in range(1,11):
    for bits in product((0,1),repeat=length):
        odd_even(bits)
print("Line routing checked on every binary input through length 10")


def block_bound(L):
    q = int(sqrt(sqrt(L)))
    assert q**4 <= L < (q+1)**4
    n,r = divmod(L//2,q)
    lengths = [(2*n,q-r),(2*n+2,r)]
    assert sum(x*count for x,count in lengths)==L
    D = 0.
    sites = 0
    for (x,cx),(y,cy),(z,cz) in product(lengths,repeat=3):
        b=x*y*z
        assert b > 0 and b%2==0
        count = cx*cy*cz
        D += count*log(b+1)
        sites += count*b
    assert sites==L**3 and D <= q**3*log(L**3+1)*(1+1e-14)
    return q,2*n+2*(r>0),2*kappa*tau/sqrt(L)*(sqrt(1+log(2)+D)+1/sqrt(2))


print("Slow substitute, formula only | L, intervals per axis, longest side, TV bound")
for L in (100,256,1024,2**16,2**32,2**64):
    q,side,bound=block_bound(L)
    print(f"{L} {q} {side} {bound:.7g}")
print("Finite checks only. No large field simulation or physical data.")

