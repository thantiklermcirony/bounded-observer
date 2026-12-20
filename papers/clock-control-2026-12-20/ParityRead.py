"""See ParityRead.md. Python 3.9+, standard library.
Figure 3 processed counts, Serwan Asaad and Mateusz Madzik (2021).
https://doi.org/10.6084/m9.figshare.14898978.v1 CC BY 4.0.
Adaptation: select and reduce 16 more rows and reuse 8 rows from Observed.
https://creativecommons.org/licenses/by/4.0/
"""
from fractions import Fraction as Q
from math import log, sqrt
import sys
import Observed

if not __debug__:
    raise SystemExit("Enable assertions.")

# Columns 00, 01, 10, 11. Inputs in the same order.
RAW = {
    "Gyi": ((255,0,230,4),(3,267,0,227),(225,0,242,5),(6,257,2,219)),
    "Giy": ((256,235,0,0),(252,242,0,0),(6,0,237,226),(5,0,213,259)),
    "Gxi": ((257,0,221,5),(6,270,1,209),(218,0,249,1),(2,237,2,231)),
    "Gix": ((266,228,0,0),(228,259,0,0),(6,1,240,232),(4,0,232,251)),
}
BASE = {k:tuple((sum(r),r[0]+r[3]) for r in v) for k,v in RAW.items()}


def sources(key):
    axis = key[1] if key[1] != "i" else key[2]
    i = 2 if key[1] == "i" else 0
    names = Observed.circuits(axis, True)[i:i+2]
    ctrl = tuple((n,k) for n,k,_ in Observed.DATA[axis,True][i:i+2])
    names += tuple(p+"Gcz"+key for p in ("","GixGix","GxiGxi","GxiGxiGixGix"))
    return names, ctrl + BASE[key]


def verify():
    text = Observed.download()
    Observed.verify(text)
    data = {t[0]:tuple(map(int,t[1:])) for line in text.decode().splitlines()[1:]
            for t in [line.split()]}
    for key in BASE:
        assert tuple(data[x] for x in sources(key)[0][2:]) == RAW[key]
        for name, row in zip(*sources(key)):
            raw = data[name]
            assert row == (sum(raw),raw[0]+raw[3])
    print("Verified the 16 further reductions against the same archived results.")


def guess(c):
    return (1+sqrt(1-float(c)**2))/2


def run():
    shots = baseline = 0
    seen = set()
    avg = vavg = Q()
    for key in BASE:
        names, rows = sources(key)
        seen.update(names)
        shots += sum(n for n,k in rows)
        baseline += sum(n for n,k in rows[2:])
        t = [1-Q(2*k,n) for n,k in rows]
        d, mu = sum(t[:2])/2, sum(t[2:])/4
        D = d-mu
        assert 0 < D <= 1-abs(mu)
        v = sum(w*w/n for w,(n,k) in zip([Q(1,2)]*2+[Q(-1,4)]*4,rows))
        low = float(D)-sqrt(2*log(80)*float(v))
        # The two reported bits themselves are a compatible record.
        vec = [[Q(x,sum(r)) for x in r] for r in RAW[key]]
        P = [(a+b)/2 for a,b in zip(vec[0],vec[3])]
        R = [(a+b)/2 for a,b in zip(vec[1],vec[2])]
        leak = sum((a-b)**2/(2*(a+b)) for a,b in zip(P,R) if a+b)
        seen_guess = sum(max(a,b) for a,b in zip(P,R))/2
        assert (2*seen_guess-1)**2 <= leak <= 1-D**2
        avg += D/4
        vavg += v/16
        print(key,"d %.6f  mu %+.6f  D %.6f"%tuple(map(float,(d,mu,D))))
        print("    plug-in guess %.6f   lower D %.6f   simultaneous guess %.6f"
              %(guess(D),low,guess(low)))
        print("    two-bit plug-in guess %.6f   E[b^2] %.6f   D^2+E[b^2] %.6f"
              %tuple(map(float,(seen_guess,leak,D**2+leak))))
    print("Further baseline shots",baseline,"in 16 rows. Shots in this analysis",shots)
    assert len(seen) == 24 and baseline == 7729 and shots == 11608
    low = float(avg)-sqrt(2*log(20)*float(vavg))
    print("Common record, separate equal-weight analysis at one-sided 95 percent.")
    print("Mean D %.6f  lower D %.6f  guess %.6f"%(float(avg),low,guess(low)))
    print("These are conditional bounds. No third record was measured.")


def witnesses():
    for t in (Q(0),Q(1,10),Q(1,3),Q(1)):
        c,b = (1-t*t)/(1+t*t),2*t/(1+t*t)
        P = [(1+b)/2,(1-b)/2]
        R = list(reversed(P))
        assert c*c+b*b==1 and sum(P)==sum(R)==1
        assert sum(max(p,q) for p,q in zip(P,R))/2 == (1+b)/2
        assert (2*b*c)**2 == 4*(1-b*b)*(1-c*c)
    # A constant output has d=mu=1. Definite input parity may be copied.
    print("Four saturating binary examples passed. Constant score gives D=0.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--verify-data"]:
        verify()
    elif sys.argv[1:]:
        raise SystemExit("Use no option or --verify-data")
    run()
    witnesses()
