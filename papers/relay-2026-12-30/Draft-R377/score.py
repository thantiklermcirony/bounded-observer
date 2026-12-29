"""Predeclared binary two-symbol forecast, not an automatic test of nature."""
import argparse
import math
from pathlib import Path
from random import Random


def score(bits, every=False, level=0.05, flip=False, inspect=False):
    if len(bits)<2 or set(bits)-set("01"):
        raise ValueError("Need at least two consecutive binary marks.")
    if not 0<level<1:
        raise ValueError("Error level must lie in (0,1).")
    n=len(bits)-1
    # Fixed ahead of time. P(next different from penultimate) = 881/1250.
    # First forecast fair. Integer numerators throughout.
    cost=switch=0
    for j in range(n):
        a=625 if not j else (881 if bits[j-1]=='0' else 369)
        cost+=2*(1250*int(bits[j+1])-a)**2
        switch+=int((bits[j]!=bits[j+1])!=flip)
    advantage=(switch*1250**2-cost)/1250**2
    s=advantage/n
    penalty=-math.log(level)
    if inspect:
        penalty+=math.log(n)+math.log(n+1)
    # A prespecified finite mixture, no choice of tilt after seeing the score.
    # The path reference always has reversible unmarked motion.
    tilts=[2.**(-j) for j in range(1,10)]
    def psi(t):
        return t*t/(2*(1-t))
    lw=[t*advantage-n*psi(t) for t in tilts]
    m=max(lw)
    logmean=m+math.log(math.fsum(math.exp(w-m) for w in lw)/len(lw))
    # Under paired label balance. The exponent may use the observed s by
    # monotonicity of the fixed-horizon tail, unlike a path confidence tilt.
    minuslog=n*max(0,s)**2/(2*(1+max(0,s)) if every else 32)
    return n,switch/n,cost/(n*1250**2),s,minuslog,penalty,2*(logmean-penalty)


def show(bits,**opts):
    n,d,loss,s,g,h,lower=score(bits,**opts)
    print("Transitions %d, reversed-label mismatch %.6f, Brier loss %.6f"%(n,d,loss))
    print("Mean advantage %.6f, balance test exponent %.6f, required %.6f"%(s,g,h))
    print("Reject paired label balance under the protocol:",g>=h)
    if n==4000 and not opts.get("flip",False) and not opts.get("inspect",False):
        # Integer cost grid, at least 1/1250**2 between possible sums.
        print("Paper test: reject even-state reversibility at fixed 4000:",s>=.05)
    print("Realized path log ratio lower confidence limit %.6f nats"%lower)


def ring(n,seed):
    rng=Random(seed)
    site=rng.randrange(4)
    bits=[]
    for i in range(n+1):
        site=(site+(1 if rng.randrange(10) else -1))%4
        bits.append(str((site//2)^int(rng.randrange(10)==0)))
    return ''.join(bits)


def check():
    assert score("01")[3]==.5 and score("01",flip=True)[3]==-.5
    assert score("000")[2]==(625**2+881**2)/1250**2
    for case in ("0","11x","0 1",""):
        try:
            score(case)
        except ValueError:
            continue
        raise AssertionError("Invalid string accepted")
    print("Synthetic noisy four-site ring. Even hidden states and labels.")
    bits=ring(8000,3747)
    print("Every jump counted. Single planned horizon. Error level 0.05.")
    show(bits,every=True)
    print("Same bits. Allowing unmarked motion. Single planned horizon.")
    show(bits)
    print("Same bits. Every jump counted. Error spending across all prefixes.")
    show(bits,every=True,inspect=True)
    print("Synthetic iid control. Every jump counted. Single planned horizon.")
    r=Random(739)
    show("".join(str(r.randrange(2)) for _ in range(8001)),every=True)
    print("Paper test on first 4000 transitions of same synthetic ring.")
    show(bits[:4001])
    print("Negative path limits are valid and intentionally retained.")


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("record",type=Path,nargs="?",help="ASCII 0 and 1 with optional whitespace")
    ap.add_argument("--every",action="store_true",help="assert every physical jump is counted")
    ap.add_argument("--flip",action="store_true",help="reverse labels exchange 0 and 1")
    ap.add_argument("--inspect",action="store_true",help="allow all prefix inspections from fixed start")
    ap.add_argument("--level",type=float,default=.05)
    args=ap.parse_args()
    if args.record is None:
        check()
    else:
        print("Assumes a stationary typical event and physical reversal as in Path.md.")
        print("Every jump counted:",args.every,"Labels swap:",args.flip,
              "All prefix spending:",args.inspect,"Error level:",args.level)
        show(''.join(args.record.read_text('ascii').split()),every=args.every,
             level=args.level,flip=args.flip,inspect=args.inspect)
