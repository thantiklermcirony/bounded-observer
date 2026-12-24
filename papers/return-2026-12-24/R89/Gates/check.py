"""R89 exact gate recipes. Python 3.10+ with NumPy. No input files."""
from fractions import Fraction as F
from math import asin, isqrt, pi, sqrt
from functools import lru_cache
import numpy as np


def bracket(square):
    """Rational enclosure, including the case of a perfect square."""
    scale = 10**6
    lower = isqrt(square * scale**2 // 1)
    return F(lower, scale), F(lower + 1, scale)


def data(s, t):
    q = (t*t - 3*s*s) / (2*(3*s - t))
    d = (s*s + 2*q*s) / 2
    total = (q*q - F(1, 4) - 2*d) / 2
    a2 = 6*d + F(1, 4)
    # Indices squared of TT spin 0, 1, 2.
    assert [(q+g)**2 for g in (0,s,t)] == [
        j*d + 2*total + F(1, 4) for j in (2,4,8)]
    assert 0 < s < t and q > 1 and total > 0 and d > 1
    assert (q+t)**2 - F(1, 4) < 310
    return q, d, total, a2


s1, t1 = F(11,21), F(32,21)
s2, t2 = 4-s1, 10-t1
q1, d1, f1, a1sq = data(s1, t1)
q2, d2, f2, a2sq = data(s2, t2)
lo1, hi1 = bracket(a1sq)
lo2, hi2 = bracket(a2sq)
lob, hib = bracket(a2sq + f2)
# The extreme cases enclose all three requested h values.
hmin = lo1+lo2+q1+q2 + F(15,2) - 2*hib
hmax = hi1+hi2+q1+q2 + 9 - 2*lob
assert hi1 + bracket(a1sq + 2*f1)[1] < 24 < hmin
assert hmax < F(257,10) < 2*bracket(a1sq + f1)[0]
print("PASS rational squares, positive splits, common TT phases, generator bound <310")
print(f"TT shifts (s,t) = ({s1},{t1}), ({s2},{t2})")
print(f"Generator maxima {float((q1+t1)**2-F(1,4)):.9f}, {float((q2+t2)**2-F(1,4)):.9f}")

# Ordered pair labels 00, 01, 10, 11. Angles below are in units of pi.
def cis(t):
    return np.exp(1j*pi*t)


def check(x, y):
    assert np.max(np.abs(x-y)) < 3e-11


def swap(i, j):
    order = list(range(4))
    order[i], order[j] = j, i
    return np.eye(16).reshape(2,2,2,2,16).transpose(order+[4]).reshape(16,16)


I = np.eye(16)
P = [(I + swap(i,j))/2 for i,j in ((0,1),(2,3),(0,2),(0,3),(1,2),(1,3))]
S, T = I-P[0], P[0]
flags = [a@b for a in (S,T) for b in (I-P[1], P[1])]
tensor = np.kron
s = np.array([0.,1,-1,0])/sqrt(2)
tp, tm = np.eye(4)[[0,3]]
tz = np.array([0.,1,1,0])/sqrt(2)
v0 = tensor(s,s)
v1 = (tensor(tp,tm)-tensor(tz,tz)+tensor(tm,tp))/sqrt(3)
phi = 2*asin(sqrt(2/3))/pi
alpha = .5 + asin(1/sqrt(3))/pi
code = np.stack((v0,cis(alpha)*v1), axis=1)
check(code.conj().T@code, np.eye(2))
# J^2 = sum_{i<j} 2 T_ij - 6 I for four spin halves.
J2 = 2*sum(P) - 6*I
check(J2@code, np.zeros((16,2)))
check(np.stack((v0,v1))@swap(1,2)@v0, np.array([1,sqrt(3)])/2)


@lru_cache(None)
def angular(weights):
    d,e,f = weights
    assert min(d,e,f)>0
    M = 2*(e*P[0]+f*P[1]+d*sum(P[2:]))
    eig, V = np.linalg.eigh(M)
    expected = [6*d]+[6*d+2*f]*3+[6*d+2*e]*3
    expected += [2*d+2*(e+f)]+[4*d+2*(e+f)]*3+[8*d+2*(e+f)]*5
    check(eig, np.sort(expected))
    assert eig[0] > .75 and eig[-1] < 310
    U = (V*cis(-np.sqrt(eig+.25)-.5))@V.T
    check(U.conj().T@U,I)
    check(U@J2,J2@U)
    return U


def block(j, crossed=False):
    return tuple(4*j+i for i in ((0,2,1,3) if crossed else (0,1,2,3)))


def D(j, phase, common=0., crossed=False):
    # D(j,t,c) gives exp(i*pi*c) diag(1,exp(i*pi*t)).
    a = 1.5 + ((-common-2) % 2)
    b = a + ((-phase) % 2)
    d = (a*a-.25)/6
    w = (b*b-.25-2*d)/4
    assert 8*d+4*w < 42
    weights = (d,w,w)
    check(angular(weights)@code, cis(common)*code@np.diag([1.,cis(phase)]))
    return [(weights,block(j,crossed))]


def B(j):
    return D(j,phi,-.5,True)


def Bi(j):
    return D(j,-phi,.5,True)


def H(j):
    return B(j)+D(j,2*alpha)


def X(j):
    return B(j)+D(j,1)+Bi(j)


A = sqrt(a1sq)+sqrt(a2sq)
Q = float(q1+q2)
b = sqrt(a2sq+f2)
gamma = A+1
angles = {"Z":9., "+":8.5, "-":7.5}
second = (float(d2),float(f2/2),float(f2/2))
raw, left, right = {}, {}, {}
for key,k in angles.items():
    h = A+Q+k-2*b
    g = sqrt(4*(a1sq+f1)-h*h)
    x,y = (h+g)/2,(h-g)/2
    first = (float(d1),(x*x-float(a1sq))/2,(y*y-float(a1sq))/2)
    check(first[1]+first[2],float(f1))
    raw[key] = (first,second)
    left[key],right[key] = x+b-A,y+b-A
    U = angular(second)@angular(first)
    phases = [cis(-gamma),cis(-gamma-right[key]),cis(-gamma-left[key]),cis(-Q-1)]
    check(U, sum(p*F0 for p,F0 in zip(phases, flags)))
    check(phases[0]*phases[3]/(phases[1]*phases[2]),cis(k))
    print(f"PASS {key} all 16 columns, e1={first[1]:.9f}, f1={first[2]:.9f}, "
          f"left/pi={left[key]:.9f}, right/pi={right[key]:.9f}")


def E(j,k,key):
    ports = block(j)[:2]+block(k)[:2]
    return [(w,ports) for w in raw[key]]


def controlled_phase(j,k,key):
    return E(j,k,key)+D(j,left[key],gamma)+D(k,right[key])


def CX(j,k):
    return B(k)+controlled_phase(j,k,"Z")+Bi(k)


def CCX(a,c,t):
    # a and t are diagonal participants throughout the central word.
    # Accumulate all their corrections into one encounter per block.
    def partial_cx():
        return B(c)+E(a,c,"Z")+D(c,right["Z"])+Bi(c)
    return (B(t)+E(a,t,"+")+E(c,t,"+")+D(c,left["+"])+partial_cx()
            +E(c,t,"-")+D(c,left["-"])+partial_cx()
            +D(a,left["+"]+2*left["Z"],5*gamma)
            +D(t,2*right["+"]+right["-"])+Bi(t))


def apply(U, ports, states):
    n = states.shape[0].bit_length()-1
    order = list(ports)+[i for i in range(n) if i not in ports]+[n]
    view = states.reshape([2]*n+[-1]).transpose(order)
    out = (U@view.reshape(16,-1)).reshape(view.shape)
    return out.transpose(np.argsort(order)).reshape(states.shape)


def act(word, states):
    for weights,ports in word:
        states = apply(angular(weights),ports,states)
    return states


def flip(n):
    return np.eye(n)[:,list(range(n-2))+[n-1,n-2]]


def target(k):
    return np.diag([1,1,1,cis(k)])


hm = np.array([[1,1],[1,-1]])/sqrt(2)
recipes = [
    ("X", X(0), flip(2), 3),
    ("H", H(0), hm, 2),
    ("T", D(0,.25), np.diag([1,cis(.25)]), 1),
    ("Tdg", D(0,-.25), np.diag([1,cis(-.25)]), 1),
    ("CZ", controlled_phase(0,1,"Z"),target(1),4),
    ("CS", controlled_phase(0,1,"+"),target(.5),4),
    ("CSdg", controlled_phase(0,1,"-"),target(-.5),4),
    ("CNOT", CX(0,1), flip(4), 6),
    ("Toffoli", CCX(0,1,2), flip(8), 22),
]
encoders = {2:code, 4:tensor(code,code), 8:tensor(tensor(code,code),code)}
alphabet = set()
for name,word,logical,count in recipes:
    assert len(word)==count
    encode = encoders[len(logical)]
    check(act(word,encode), encode@logical)
    alphabet.update(w for w,_ in word)
    print(f"PASS {name:8s} {count:2d} encounters, {len(encode):4d} physical amplitudes "
          f"x {len(logical)} code columns including phase")
print("Distinct ordered strength triples in these words:", len(alphabet))
assert len(alphabet) <= 20
# A deliberately incomplete collision pair does leak out of the code.
encoded = encoders[4]
half = act(E(0,1,"Z")[:1],encoded[:,-1:])
lost = 1.-np.linalg.norm(encoded.conj().T@half)**2
assert lost>.1
print(f"PASS leakage after first raw Z encounter on |11>: {lost:.9f}")
print("PASS full code is recovered after the second raw encounter")
