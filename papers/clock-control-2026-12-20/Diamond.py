"""Conserved null and storage histories. All rank and cost checks are exact."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import pi, sin, cos, sqrt, factorial, fsum, exp


def reduce_rows(a, cols):
    a = [list(map(F, r)) for r in a]
    pivot = []
    for j in range(cols):
        i = next((i for i in range(len(pivot), len(a)) if a[i][j]), None)
        if i is None:
            continue
        h = len(pivot)
        a[i], a[h] = a[h], a[i]
        a[h] = [v/a[h][j] for v in a[h]]
        for i, r in enumerate(a):
            if i != h and r[j]:
                a[i] = [v-r[j]*u for v, u in zip(r, a[h])]
        pivot.append(j)
    return pivot, a


def network():
    # (tick, displacement, direction) -> difference in occupation.
    edges = {(0,0,0):-1, (1,-1,0):1, (1,1,0):1, (2,0,0):-1}
    for s in (1, -1):
        for t, x, a in [(0,0,1), (1,0,-1), (1,-s,-1), (2,-s,1)]:
            edges[t,x,s] = a
    assert len(edges) == 12
    boundary = {}
    for (t,x,s), a in edges.items():
        for k in (0,1):
            for j,b in enumerate([1 if s else 2, s]):
                q = t+k,x+k*s,j
                boundary[q] = boundary.get(q,0)+a*b*(-1)**k
    assert not any(boundary.values())
    print("12 signed flights and waits. All energy and momentum residuals = 0.")
    # An independent forward computation from a common positive input.
    def route(early):
        state = {(0,0),(-2,1),(2,-1)}
        seen = []
        for t in range(3):
            for x in ((0,) if t == 0 else (-1,0,1)):
                if (t == 0 and not early):
                    continue
                rest, pair = {(x,0)}, {(x,1),(x,-1)}
                if rest <= state:
                    state = (state-rest)|pair
                elif pair <= state:
                    state = (state-pair)|rest
            assert sum(1 if s else 2 for x,s in state)==4
            assert sum(s for x,s in state)==0
            seen += [(t,x,s) for x,s in state]
            state = {(x+s,s) for x,s in state}
        assert state == {(-2,-1),(2,1)} | ({(0,1),(0,-1)} if early else {(0,0)})
        return set(seen)
    a,b = route(True),route(False)
    assert edges == {k:int(k in a)-int(k in b) for k in a^b}
    print("Both routes use four units. The same two outgoing flank pulses remain.")
    for w,h in [(3,3),(5,4),(6,7),(8,8)]:
        cols = list(product(range(h), range(w), [-1,0,1]))
        rows = [[0]*len(cols) for _ in range(2*(w+2)*(h+1))]
        for j,(t,x,s) in enumerate(cols):
            for a0 in (0,1):
                i = ((t+a0)*(w+2)+x+1+a0*s)*2
                rows[i][j] = (1 if s else 2)*(-1)**a0
                rows[i+1][j] = s*(-1)**a0
        rank = len(reduce_rows(rows,len(cols))[0])
        assert len(cols)-rank == (w-2)*(h-2)
        print(f"{w} by {h} edge origins. Independent conserved differences = {len(cols)-rank}")


def compass():
    eye = [tuple(int(j==i) for j in range(3)) for i in range(3)]
    speeds = [(0,0,0)]+[tuple(F(s*x,2) for x in e) for e in eye for s in (1,-1)]
    speeds += [tuple(F(x+y,2) for x,y in zip(i,j)) for i in eye for j in eye if i<j]
    axes = eye+[tuple(x+y for x,y in zip(i,j)) for i in eye for j in eye if i>j]
    labels = list(combinations_with_replacement(range(6),2))
    labels.remove((2,5))
    def row(v,w):
        z = tuple(v[(j+1)%3]*w[(j+2)%3]-v[(j+2)%3]*w[(j+1)%3] for j in range(3))
        den = sum(x*x for x in w)-sum(x*x for x in z)
        assert den>0
        b = w+z
        assert sum(a*c for a,c in zip(w,z)) == 0
        return [F(b[i]*b[j]*(1+(i!=j))-(2*b[2]*b[5] if (i,j) in [(0,3),(1,4)] else 0),den)
                for i,j in labels]
    settings = list(product(speeds,axes))
    rows = [row(*setting) for setting in settings]
    chosen,_ = reduce_rows(zip(*rows), len(rows))
    assert len(chosen) == 20
    # Keep six stationary settings, improve conditioning by exact determinant increases.
    while True:
        _,tmp = reduce_rows([rows[idx]+[int(i==j) for j in range(20)] for i,idx in enumerate(chosen)],20)
        cols = list(zip(*(r[20:] for r in tmp)))
        gain,ix,slot = max((abs(sum(a*b for a,b in zip(r,cols[k]))),i,k)
                           for i,r in enumerate(rows) for k in range(6,20))
        if gain<=1:
            break
        chosen[slot]=ix
    _,inv = reduce_rows([rows[idx]+[int(i==j) for j in range(20)] for i,idx in enumerate(chosen)],20)
    inv = [r[20:] for r in inv]
    def combine(r,mat):
        return [sum(a*b for a,b in zip(r,col)) for col in zip(*mat)]
    for i,idx in enumerate(chosen):
        assert combine(rows[idx],inv) == [int(i==j) for j in range(20)]
    inv.append([-x-y for x,y in zip(inv[labels.index((0,3))],inv[labels.index((1,4))])])
    print("Compass. Order of components:", ' '.join(f"{i}{j}" for i,j in labels))
    for i,idx in enumerate(chosen,1):
        v,w = settings[idx]
        print(f"{i:2d}  2v =",tuple(int(2*x) for x in v),"  w =",w)
    norm = max(sum(map(abs,r)) for r in inv)
    print("Maximum row sum of the inverse including component 25 =",norm)
    j = min((i for i in range(len(rows)) if rows[i] not in [rows[t] for t in chosen]),
            key=lambda i:sum(map(abs,combine(rows[i],inv[:-1]))))
    weights = combine(rows[j],inv[:-1])
    print("Held out 2v =",tuple(int(2*x) for x in settings[j][0]),"w =",settings[j][1])
    print("Weights", ", ".join(str(x) for x in weights))
    assert combine(weights,[rows[i] for i in chosen]) == rows[j]
    assert norm==17 and sum(map(abs,weights))==F(10,3)
    print("Residual allowance in units of per-setting error =",1+sum(map(abs,weights)))
    def preferred(setting):
        v,w = setting
        length = sum(x*x for x in w)
        den = length*(1-sum(x*x for x in v))+sum(x*y for x,y in zip(v,w))**2
        return F(v[2])**4*length/den
    prediction = sum(a*preferred(settings[i]) for i,a in zip(chosen,weights))
    actual = preferred(settings[j])
    print("Preferred-frame alternative. Fit",prediction,"actual",actual,"discrepancy",actual-prediction)
    assert actual==F(1,12) and prediction==F(1,15)


def wave_check():
    # General off-axis perturbation on a sheet. Integrate all twelve signed
    # actions directly using exact Fourier integrals of each leg.
    import cmath
    for t,x in [(0.,0.),(0.,3.),(7.,7.),(2.5,-2.5),(1.,2.5),(4.,0.)]:
        d = .2
        def diff(s):
            return 1-cmath.exp(1j*(t+s*x)*d)
        def leg(s):
            return -diff(s)/(1j*(t+s*x)) if t+s*x else d
        a,b,c = .35,.45,-.75
        full = -diff(1)*diff(-1)*leg(0)*a/2
        full += sum(diff(0)*diff(-s)*leg(s)*(a+2*s*b+c)/4 for s in (-1,1))
        tidal = (t*x*b-(x*x*a+t*t*c)/2)*leg(0)*leg(1)*leg(-1)
        assert abs(full-tidal)<1e-14
    print("Six Fourier checks of the triple integral passed.")

def mixed():
    # Enclose pi and sine at the required arguments by rational intervals.
    def atan(n):
        a = [F((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(12)]
        return sum(a), sum(a[:-1])
    a,b = atan(5)
    c,d = atan(239)
    l,h = F(314159265,10**8),F(314159266,10**8)
    assert l < 16*a-4*d < 16*b-4*c < h
    sl,sh = F(17724538,10**7),F(17724539,10**7)
    assert sl*sl < l < h < sh*sh
    def sinc(x,n):
        return sum((-1)**i*x**(2*i)/factorial(2*i+1) for i in range(n+1))
    def val(z,p,q,n):
        # pi/5 and 2 pi/5 are in the increasing range of sine.
        return z/2*sinc(q/60,n)**6*sum(
            p*j/5*sinc(p*j/5,n)*k for j,k in [
                (1,F(50,33)-F(50,43)), (2,F(50,23)-F(50,33))])
    lo,hi = val(sl,l,h,7), val(sh,h,l,8)
    assert F(736764,10**6) < lo < hi < F(736765,10**6)
    # e_I endpoint estimate from MixedSignal holds for every time up to 5/4.
    k = F(1,10**32)
    assert 8*F(1,10**6)/2+8*10**9*k < F(5,10**6)
    ml,mh = F(73675,10**5), F(73678,10**5)
    assert ml < lo-F(5,10**6) < hi+F(5,10**6) < mh
    assert 4*l*F(45,100) > 4
    print("Transfer coefficient: 0.73675 < M < 0.73678. Zero at sigma=0.")
    # Quantum attenuation bound. Store radii in units of .01, with slack.
    upper = [F(n,10**5) for n in (15610,15610,18700,13700)]
    for r,u in zip((66,66,46,86),upper):
        assert u**2*4*l*(F(r,100)-k)*F(99,100) > (1+k)**2/5
    assert sum(upper)+k < F(64,100)
    lam = F(8,5)
    def sine_low(x):
        return x*sinc(x,5)
    def exp_low(x):
        return sum((-x)**i/factorial(i) for i in range(8))
    for s,goal in [(F(1),F(54,100)),(F(1,80000),F(14734,10**9))]:
        bound = exp_low(lam**2*s*F(64,100)**2/2)*sine_low(lam*s*ml)
        assert bound>goal and lam*s*mh<l/2
        print(f"At sigma={s} the ideal Gaussian sign score exceeds {float(goal):.9f}.")
    assert lam*mh/80000 < F(14736,10**9)
    # Differential test with Radar, in the vanishing recoil limit.
    assert F(3482,1000) < ml/F(211573,10**6)
    assert mh/F(211569,10**6)<F(3483,1000)
    print("Magnitude of transfer ratio with zero-kick echo is between 3.482 and 3.483.")
    bands = [(ml,mh),(F(211569,10**6),F(211573,10**6)),(F(874,1000),F(8742,10**4))]
    assert F(4130,1000)<bands[2][0]/bands[1][1]<bands[2][1]/bands[1][0]<F(4133,1000)
    assert F(8427,10000)<ml/bands[2][1]<mh/bands[2][0]<F(8431,10000)
    def fits(data):
        assert len(data)==len(bands) and all(l<=h for l,h in data)
        return max([0]+[l/b for (l,h),(a,b) in zip(data,bands)]) <= min(
            h/a for (l,h),(a,b) in zip(data,bands))
    good = [((a+b)/2,(a+b)/2) for a,b in bands]
    assert fits(good) and fits([(-1,1)]*3)
    assert not fits([good[0],good[1],(1,1)])
    assert not fits([(0,0),good[1],good[2]])
    print("Synthetic common-scale tests: fit, unresolved zero, two exclusions passed.")
    # Independent integration of the switched waveform, including the transient.
    # ∫g dt = retarded integral of (3P+ΔP/Ω²) times sin/Ω after switch-on.
    from math import comb
    def deriv(r,n):
        t = 3-60*r
        return 60*(-60)**n*fsum((-1)**j*comb(6,j)*max(0.,t-j)**(5-n)
                                 for j in range(4))/factorial(5-n)
    def pair(n):
        omega = 2*pi
        def integrate(r,t1,t2):
            def term(x):
                def kernel(t):
                    return (cos(omega*max(t-r-x,0))-cos(omega*max(t-r+x,0)))
                return (3*deriv(x,1)+deriv(x,3)/omega**2)*(kernel(t2)-kernel(t1))
            return -sqrt(pi)/(4*r*2*pi)*fsum(term((i+.5)*.05/n) for i in range(n))*.05/n
        return (integrate(.66,.56,.76)+integrate(.66,.96,1.16)-
                integrate(.46,.76,.96)-integrate(.86,.76,.96))
    for n in (1200,2400):
        result = pair(n)
        print(f"{n} panels, direct signed radial combination = {result:.10f}")
        assert abs(result-.7367642303)<1e-8


if __name__=="__main__":
    network()
    compass()
    wave_check()
    mixed()
    print("No measured data.")
