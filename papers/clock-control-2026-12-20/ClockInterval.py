"""ClockInterval.md. Numerical checks in the standard library. No observed data."""
from cmath import exp as phase
from fractions import Fraction as Fr
from math import cos, sin, sqrt, pi, fsum, log, factorial

if not __debug__:
    raise SystemExit("Enable assertions.")

# Units omega=1. 2a=T/6.
omega = 1.0
a = pi/6
theta = omega*a
kstar = 1/(1+sin(theta))
bstar = omega*kstar*cos(theta)
slope = 2*bstar/pi


def sinc(x):
    return sin(x)/x if x else 1.0


def lower_cost(k):
    g = 1-k*(1+sin(theta))
    b = omega*sqrt(2*k-1)
    u = sqrt(1+b*a/g)
    return 4*b/pi*(log((1+u)/2)+1/(1+u)-0.5)


def discrete(m):
    x = theta/m
    delta = a/m
    q = [(j+.5)*pi/m for j in range(m)]
    # Stable form of cos(x)-cos(q).
    weights = [sin(x)*cos(theta)/(2*m*sin((v+x)/2)*sin((v-x)/2)) for v in q]
    assert min(weights) > 0 and abs(fsum(weights)-sin(theta)) < 1e-12
    for j, (v, w) in enumerate(zip(q, weights)):
        freq = v/delta
        wc = 2*omega*cos(theta)/(a*(freq**2-omega**2))
        ratio = sinc(x)/(sinc((v+x)/2)*sinc((v-x)/2))
        assert abs(w/wc-ratio) < 2e-12
    for n in (range(-m,m+2) if m <= 64 else [-m,-m+1,-1,0,1,m//3,m-1,m,m+1]):
        residual = fsum((-1)**j*w*sin(n*v) for j,(v,w) in enumerate(zip(q,weights)))
        expected = 0 if n <= m else 2*cos(theta)*sin(x)
        assert abs(sin(n*x)-residual-expected) < 1e-11
    cost = kstar*fsum(v*w for v,w in zip(q,weights))/delta
    return q, weights, cost


def spin_test(m):
    # Basis states are occupation bit strings. Apply each creation/annihilation
    # matrix with the sign from occupied lower-index modes.
    q, weights, _ = discrete(m)
    x = theta/m
    freqs = [x]+q+[.39,.82]
    dim = 2**len(freqs)
    u = [sqrt(kstar)]+[sqrt(kstar*w) for w in weights]+[0.,0.]
    v = [sqrt(kstar)]+[-(-1)**j*sqrt(kstar*w) for j,w in enumerate(weights)]+[0.,0.]
    ua, vb = [0.]*(len(freqs)-2)+[1.,0.], [0.]*(len(freqs)-2)+[0.,1.]

    def action(state, coeffs, right=False):
        out = {}
        for index, amp in state.items():
            for j, c in enumerate(coeffs):
                if c == 0:
                    continue
                bit = 1 << j
                dst = index ^ bit
                val = 1j*c if right else c
                if index & bit:
                    val = val.conjugate()
                if (index & (bit-1)).bit_count()%2:
                    val = -val
                if right:
                    val *= 1j*(-1)**dst.bit_count()
                out[dst] = out.get(dst,0j)+amp*val
        return out

    vac = {0:1.}
    assert abs(action(vac,u)[1]-sqrt(kstar)) < 1e-13
    assert abs(action(vac,v,True)[1]-sqrt(kstar)) < 1e-13
    for n in range(-m-1,m+2):
        for left in (u,ua):
            for right in (v,vb):
                vals = [c*phase(1j*n*w) for c,w in zip(right,freqs)]
                target = 0j
                if left is u and right is v and abs(n)==m+1:
                    target = 4j*kstar*cos(theta)*sin(x)*(1 if n>0 else -1)
                for index in range(dim):
                    psi = {index:1.}
                    ab = action(action(psi,vals,True),left)
                    ba = action(action(psi,left),vals,True)
                    for k in set(ab) | set(ba) | {index}:
                        wanted = target*(-1)**index.bit_count() if k==index else 0j
                        assert abs(ab.get(k,0j)-ba.get(k,0j)-wanted) < 2e-13
    print("Full operator test with two local generators on each side, dimension",dim)


def chain(m):
    # Real Gram-Schmidt of nested time translates. Complex array of length
    # m+2 represents a real vector of length 2m+4, including a spectator.
    q, weights, _ = discrete(m)
    freqs = [theta/m]+q+[pi]
    u = [sqrt(kstar)]+[sqrt(kstar*w) for w in weights]+[0.]
    v = [sqrt(kstar)]+[-(-1)**j*sqrt(kstar*w) for j,w in enumerate(weights)]+[0.]

    def dot(b,c):
        return fsum((x.conjugate()*y).real for x,y in zip(b,c))

    def evolve(b,t):
        return [z*phase(1j*w*t) for z,w in zip(b,freqs)]

    columns = [u]
    for j in range(1,m+1):
        for n in (-j,j):
            z = evolve(u,n)
            for _ in range(2):
                for b in columns:
                    scale = dot(b,z)
                    z = [x-scale*y for x,y in zip(z,b)]
            length = sqrt(dot(z,z))
            assert length>1e-8
            columns.append([x/length for x in z])
    columns.append([1j*x for x in v])
    columns.insert(1,[0.]*(m+1)+[1.])
    columns.append([0.]*(m+1)+[1j])
    assert len(columns)==2*(m+2)
    for i,x in enumerate(columns):
        for j,y in enumerate(columns):
            assert abs(dot(x,y)-(i==j)) < 1e-10
    # Test both directions and every pair. An ordinary left string starting
    # at site i should acquire a component at site j>i on tick j-i.
    smallest = 1.
    for t in range(1,m+2):
        step = [evolve(x,t) for x in columns]
        for i in range(m+2):
            for j in range(m+2):
                if abs(i-j)<t:
                    continue
                block = max(abs(dot(step[2*i+u],columns[2*j+v]))
                            for u in (0,1) for v in (0,1))
                if abs(i-j)>t:
                    assert block<1e-10
                else:
                    assert block>1e-10
                    smallest=min(block,smallest)
    print("Recovered chain with %d sites. Smallest first-arrival block max %.6g."
          % (m+2,smallest))


def smooth(delta, n):
    # Triangle in time. The exact normalization is evaluated via the reflected
    # sine at the endpoint. Avoid cancellation in x-sin(x) for narrow pulses.
    ap = a+delta
    tp = omega*ap
    x = omega*delta
    sdiff = fsum((-1)**(j+1)*x**(2*j+1)/factorial(2*j+1) for j in range(1,12))
    ratio = sin(tp)-cos(tp)*sdiff/(2*sin(x/2)**2)
    k = 1/(1+ratio)
    Z = sinc(x/2)**2 / k
    assert .5 < k < kstar
    freqs = [(j+.5)*pi/ap for j in range(n)]
    weights = [2*omega*cos(tp)/(ap*(v*v-omega**2))*sinc(delta*v/2)**2/Z for v in freqs]
    # Tail per mode <= C/(j+.5)^4 using v^2-omega^2 >= v^2/2.
    assert freqs[-1] > sqrt(2)*omega
    C = 16*omega*ap**3/(Z*delta**2*pi**4)
    weight_tail = C/(3*(n-.5)**3)
    energy_tail = C*pi/(2*ap*(n-.5)**2)
    assert abs(k+fsum(weights)-1) < weight_tail+1e-13
    for t in (-a,-.4*a,0,.2*a,.9*a,a):
        cross = k*sin(omega*t)-fsum((-1)**j*w*sin(v*t)
                                    for j,(w,v) in enumerate(zip(weights,freqs)))
        assert abs(cross) < weight_tail+1e-13
    observed_cost = fsum(v*w for w,v in zip(weights,freqs))
    bound = lower_cost(k)
    assert observed_cost+energy_tail >= bound and energy_tail < 1e-5
    return k, bound, observed_cost


def kick_check():
    # Real constants in (8), certified by squaring. Then realize with
    # two qubits and exponentiate the actual kick via A^2 = B^2 = 1.
    K, eps = Fr(81, 100)**2, Fr(1, 100)
    R, s = 1-K, K/2-eps
    h = K**2-(R+eps)**2
    assert ((R+eps)/K)**2 < Fr(3, 4)
    assert Fr(3, 4)*h > (Fr(655, 1000)-(R+eps)/2)**2
    assert Fr(3175, 10000)**2 > 5*R**2/6
    j = s*s/R
    c = Fr(8660254037, 10**10)
    assert c*c < Fr(3, 4) < (c+Fr(1, 10**10))**2
    z = Fr(326243439, 10**9)
    assert K*c-z > 0 and (K*c-z)**2 > 4*j*(R-j)
    bound = float(K)*sqrt(3)/2-2*sqrt(j*(R-j))
    print("Two early delays only. Sharp later absolute probability difference %.10f." % bound)
    from math import asin
    lam = asin(s/R)/a
    k, r = sqrt(K), sqrt(R)
    # Basis vacuum, code, auxiliary, double occupation. Column expressions.
    def A(v):
        x, y, z, w = v
        return [k*y+r*z, k*x-r*w, r*x+k*w, -r*y+k*z]
    def B(v):
        x, y, z, w = v
        return [k*y-r*z, k*x-r*w, -r*x-k*w, -r*y-k*z]
    for op in (A, B):
        for j in range(4):
            v = [float(i==j) for i in range(4)]
            assert max(abs(x-y) for x, y in zip(v, op(op(v)))) < 1e-14
        assert abs(op([1., 0., 0., 0.])[1]-.81) < 1e-14
    def prob(early, late, t, sign):
        vac = [1., 0., 0., 0.]
        v = [(x+sign*1j*y)*phase(-1j*f*t)/sqrt(2)
             for x, y, f in zip(vac, early(vac), [0, 1, lam, 1+lam])]
        return (1+sum((x.conjugate()*y).real for x, y in zip(v, late(v))))/2
    for early, late in ((A, B), (B, A)):
        for t, target in ((a, float(eps)), (2*a, bound)):
            delta = prob(early, late, t, 1)-prob(early, late, t, -1)
            assert abs(delta-target) < 1e-13
        print("Four-state kick experiment in model, early %.8f and late %.8f." % (float(eps), delta))
    assert sqrt(log(12/.05)/250000) < .00469


def local_qubits():
    from math import asin, log2
    def inner(x, y):
        return sum(a.conjugate()*b for a, b in zip(x, y))
    def flip(v, m):
        return [v[i^m] for i in range(4)]
    for eta, epsilon in ((.81, .01), (.811, .009)):
        K = eta**2
        alpha = asin(2*K-1)/2
        c, s, t = cos(alpha), sin(alpha), sqrt(.5)
        lam = asin((K/2-epsilon)/(1-K))/a
        E = 1+lam
        Jx = (1-lam-E*sin(2*alpha))/4
        Jy = (1-lam+E*sin(2*alpha))/4
        h = -E*cos(2*alpha)/4
        def generator(v):
            return [(E/2+z*h)*v[i]+(Jx+sign*Jy)*v[i^3]
                    for i, (z, sign) in enumerate(((2,-1), (0,1), (0,1), (-2,-1)))]
        basis = [[c, 0, 0, s], [0, t, t, 0], [0, -t, t, 0], [s, 0, 0, -c]]
        freq = [0, 1, lam, E]
        for vec, f in zip(basis, freq):
            assert max(abs(x-f*y) for x, y in zip(generator(vec), vec)) < 1e-14
        def tick(v):
            z = [inner(u, v)*phase(-1j*f*a) for u, f in zip(basis, freq)]
            return [sum(basis[j][i]*z[j] for j in range(4)) for i in range(4)]
        for start in (1, 2):
            target = 3-start
            assert abs(inner(basis[1], flip(basis[0], start))-eta) < 1e-14
            results = []
            for sign in (1, -1):
                v = [t*(x+sign*1j*y) for x, y in zip(basis[0], flip(basis[0], start))]
                out = []
                for _ in range(2):
                    v = tick(v)
                    out.append((1+inner(v, flip(v, target)).real)/2)
                results.append(out)
            early, late = [p-q for p, q in zip(*results)]
            assert abs(early-epsilon) < 1e-14
            assert abs(late-(K*sin(2*a)-(1-K)*sin(2*a*lam))) < 1e-14
        entropy = -sum(p*log2(p) for p in (c*c, s*s))
        assert entropy > .1686 and s*s > .02499
        print(f"Local qubits {eta:.3f}  outside product {s*s:.8f}  entropy {entropy:.8f} bits")
        print(f"Repeated step, both orders  early {early:.8f}  late {late:.8f}")


def main():
    print("Stationary readers. Numerical checks of a model, no trial data.")
    print("2a=T/6. Finite continuous limit %.8f. Pairwise limit %.8f."
          % (sqrt(.5), sqrt(kstar)))
    print("Predicted leading energy coefficient %.8f in omega units." % slope)
    kick_check()
    local_qubits()
    spin_test(3)
    for m in (1,3,8,16):
        chain(m)
    print("Ticks either side, spectral cost, cost minus leading log")
    for m in (1,2,3,8,32,64,256,1024,4096,16384):
        cost = discrete(m)[2]
        print("%6d %12.8f %12.8f" % (m,cost,cost-slope*log(m)))
    print("Triangular smoothing: delta/a, contrast, lower cost, truncated cost,")
    print("truncated cost minus leading log. Omitted energy < 1e-5 before rounding.")
    for d in (4,16,64,256,1024):
        k, low, cost = smooth(a/d, d*256)
        g = 1-k*(1+sin(theta))
        print("%9.6f %12.8f %12.8f %12.8f %12.8f"
              % (1/d,sqrt(k),low,cost,cost-slope*log(1/g)))


if __name__=="__main__":
    main()
