"""Pinned 12C16O ground-state data, MHz. See CO.md for provenance and interpretation."""
from fractions import Fraction as F
from itertools import combinations, product
from itertools import accumulate
import sys

source = "https://physics.nist.gov/cgi-bin/MolSpec/disearch.pl?molecule=CO&units=MHz&x12C16O=1"
data = ["115271.202","230538.000","345795.991","461040.770"]
u = F("0.002")
if "--check-ascii" in sys.argv:
    from pathlib import Path
    lines = [line.split() for line in Path(sys.argv[sys.argv.index("--check-ascii")+1]).read_text(encoding="utf8").splitlines()]
    for j,g in enumerate(data,1):
        assert any(" ".join(row[:6])==f"{g} (0.002) {j} - {j-1} 0" for row in lines),g
    print("All four rows matched the supplied NIST ASCII text.")
g = list(map(F,data))
def test(gaps):
    x,y,z = gaps[:3]
    C = x-2*y+z
    E = list(accumulate(gaps,initial=F(0)))
    pairs = list(combinations(range(4),2))
    a,b,c,d,e,f = pairs
    S = {(i,j):2*(E[j]-E[i])/(j-i) for i,j in pairs}
    assert S[a]+S[f]-S[c]-S[d]==4*C/3
    r = dict(zip(pairs,[-C/3,C/6,C/3,C/3,C/6,-C/3]))
    M = {ij:S[ij]+r[ij] for ij in pairs}
    v0 = (M[a]+M[b]-M[d])/2
    V = [v0]+[M[0,i]-v0 for i in range(1,4)]
    assert all(V[i]+V[j]-S[i,j]==r[i,j] for i,j in pairs)
    assert max(abs(t) for t in r.values())==abs(C)/3
    return C
C = test(g)
worst = min(abs(test([x+e*u for x,e in zip(g,signs)])) for signs in product([-1,1],repeat=3))
assert C==F("-8.807") and worst==abs(C)-4*u==F("8.799")
D = (2*g[0]-g[1])/24
B = (g[0]+4*D)/2
pred = [2*B*j-4*D*j**3 for j in range(1,5)]
assert pred==[g[0],g[1],4*g[1]-5*g[0],10*g[1]-16*g[0]]
assert g[2]-pred[2]==F(".001") and g[3]-pred[3]==F(".002")
print("NIST 12C16O, vibrational ground state, MHz. Pinned values.")
print(f"Gap second difference {float(C):.3f}, box minimum magnitude {float(worst):.3f}.")
print(f"Optimal max pair defect {float(abs(C)/3):.9f}, box minimum {float(worst/3):.3f}.")
print("Upper J    Observed    Two-term model   Residual")
for j,(actual,fit) in enumerate(zip(g,pred),1):
    print(f"{j:7} {float(actual):11.3f} {float(fit):17.3f} {float(actual-fit):10.3f}")
