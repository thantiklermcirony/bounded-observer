"""Transfer the R341 witnesses to lower bounds on the terminal harmonic.
Use exact rational arithmetic with the archived interval enclosures.
"""
import sys
from pathlib import Path
from fractions import Fraction as R
from math import isqrt
from errors import passes
sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
import cert

def bound(name, n, witness):
    columns = ["k_phi", "k_phi_err"] if name == "Bao60" else ["P0e", "P0e_err"]
    data = [tuple(map(R,row)) for row in cert.read_csv(name,["phase_rad"]+columns)]
    v = [w for (w,) in witness]
    assert len(v)==len(data)
    z = [cert.rotation(x) for x,y,e in data]
    gain = sum(w*y - 3*abs(w)*e for w,(_,y,e) in zip(v,data))
    gain -= cert.debt(z,v,n)
    assert gain > 0
    # Sum v_i exp(i*n*x_i) with directed arithmetic.
    re,im = cert.ZERO,cert.ZERO
    for w,u in zip(v,z):
        t = (cert.ONE,cert.ZERO)
        for _ in range(n):
            t = cert.times(t,u)
        re = cert.add(re,cert.scale(t[0],w.numerator,w.denominator))
        im = cert.add(im,cert.scale(t[1],w.numerator,w.denominator))
    squared = max(t*t for t in re)+max(t*t for t in im)
    upper = min(sum(map(abs,v)),R(1+isqrt(squared),cert.S))
    return gain/(2*upper)

def threshold(n,c,L,h):
    return next(k for k in range(1,2*n+1) if passes(n,k,c,L,h))

if __name__=="__main__":
    assert __debug__
    gates = cert.split_table("gates",["trace","step","a_real","a_imag","b_real","b_imag"])
    wt = cert.split_table("witness",["trace","row","weight"])
    print("Trace          N   |c_N| >=    port   timed   two launches")
    for name in cert.NAMES:
        n = len(gates[name])-1
        c = bound(name,n,wt[name])
        assert 0 < c <= R(1,4)
        print(f"{name:14} {n:2}   {cert.show(c,False)}  {2*n:4}   {2*n+1:4}    {2*n+2:4}")
    assert name=="Bao60" and n==60
    c = R(cert.show(c,False))
    print("Bao60, hypothetical early mean probability caps. Exact tests.")
    for t,h in [(8,".003"),(6,".01"),(4,".02"),(3,".05"),(2,".1")]:
        k = threshold(n,c,R(1,10**t),R(h))
        print(f"L=1e-{t}  h={h:6}  D >= {k}")
