"""Finite counter, logical shifts, all initial phases away from contacts."""
import numpy as np
from math import sqrt, pi, exp
from pathlib import Path
from re import search
D=10**6
N=1
h=.4
w=1e-8
n=2048
E=sqrt(D)/(pi*N*h)
B=pi*sqrt(D)/(4*N*h)
assert E<796 and B<1964 and np.ceil(max(B,E))<n
v=pi*sqrt(D)/(4*N*(h-w)**2)
assert v<4910
assert 3*(.0005+2*v*w)<.0018
print(f"Ceilings E {E:.5f}, B {B:.5f}, transition speed bound {v:.3f}")
# Read the two phase integrals from the separately replayed Source file.
report=(Path(__file__).resolve().parents[1]/'Source/results.txt').read_text(encoding='utf8')
pair=np.fromstring(search(r'Rest cycles B \[([^\]]+)\]',report).group(1),sep=' ')[1:3]
assert len(pair)==2 and np.all((pair>16.5)&(pair<16.8))
# Count changes only when the cumulative phase crosses the given marker.
tot=np.r_[0,pair.cumsum()]
cuts=np.unique(np.r_[0,1,(-tot)%1])
samples=np.r_[cuts[:-1],(cuts[1:]+cuts[:-1])/2]
results=set()
for start in samples:
    record=tuple(np.diff(np.floor(tot+start)).astype(int).tolist())
    assert min(record)>=16 and max(record)<=17
    assert (max(record)+1)/(min(record)-1)<exp(h)
    results.add(record)
print("Crossing pairs",sorted(results))
g=2*pi*np.arange(n)/n
g-=g.mean()
assert abs(g.mean())<1e-14
for cycles in [0,1,16,17,796,1964,2047,2048]:
    state=np.fft.ifft(np.exp(-1j*g*cycles))
    assert abs(state[cycles%n])>1-1e-12
print("2048-state pointer, trace removed. Correct sites and wrap control passed.")
print("PASS")
