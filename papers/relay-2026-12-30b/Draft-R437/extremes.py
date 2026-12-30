"""R437. Exact finite cycles and synthetic noncommuting Bell instruments.
Run with assertions enabled, Python 3.11.9 and NumPy. No external data.

Write 0 for quiet, 1 for marked. Use a uniform launch on the vertices of
a permutation. Let S_i = D s_i be counts after clearing denominators, and
d_i = S_i-S_{i+1}. Each marked position with g subsequent quiet positions
before the next mark contributes one to d_i exactly when g >= i.
Permanently quiet cycles contribute nothing to the d_i.

Construction for any rational decreasing convex prefix starting at one.
Take d_i-d_{i+1} cycles 1 0^i for 0 <= i < m-1, and t=d_{m-1} base cycles
1 0^(m-1). These use sum_i d_i = D-S_m sites. Leave S_m sites as quiet
fixed points for the upper extension. For the lower extension distribute
them as evenly as possible among the t base gaps. If t=0 they must remain
quiet forever. For t>0 each base gap receives floor(S_m/t) or ceil(S_m/t).
After k more visits the survivors therefore number max(0,S_m-k t).
Both extremes hold simultaneously for all k. Every convex extension lies
between them since its future decrements lie in [0,t]. Disjoint unions after
rescaling realize any rational mixture, for a fixed target horizon.

Each base cycle of length at least m contributes the same one occurrence
of each possible single-mark word of length n <= m, regardless of length.
The remaining positions give the all-zero word. Short cycles are identical.
So these extrema agree on all word laws through m.

Stronger check. Even a prescribed rational stationary binary m-word law
allows both extremes. Its integral word counts give a balanced directed
multigraph on (m-1)-words, each edge going from prefix to suffix. Remove the
S_m all-zero loops. Split the remaining balanced graph into closed walks.
There are exactly t visits departing from vertex 0^(m-1), each departure
ending in 1. Attach the removed loops evenly at those visits, or leave them
as quiet fixed points. The full m-word counts, hence all shorter laws, are
unchanged. A quiet run of length m+k corresponds to k+1 consecutive removed
loops reinserted together, or a quiet fixed point. The same two formulas
follow. For m=1 the vertex is the empty word. No irreducibility is assumed.
"""
from collections import Counter
from itertools import combinations_with_replacement, product
import numpy as np


def permutation(cycles):
    """Each nonempty binary string gives one marked cycle."""
    bits, step = [], []
    for pattern in cycles:
        start = len(bits)
        assert pattern
        bits.extend(map(int, pattern))
        step.extend(range(start+1,len(bits)))
        step.append(start)
    assert sorted(step) == list(range(len(bits)))
    return bits, step


def read(cycles, n):
    """Exhaust uniform initial labels. Return integer word and survival counts."""
    bits, step = permutation(cycles)
    d = len(bits)
    labels = list(range(d))
    words = [0]*d
    laws, quiet = [], [d]
    for _ in range(n):
        words = [2*w+bits[j] for w,j in zip(words,labels)]
        labels = [step[j] for j in labels]
        laws.append(Counter(words))
        quiet.append(words.count(0))
    return laws, quiet


def allocate(total, count, low):
    if not low or not count:
        return [0]*count, total
    base, extra = divmod(total,count)
    return [base+(i < extra) for i in range(count)], 0


def from_prefix(S, low):
    drops = [a-b for a,b in zip(S,S[1:])]
    assert min(drops) >= 0 and drops == sorted(drops, reverse=True)
    cycles = []
    for i,(a,b) in enumerate(zip(drops,drops[1:])):
        cycles += ["1"+"0"*i]*(a-b)
    extra, fixed = allocate(S[-1], drops[-1], low)
    cycles += ["1"+"0"*(len(drops)-1+e) for e in extra]
    return cycles+["0"]*fixed


def from_law(law, m, low):
    """Split the balanced graph after removing all-zero self-loops."""
    size = 2**(m-1)
    edges = [[] for _ in range(size)]
    for word,count in law.items():
        if word:
            edges[word >> 1].extend([word]*count)
    extra, fixed = allocate(law[0],len(edges[0]),low)
    cycles = ["0"]*fixed
    for start in range(size):
        while edges[start]:
            here = start
            string = ""
            while True:
                edge = edges[here].pop()
                if here == 0:
                    string += "0"*extra.pop()
                string += str(edge & 1)
                here = edge % size
                if here == start:
                    break
            cycles.append(string)
    assert not extra
    return cycles


def compare(S, low, high, prescribed=None):
    # Beyond D, every surviving unmarked cycle is permanently quiet.
    D, m = S[0], len(S)-1
    left, right = read(low, m+D+1), read(high, m+D+1)
    assert left[0][:m] == right[0][:m]
    if prescribed is not None:
        assert left[0][m-1] == prescribed
    t = S[-2]-S[-1]
    assert left[1] == S+[max(0,S[-1]-k*t) for k in range(1,D+2)]
    assert right[1] == S+[S[-1]]*(D+1)


def prefixes(S, limit, remaining):
    if remaining == 0:
        yield S
    else:
        for drop in range(min(S[-1],limit)+1):
            yield from prefixes(S+[S[-1]-drop],drop,remaining-1)


def check_prefixes():
    cases = split = 0
    for D,m in product(range(1,15),range(1,8)):
        for S in prefixes([D],D,m):
            compare(S,from_prefix(S,True),from_prefix(S,False))
            cases += 1
            split += S[-2] > S[-1] > 0
    print("Integer convex prefixes, denominators 1..14 and lengths 1..7",cases)
    print("Nontrivial separations with all short word counts equal",split)


def check_stationary():
    cases = split = 0
    for m in range(1,5):
        mask = (1 << (m-1))-1
        for D in range(1,8):
            for words in combinations_with_replacement(range(1 << m),D):
                if Counter(w >> 1 for w in words) != Counter(w & mask for w in words):
                    continue
                law = Counter(words)
                S = [sum(w < 1 << (m-i) for w in words) for i in range(m+1)]
                compare(S,from_law(law,m,True),from_law(law,m,False),law)
                cases += 1
                split += S[-2] > S[-1] > 0
    print("All stationary word count tables, totals 1..7 and lengths 1..4",cases)
    print("Tables admitting both distinct extrema", split)

    # Same quiet sequence forever does not force the other words to match.
    first = read(["1","100000"],14)
    second = read(["1100000"],14)
    assert first[1] == second[1] and first[0][:2] == second[0][:2]
    assert first[0][2][7] == 1 and second[0][2][7] == 0
    print("Reordering gaps can preserve all silence counts while P(111) changes from 1/7 to 0.")


def unitary(h,rng):
    A = rng.standard_normal((h,h))+1j*rng.standard_normal((h,h))
    Q,R = np.linalg.qr(A)
    return Q*(np.diag(R)/abs(np.diag(R)))


def check_bell():
    """Unchanged Bell label versus the three alternatives, one persistent hidden space."""
    rng = np.random.default_rng(437)
    I = np.eye(2)
    X = np.array([[0.,1.],[1.,0.]])
    Z = np.diag([1.,-1.])
    tests = 0
    for h,weight in product((2,3,4),(0.,.57,1.)):
        E = np.eye(h)
        U,V = unitary(2*h,rng),unitary(h,rng)
        # Active partial matrix elements in a normalized Bell basis.
        ops = [np.trace((np.kron(P,E)@U).reshape(2,h,2,h),axis1=0,axis2=2)/2
               for P in (I,X,Z,1j*X@Z)]
        adj = lambda A: A.conj().T
        assert np.linalg.norm(ops[0]@V-V@ops[0]) > 1e-4
        for q in (sum(adj(B)@B for B in ops),sum(B@adj(B) for B in ops)):
            np.testing.assert_allclose(q,E,atol=1e-12)
        def advance(A,marked):
            B = sum(M@A@adj(M) for M in (ops[1:] if marked else ops[:1]))
            return weight*V@B@adj(V)+(1-weight)*np.trace(B)*E/h
        def mass(A):
            return np.trace(A).real

        state = E/h
        quiet = [1.]
        for _ in range(16):
            state = advance(state,False)
            quiet.append(mass(state))
        assert min(quiet) >= -1e-12
        assert np.max(np.diff(quiet)) <= 1e-12 and np.min(np.diff(quiet,n=2)) >= -1e-12
        for m in range(1,9):
            for k in range(1,9):
                floor = max(0.,quiet[m]-k*(quiet[m-1]-quiet[m]))
                assert floor-1e-12 <= quiet[m+k] <= quiet[m]+1e-12
                tests += 1
        current = {"":E/h}
        for m in range(1,7):
            nxt = {word+str(bit):advance(A,bit) for word,A in current.items() for bit in (0,1)}
            assert abs(mass(nxt["0"*m])-quiet[m]) < 1e-12
            for word,A in current.items():
                for linked in ((word+"0",word+"1"),("0"+word,"1"+word)):
                    assert abs(sum(mass(nxt[w]) for w in linked)-mass(A)) < 1e-12
            current = nxt
    print("Synthetic Bell instruments with persistent hidden dimensions 2, 3, 4")
    print(tests,"horizon inequalities and both prefix and suffix consistency checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check_prefixes()
    check_stationary()
    check_bell()
