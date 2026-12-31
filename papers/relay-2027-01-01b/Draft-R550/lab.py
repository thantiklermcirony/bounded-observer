"""Offline circuit identities and exact prospective risk bounds. No data."""

from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import comb, pi, sqrt


def clock_shift(n, dim=4, phases=(1, 1)):
    """Monomial gates on n levels, identity on the remaining levels."""
    a, b = phases
    return ([(j, a * (exp(2j*pi*j/n) if j < n else 1)) for j in range(dim)],
            [((j+1) % n if j < n else j, b) for j in range(dim)])


def run(gate, state):
    i, amplitude = state
    j, phase = gate[i]
    return j, phase*amplitude


def commutator_trace(a, b):
    out = 0j
    for j in range(len(a)):
        t = j, 1
        x, p = run(b, run(a, t))
        y, q = run(a, run(b, t))
        if x == y:
            out += p.conjugate()*q
    return out/len(a)


def arm(a, b, inputs, control, middle, divert):
    wires = [(j, 1) for j in inputs]

    def swap():
        if control:
            wires[0], wires[1] = wires[1], wires[0]

    def pulse(wire):
        swap()
        port = 2 if divert else wire
        wires[port] = run(b, wires[port])
        swap()

    pulse(1)
    wires[middle] = run(a, wires[middle])
    pulse(0)
    return tuple(t[0] for t in wires), wires[0][1]*wires[1][1]*wires[2][1]


def close(x, y):
    assert abs(x-y) < 1e-11, (x,y)


def overlaps(a, b, divert=False):
    d = len(a)
    z = 1+0j if divert else commutator_trace(a,b)
    values = {}
    for mid, (s, expected) in enumerate(((1,z), (-1,z.conjugate()), (0,1))):
        for spare in range(d):
            value = 0j
            for i,j in product(range(d),repeat=2):
                x,p = arm(a,b,(i,j,spare),0,mid,divert)
                y,q = arm(a,b,(i,j,spare),1,mid,divert)
                if x == y:
                    value += p.conjugate()*q
            values[s] = value/(d*d)
            close(values[s],expected)
    return values


def experiment(left, right, eta):
    # Average the final sign randomization including a sample detector offset.
    def detected(w):
        offset = (1-abs(eta))/3
        return sum(f*(offset+(f*eta*w).real) for f in (1,-1))/2

    bypass = detected(left[0]*right[0])
    active = sum(-s*t*detected(left[s]*right[t])
                 for s,t in product((1,-1),repeat=2))/4
    u = left[1].imag*right[1].imag
    success = .5+(bypass+active)/4
    close(success,.5+eta.real*(1+u)/4)
    assert success <= (3+u)/4+1e-11
    return success, active


def circuits():
    four = overlaps(*clock_shift(4))
    three = overlaps(*clock_shift(3))
    trap = overlaps(*clock_shift(4),divert=True)
    real = overlaps(*clock_shift(2))
    close(four[1],1j)
    close(three[1],(-1+3j*sqrt(3))/8)
    adjusted = overlaps(*clock_shift(4, phases=(exp(.72j),exp(-1.3j))))
    for s in four:
        close(adjusted[s],four[s])
    for left,right in product((four,three,trap,real),repeat=2):
        for eta in (1,0,-1,.2-.4j,.5j,exp(.813j)):
            experiment(left,right,eta)
    reverse = {-k:v for k,v in four.items()}
    close(experiment(four,reverse,-1)[0],.5)
    close(experiment(trap,four,1)[1],0)
    close(experiment(real,real,1)[0],.75)
    close(experiment(four,four,1)[0],1)
    close(experiment(three,three,1)[0],(3+27/64)/4)
    close(experiment(four,three,1)[0],.75+3*sqrt(3)/32)
    print("Routed arms checked on 4, 3+1 and 2+1+1 levels, including spare and veto")
    print("Ideal success: quarter pair %.9f, reducible pair %.9f, held-out %.9f" %
          tuple(experiment(a,b,1)[0] for a,b in ((four,four),(three,three),(four,three))))
    # Word images of the qutrit clock/shift and a scalar on the fourth level.
    omega = exp(2j*pi/3)
    for x,y,z,c in product(range(3),range(3),range(3),range(4)):
        trace = sum(omega**(j*x+z) for j in range(3)) if y == 0 else 0j
        close((trace+1j**c).real,(trace+(-1j)**c).real)
    vals = [(three[1]*(3+s*1j)/4).real for s in (1,-1)]
    close(vals[1]-vals[0],3*sqrt(3)/16)
    print("Sharp split: common real word traces, distinguishing pair gap %.9f" %
          (vals[1]-vals[0]))


def upper(n,k,p):
    a,b = p.numerator,p.denominator
    return F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k,n+1)),b**n)


def tests():
    err = F(1,200)
    root = F(1732050807,10**9)
    assert root**2 < 3
    cases = [(48,46,F(3,4)+F(27,256), F(1), '0.02833', '0.9981'),
             (128,110,F(3,4), F(3,4)+3*root/32, '0.00274', '0.9729'),
             (1600,1586,1-F(75,4000), F(1), '0.04660', '0.9829')]
    risks, powers = [], []
    for n,k,null,alt,ceiling,floor in cases:
        risk,power = upper(n,k,null+err),upper(n,k,alt-err)
        assert risk < F(ceiling) and power > F(floor)
        risks.append(risk)
        powers.append(power)
        print("Prospective %d of %d: size bound %.9f, power bound %.9f" %
              (k,n,float(risk),float(power)))
    veto = 2*upper(64,48,F(1,2)+err)
    risk = sum(risks[:2])
    power = sum(powers[:2])-1-veto
    assert veto < F('0.000108')
    assert risk < F('0.0311') and power > F('0.9709')
    print("Veto bound %.9f, 240-trial risk bound %.9f, power bound %.9f" %
          (float(veto),float(risk),float(power)))


if __name__ == '__main__':
    circuits()
    tests()
