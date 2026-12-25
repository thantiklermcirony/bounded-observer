"""R157. Finite clock bounds and direct autonomous evolution, standard library."""
from math import asin, ceil, cos, factorial, log2, pi, sin, sqrt
from cmath import exp


def check(ok):
    if not ok:
        raise AssertionError("apparatus check failed")


def certificate(q, K, tol):
    # Error is in expectation of the recorded +/-1 answer.
    D = 2*q+4
    L = 2*D
    m = 3*L
    k = 1
    while True:
        b = k*(m-1)
        eta = (b+1)/(m*sin(pi/(2*L)))**(2*k)
        shape = 2*sqrt(2*eta)+(1+4*q*K)*eta
        if shape < tol/3:
            break
        k += 2
    n = 1
    while 4*(K*D)**n/factorial(n) >= tol/3:
        n += 1
    tail = 4*(K*D)**n/factorial(n)
    cutoff = (b+1)//2 + (n-1)*b
    J = 12*cutoff
    R = max(1, ceil(log2(4*D*J/(L*tol))/2))
    kinetic = 4*D*J/(3*L*4**R)
    check(k % 2 == 1 and J % 2 == 0 and 2*R-1 < J//2)
    check(shape+tail+kinetic <= tol)
    # Check the local hopping polynomial at the edge of the protected band.
    u = sin(2*pi*cutoff/J)
    coeff = 1
    approx = 0
    for j in range(R):
        approx += coeff*u**(2*j+1)/(2*j+1)
        coeff *= (2*j+1)/(2*j+2)
    check(abs(asin(u)-approx) < 2/3*4**(-R)+2e-15)
    print(f"{tol:.0e}  {k:2d}  {n:2d}  {2*(cutoff+1):7d}  {J:8d}  "
          f"{2*R-1:2d}  {shape+tail+kinetic:.3g}")


def profiles(J, k, L):
    """Packet from polynomial coefficients. Profiles from their autocorrelation."""
    m = 3*L
    c = [1.0]
    for _ in range(k):
        new = [0.0]*(len(c)+m-1)
        for j, v in enumerate(c):
            for l in range(j, j+m):
                new[l] += v/m
        c = new
    norm = sqrt(sum(x*x for x in c))
    c = [x/norm for x in c]
    b = len(c)-1
    check(b % 2 == 1 and (b+1)//2 < J//2)
    auto = [sum(x*y for x, y in zip(c, c[j:])) for j in range(1, b+1)]
    smooth = [2*z*sin(pi*j/L)/(pi*j) for j, z in enumerate(auto, 1)]
    def profile(i, center):
        theta = 2*pi*(i/J-center/L)
        return 1/L+sum(a*cos(j*theta) for j, a in enumerate(smooth, 1))
    packet = [sum(a*exp(2j*pi*(j-(b-1)//2)*i/J) for j, a in enumerate(c))/sqrt(J)
              for i in range(J)]
    check(abs(sum(abs(a)**2 for a in packet)-1) < 1e-11)
    check(abs(sum(a.conjugate()*b for a, b in zip(packet, shift(packet)))) < 1e-11)
    channels = []
    for i in range(J):
        f = profile(i, 2)+profile(i, 2+L/2)
        g = profile(i, 4+L/2)
        r = profile(i, 6)+profile(i, 6+L/2)
        check(min(f, g, r) >= -1e-12 and f+g+r <= 1+1e-12)
        channels.append((pi/(4*sqrt(2))*f, pi/3*g, pi/4*r))
    return packet, channels


def shift(x):
    half = len(x)//2
    return x[half:]+x[:half]


def kinetic(x, L):
    # Seven-site reach. D = (shift by one - reverse shift)/(2i).
    def deriv(v):
        return [-0.5j*(a-b) for a, b in zip(v[1:]+v[:1], v[-1:]+v[:-1])]
    d = deriv(x)
    d3 = deriv(deriv(d))
    d5 = deriv(deriv(d3))
    d7 = deriv(deriv(d5))
    return [len(x)/L*(a+b/6+3*c/40+5*d/112) for a, b, c, d in zip(d, d3, d5, d7)]


def run(J, k):
    # d=2, H(0)=Z, H(e1)=Z+X, initial state |0>. q=3 slots.
    L = 20
    chi, f = profiles(J, k, L)
    t, dt = 8, 64/J
    degree = 36
    # Uniform norm bound for the actual seven-site stencil.
    scale = J/L*(1+1/6+3/40+5/112)+pi/2
    check((t/dt)*(scale*dt)**(degree+1)/factorial(degree+1) < 1e-12)

    def H(v, parity):
        # Diagonalize only the record Pauli X, not the clock or the matter.
        x, y = v[:J], v[J:]
        ax, ay = kinetic(x, L), kinetic(y, L)
        rx, ry = shift(x), shift(y)
        for i, (a, g, r) in enumerate(f):
            ax[i] += (a+g)*x[i]+a*y[i]+parity*r*(x[i]-rx[i])
            ay[i] += a*x[i]-(a+g)*y[i]+parity*r*(y[i]-ry[i])
        return ax+ay

    def evolve(v, parity):
        for _ in range(round(t/dt)):
            term = v
            for j in range(1, degree+1):
                z = -1j*dt/j
                term = [z*a for a in H(term, parity)]
                v = [a+b for a, b in zip(v, term)]
        check(abs(sum(abs(a)**2 for a in v)-1) < 1e-10)
        return v

    for phi, label, target in [(1, "real", 0.5), (-1j, "imag", -sqrt(3)/4)]:
        v = [(a+phi*b)/sqrt(2) for a, b in zip(chi, shift(chi))]+[0j]*J
        check(abs(sum(abs(a)**2 for a in v)-1) < 1e-11)
        plus, minus = evolve(v, 1), evolve(v, -1)
        answer = sum(a.conjugate()*b for a, b in zip(plus, minus)).real
        print(f"{J:4d}  {k}  {label}  {target: .7f}  {answer: .7f}  {abs(answer-target):.3g}")
        check(abs(answer-target) < 0.1)


if __name__ == "__main__":
    print("Sufficient sizes for q=5 and K=2")
    print("error   k   n    exact     local  reach  bound")
    for tolerance in (1e-2, 1e-4, 1e-7):
        certificate(5, 2, tolerance)
    print("Direct finite evolution on smaller examples, no size certificate claimed")
    print("   J  k  part      target     record     error")
    run(256, 3)
    run(512, 3)
