"""Exact four-spin exchange circuit. Python + SymPy. No samples."""
from itertools import product
import sympy as s

j, z, Q = s.I, s.sqrt(2), s.Rational
I = s.eye(16)
D = s.eye(4)


def swap(a, b):
    mat = s.zeros(16)
    for col, bits in enumerate(product((0, 1), repeat=4)):
        v = list(bits)
        v[a-1], v[b-1] = v[b-1], v[a-1]
        mat[8*v[0]+4*v[1]+2*v[2]+v[3], col] = 1
    return mat


def reduce(mat):
    return mat.applyfunc(s.expand)


def same(a, b):
    assert reduce(a-b) == s.zeros(a.rows, a.cols)


def gate(pair, d):
    # R = I + (q-1) (I-P)/2. Rationalize only the scalar.
    q = s.radsimp((d+j)/(d-j)).expand()
    return reduce(I + (q-1)*(I-swap(*pair))/2)


def compose(sequence):
    u = I
    for pair, d in sequence:
        u = reduce(gate(pair, d)*u)
    return u


a, b, c, d = (1, 4), (2, 3), (1, 3), (2, 4)
k = 1+z
signed = [(a,-1), (b,1), (c,k), (d,-k)]
positive = [(a,1)]*3 + [(b,1), (c,k)] + [(d,1)]*3 + [(d,k)]
identical = [(a,k)]*6 + [(b,k)]*2 + [(c,k)] + [(d,k)]*7
u = compose(signed)
same(u.H*u, I)
same(compose(positive), u)
same(compose(identical), u)
same(compose([(p,-t) for p,t in positive]), u.conjugate())
print("PASS 16x16 unitarity, signed 4 = positive 9 = identical-parameter 16")

A = (D[:,0]-D[:,1])/z
B = (D[:,2]-D[:,3])/z
X, Y = (A+B)/z, (A-B)/z
Z = s.Matrix([1,1,-1,-1])/2
embed = s.Matrix.hstack(*(I[:,i] for i in (8,4,2,1)))
for src, dest in ((A,Y), (B,-j*Z), (Z,-j*X)):
    same(u*embed*src, embed*dest)
print("PASS one-down multiplicity A -> Y, B -> -i Z, Z -> -i X")

singlet = s.Matrix([0,1,-1,0])/z
S = singlet*singlet.T
T = D-S
tensor = s.kronecker_product
L, R = tensor(S,D), tensor(D,S)
yes, no = L*R, (I-L)*(I-R)
same(u*yes, yes)
same(no*u*tensor(T,S), u*tensor(T,S))
same((I-R)*u*tensor(T,S), u*tensor(T,S))
print("PASS entire singlet-singlet subspace fixed, triplet-singlet to triplet-triplet")


def pull(effect, seq, random):
    for pair, t in reversed(seq):
        if random:
            P = swap(*pair)
            prob = s.radsimp(s.S.One/(1+t**2)).expand()
            effect = reduce((1-prob)*effect + prob*P*effect*P)
        else:
            G = gate(pair, t)
            effect = reduce(G.H*effect*G)
    return effect


def effective(effect, blank):
    # Trace 34 of (I tensor blank) * effect, keeping all 16 signal entries.
    e = tensor(D,blank)*effect
    return s.Matrix(4, 4, lambda a,b: s.expand(sum(e[4*a+i,4*b+i] for i in range(4))))


r = s.Symbol("r", real=True)
blank = r*S + (1-r)*T/3
target = (1-r)*D/6 + (1+2*r)*S/3
for E in (L, R):
    same(effective(pull(E, signed, False), blank), target)
    same(effective(pull(E, positive, True), D/4), D/4+(S-D/4)/8)
same(effective(pull(yes, signed, False), blank), r*S)
same(effective(pull(yes, positive, True), D/4), D/16+(S-D/4)/16)
print("PASS effective POVMs for arbitrary input, coherent Werner blank and random white blank")
p = Q(1493,3380)
print("R82 calibrated mixture + 9 pulses, white blank")
print("coherent marginal and joint", Q(1,4), Q(1,16))
print("independent random swaps marginal and joint", Q(1,4)+(p-Q(1,4))/8,
      Q(1,16)+(p-Q(1,4))/16)
