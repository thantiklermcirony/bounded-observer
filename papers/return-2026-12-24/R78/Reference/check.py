"""Finite thermal routing tests. All data simulated. Python 3, NumPy, SciPy and python-flint."""
from flint import arb, acb, ctx
from scipy.linalg import expm
import numpy as np

ctx.prec = 192
if not __debug__:
    raise RuntimeError("Replay with assertions enabled")

# The columns are the images of 1 and i under A, then B. Last entry is the reference.
row = np.array([16+6j, -4+11j, 10-8j, 15+3j, 8-4j])/20
other = np.array([7+13j, -9-8j, -4+8j, 14-12j, 7+5j])/20
angles = [1, 1j, -1, -1j, 0]  # final setting uses Z=I
counts = {6: 0, 8: 0}


def close(x, y, tol=4e-11):
    assert np.max(abs(np.array(x)-np.array(y))) < tol, (x, y)


def matrix_test(means, d, lam, sensors, t, odds=.5, swap_phase=1, reverse_scale=1,
                drift=1, upstream=1):
    # Each doublet has gap one. One untouched spectator for the single-doublet run.
    e = [m+h for m in means for h in (-.5, .5)]
    if len(means) == 1:
        e += [4]
    n = len(e)
    H = np.diag(e)
    D = H + d*np.eye(n)
    w = odds**np.array(e)
    w /= sum(w)
    free = np.diag(np.r_[e, np.array(e)+1])
    lines = np.zeros((len(means), 2, 5))
    prob = np.zeros_like(lines)
    for j, eta in enumerate(angles):
        Z = np.eye(n, dtype=complex)
        for k in range(len(means)):
            m = 2*k
            if eta != 0:
                Z[m:m+2,m:m+2] = [[0, eta], [np.conj(eta), 0]]
        close(Z @ Z, np.eye(n))
        sym = (Z@D+D@Z)/2
        cur = -1j*lam*(Z@D-D@Z)/2
        for swap in [0, 1]:
            V = np.zeros_like(Z)
            for k, (a,b,c,h,r) in enumerate(sensors):
                m = 2*k
                S, J = sym[m,m+1], upstream*cur[m,m+1]
                close([S,J], [eta*(means[k]+d), -1j*eta*lam*upstream/2])
                if swap:
                    S, J = swap_phase*J*drift, np.conj(swap_phase)*S
                V[m,m+1] = r+(reverse_scale if swap else 1)*(
                    a*S.real+b*S.imag+c*J.real+h*J.imag)
                assert abs(t*V[m,m+1]) < np.pi/2
            G = np.block([[H,V.conj().T], [V,H+np.eye(n)]])
            close(G@free,free@G)
            close(G,G.conj().T)
            U = expm(-1j*t*G)
            counts[2*n] += 1
            for k in range(len(means)):
                m = 2*k
                p = w[m+1]*abs(U[n+m, m+1])**2
                backward = w[m]*abs(U[m+1, n+m])**2
                close(p, odds*backward)
                prob[k, swap, j] = p
                lines[k, swap, j] = np.arcsin(np.sqrt(p/w[m+1]))**2
            close(lines[:,swap,j], t*t*abs(np.diag(V,1)[0:2*len(means):2])**2)
    return lines, prob


def reductions(L):
    # L dimensions are [shift, doublet, setting, direction].
    power = (L[:,:,:,:4].sum(axis=-1)/2 - 2*L[:,:,:,4]).sum(axis=-1)
    tones = (L[:,:,:,0]-L[:,:,:,2]-1j*(L[:,:,:,1]-L[:,:,:,3]))/4
    plus = tones[:,:,0]+tones[:,:,1]
    minus = tones[:,:,0]-tones[:,:,1]
    return power, tones, plus, minus


def parabola(T):
    k = (T[0]+T[2]-2*T[1])/2
    tilt = (T[2]-T[0])/4
    return k, tilt/k, 4*(k*T[1]-tilt**2)/k**2, T[3]-3*T[2]+3*T[1]-T[0]


def ratio(f):
    return f[1]/(f[2]-f[1])


def single(lam=1, sensor=row, **kwargs):
    data = [matrix_test([s], .25, lam, [sensor], .5, **kwargs)
            for s in [-1, 0, 1, 2]]
    return tuple(np.array(a) for a in zip(*data))


def analyse(L):
    t, c, plus, minus = reductions(L)
    K, x, l2, residual = parabola(t[:,0])
    zp, zm = ratio(plus[:,0]), ratio(minus[:,0])
    return K, x, l2, residual, zp, zm


for gain in [0., .3, -1., 1., 1.7]:
    L, raw = single(gain)
    k, x, l2, residual, zp, zm = analyse(L)
    close([k,x,l2,residual,zp,zm],
          [sum(abs(row[:4])**2)/4,.25,gain**2,0,.25-.5j*gain,.25+.5j*gain])
    print(f"gain {gain:5.2f}   K {k:.7f}   x {x:.5f}   square {l2:.6f}   "
          f"plus {-2*zp.imag:.6f}   minus {2*zm.imag:.6f}".replace("-0.000000","0.000000"))

L, raw = single()
print("Forward probabilities at s=0 for 1,i,-1,-i,null")
for p in raw[1,0]:
    print(" ".join(f"{v:.8f}" for v in p))
print("T(-1,0,1,2)", " ".join(f"{v:.10f}" for v in reductions(L)[0][:,0]))

# Without the reverse route we can absorb lambda in B. Upstream gains always work.
fake = row.copy()
fake[2:4] /= 2
_, fake_raw = single(2, sensor=fake)
close(raw[:,:,0],fake_raw[:,:,0])
assert np.max(abs(raw[:,:,1]-fake_raw[:,:,1]))>.02
print(f"Gain 2 with B halved. Unswapped identical, swapped maximum probability difference "
      f"{np.max(abs(raw[:,:,1]-fake_raw[:,:,1])):.6f}.")
for theta in [.3,.5,.9]:
    close(single(1, odds=theta)[1],single(2, odds=theta, upstream=.5)[1])
print("Gain 2 with current halved before switching. Both routes identical at three temperatures.")

# Without the reference the entire set of probabilities is invariant under this sign flip.
no_ref = row.copy()
no_ref[-1] = 0
minus_B = no_ref.copy()
minus_B[2:4] *= -1
close(single(1, no_ref)[1],single(-1, minus_B)[1])
close(parabola(reductions(single(1,no_ref)[0])[0][:,0])[2],1)
print("Zero reference. Sign rival identical and square recovered.")

# Reciprocal phase error, common unknown route attenuation, and asymmetric drift.
p = .6+.8j
*_, zp, zm = analyse(single(swap_phase=p)[0])
close([zp,zm,abs(zp-zm)],[.25-.5j*p,.25+.5j*p,1])
print(f"Reciprocal phase. Apparent signed gain {-2*zp.imag:.6f}, "
      f"recovered magnitude {abs(zp-zm):.6f}, real-part split {zp.real-zm.real:.6f}.")
c = reductions(single(reverse_scale=.8)[0])[1]
z, w = ratio(c[:,0])
centre = (z*w).imag/(z+w).imag
product = (z-centre)*(w-centre)
close([centre,product],[.25,-.25])
print(f"Reverse route at 80 percent sensitivity. Product centre {centre:.6f}, square {-4*product.real:.6f}.")
_,_,l2,res,zp,zm = analyse(single(drift=1.25)[0])
close(res,0)
assert abs(zp.conjugate()-zm)>.02
print(f"Odd leg on reverse route 25 percent high. Fourth shift passes, square {l2:.6f}, "
      f"signed estimates {-2*zp.imag:.6f} and {2*zm.imag:.6f}, conjugacy error {abs(zp.conjugate()-zm):.6f}.")

# One line with the operator centred at Tr(H)/3. Fit reports 3 when true gain is one.
L = np.array([matrix_test([s], -(2*s+4)/3, 1, [row], .4)[0] for s in [-1,0,1,2]])
_, centre, l2, res, zp, zm = analyse(L)
close([centre,l2,res,-2*zp.imag,2*zm.imag],[-4,9,0,3,3])
print("Single doublet with changing trace centre. Both signed fits return 3 for true gain 1.")

# Three spectra, four levels. Shared centring can vary arbitrarily between spectra.
def two(s, gain=1, delta=0):
    means = [-2.5+s, 2.5-s]
    offset = .25+.25*s**2
    changed = other.copy()
    changed[0] += delta
    return matrix_test(means, offset, gain, [row,changed], .32, odds=.8)


def spacings(f):
    ratios = f/(f[[1,2,1]]-f)
    q = -ratios.real/ratios.imag
    return q[:,1]-q[:,0]


for lam in [-1, .4, 1, 1.6]:
    values = np.array([two(s,lam)[0] for s in (-1,0,1)])
    plus, minus = reductions(values)[2:]
    for f in (plus,minus.conjugate()):
        diffs = spacings(f)
        close(diffs, np.array([14,10,6])/lam)
print("Two doublets at three spectra. Both signs of the route combination recover -1, 0.4, 1, 1.6.")

# Hold the last spectrum out of the inference: use another order of the ratios.
def held_test(f):
    ratios = f/(f[[1,0,1]]-f)
    q = -ratios.real/ratios.imag
    return q[:,1]-q[:,0]


for harm in (0, .1j):
    vals = np.array([two(s,delta=harm if s==1 else 0)[0] for s in (-1,0,1)])
    ds = held_test(reductions(vals)[2])
    close(ds[:2], [14,10])
    if harm:
        assert abs(ds[2]-6)>.1
    else:
        close(ds[2],6)
    print("First two spectra then held spectrum, A2 drift",str(harm),
          " ".join(f"{v:.6f}" for v in ds))
print("Matrix exponentials",counts)

# Independent interval calculation from rational parameters, at gain one.
# Each probability can move in a full error interval. Populations remain exact.
def box_rows(which):
    den = 20
    return [acb(int(round(z.real*den)),int(round(z.imag*den)))/den for z in which]


def tone_box(s, eps, drift):
    means = [arb(-5)/2+s, arb(5)/2-s]
    offsets = arb(1+s*s)/4
    levels = [m+arb(a)/2 for m in means for a in (-1,1)]
    weights = [(arb(4)/5)**v for v in levels]
    t = arb(8)/25
    out = []
    for j, source in enumerate([row,other]):
        a,b,c,h,r = box_rows(source)
        if j == 1 and s == 1 and drift:
            a += acb(0,1)/10
        w = weights[2*j+1]/sum(weights)
        u = means[j]+offsets
        y = arb(1)/2
        tone = acb(0)
        for A,B,C,D in ((a,b,c,h),(c,h,a,b)):
            v0, v1 = A*u-D*y, B*u+C*y
            L = []
            for v in (v0,v1,-v0,-v1):
                theta = abs(r+v)*t
                assert theta < arb.pi()/2
                measured = (w*theta.sin()**2+arb(0,eps))/w
                assert measured > 0 and measured < 1
                L.append(measured.sqrt().asin()**2)
            tone += acb(L[0]-L[2],L[3]-L[1])/4
        out.append(tone)
    return out


def held_box(eps, drift=False):
    rows = [tone_box(s, eps, drift) for s in [-1,0,1]]
    D = []
    for j, ref in enumerate([1,0,1]):
        z = [a/(b-a) for a,b in zip(rows[j],rows[ref])]
        v = [-r.real/r.imag for r in z]
        D.append(v[1]-v[0])
    return D


for eps in ('0', '0.000001', '0.00001'):
    initial, mid, final = held_box(arb(eps))
    harmed = held_box(arb(eps),True)[2]
    predicted = 3*mid/5
    print("Errors",eps,"D0",mid.str(6),"gain",(10/mid).str(6),
          "expected D1",predicted.str(6),"measured D1",final.str(6),"drift D1",harmed.str(6))
    if eps == '0.000001':
        assert not harmed.overlaps(predicted)
        assert abs(10/mid-1) < arb('.008')
        assert abs(final-6)<arb('.1')
    if eps == '0.00001':
        assert abs(predicted-6) < arb('.53')
        assert abs(harmed-4) < arb('.39')
