"""Magnitude of the estimate, using logarithms to avoid underflow."""
from math import log10

for d, m in [(2, 2), (3, 2), (2, 3), (8, 8)]:
    D = d*m
    N = D**2*(1+2*m**2)
    M = (100*(D+1))**40
    A = (10+10*M)*(8*M)**4
    assert 50*(D+1)**4*(512*(D+1)**6)**2 < M
    # For the simpler bound 4 sqrt(A) delta^(1/L) < 1/2,
    # the decimal digits of precision must exceed L log10(8 sqrt(A)).
    logL = N*log10(9)
    threshold = logL+log10(log10(8)+log10(A)/2)
    print(f"d={d} m={m}  N={N}  log10 L={logL:.3f}  log10 required digits={threshold:.3f}")
print("Even two qubits require a fantastically small return error for a useful estimate.")
