"""Single-copy memory experiment. No inputs means deterministic model tests.
Use python -B memory.py <counts.csv> to score an independent fixed-size trial.
No external service is contacted. See MEMORY.md for the protocol.
"""
from math import sqrt,log
from itertools import product
from fractions import Fraction as F
import csv,sys
from pathlib import Path

def matrix(rows):
    return tuple(tuple(F(v) for v in r) for r in rows)

def eye(n):
    return matrix([[a==b for b in range(n)] for a in range(n)])

def mul(*args):
    a=args[0]
    for b in args[1:]:
        assert len(a[0])==len(b)
        a=matrix([[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a])
    return a

def kron(a,b):
    return matrix([[x*y for x in r for y in s] for r in a for s in b])

def mix(a,b,s=F(1,2),t=F(1,2)):
    return matrix([[s*x+t*y for x,y in zip(r,c)] for r,c in zip(a,b)])
def scale(a,c):return mix(a,a,c,0)
def tr(a):return tuple(zip(*a))

def operators():
    # Evaluate in the original computational basis.
    i=eye(2)
    x=matrix([[0,1],[1,0]])
    z=matrix([[1,0],[0,-1]])
    H=matrix([[1,1],[1,-1]])
    h2=scale(kron(H,H),F(1,2))
    P=matrix([[(j-1)%4==k for j in range(4)] for k in range(4)])
    A=kron(z,i)
    B=scale(kron(x,x),F(-1,2))
    C=scale(kron(x,i),F(-1,4))
    raw=A
    for n in range(1,25):
        for _ in range(2):
            raw=mix(raw,mul(tr(P),raw,P))
        assert mul(h2,raw,h2)==scale((B,C)[(n-1)%2], F(-1,4)**((n-1)//2))
    # Encoders use the X basis on qubit two. Change back with integer
    # Hadamards on either side and an overall normalization of one half.
    h=kron(i,H)
    def pull(ks,M):
        a,b=[mul(tr(k),M,k) for k in ks]
        return mul(h,mix(a,b),h)
    plus=matrix([[1,0,0,0],[0,0,1,0],[0,0,0,0]])
    minus=matrix([[0,1,0,0],[0,0,0,0],[0,0,0,1]])
    Q=(plus,minus)
    a=matrix([[1,0,0],[0,-1,0],[0,0,-1]])
    b=scale(matrix([[0,-1,1],[-1,0,0],[1,0,0]]),F(1,2))
    c=scale(matrix([[0,-1,-1],[-1,0,0],[-1,0,0]]),F(1,4))
    assert [pull(Q,m) for m in [eye(3),a,b,c]]==[eye(4),A,B,C]
    for m in b,c:
        assert m==tr(m) and sum(x*x for x in m[0])<=1
    keep=(plus[:2],(minus[0],minus[2]))
    twist=(keep[0],mul(z,keep[1]))
    for pair in (keep,twist):
        assert pull(pair,i)==eye(4) and pull(pair,z)==A
    assert pull(twist,scale(x,F(-1,2)))==B
    # Shared fair schedule. Mismatched branches return a fair sign.
    assert scale(pull(twist,scale(x,-1)),F(1,2))==B
    assert scale(pull(keep,scale(x,F(-1,2))),F(1,2))==C
    print("Exact operator identities: 24 future queries, qutrit, one-step qubit and shared bit.")

def settings():
    for h in (1,-1):
        for q in "ABC":
            for axis in ("XYZ" if q=="A" else "XY"):
                for sign in (1,-1):
                    yield h,axis,sign,q

def ideal(key):
    h,axis,sign,q=key
    contrast={"A":int(axis=="Z"),"B":F(-h,2)*int(axis=="X"),
              "C":F(-1,4)*int(axis=="X")}[q]
    return (1+sign*F(contrast))/2

def read(path):
    with path.open(newline="",encoding="utf-8-sig") as file:
        data=csv.DictReader(file)
        if data.fieldnames!=["h","axis","sign","query","plus","trials"]:
            raise ValueError("Read the exact column names in MEMORY.md.")
        obs={}
        for row in data:
            k=int(row["h"]),row["axis"],int(row["sign"]),row["query"]
            y,n=int(row["plus"]),int(row["trials"])
            if k in obs or not (0<=y<=n and n>0):raise ValueError("Duplicate or invalid counts")
            obs[k]=(y,n)
        if set(obs)!=set(settings()):raise ValueError("Need all 28 settings exactly once.")
    return obs

def score(obs,alpha=0.01):
    def p(k):
        y,n=obs[k]
        return F(y,n)
    def d(h,axis,q):return p((h,axis,1,q))-p((h,axis,-1,q))
    def off(h,q):return complex(d(h,"X",q),-d(h,"Y",q))
    r=min(float(d(h,"Z","A")) for h in (1,-1))
    s=max(abs(off(h,"A")) for h in (1,-1))
    E=max(max(abs(off(h,"B")+h/2),abs(off(h,"C")+1/4)) for h in (1,-1))
    radius=sqrt(log(2*len(obs)/alpha)/(2*min(n for _,n in obs.values())))
    upper=max(1-r+2*radius,s+2*sqrt(2)*radius,E+2*sqrt(2)*radius)
    print(f"r={r:.6f} s={s:.6f} E={E:.6f} simultaneous 99% upper score={upper:.6f}")
    print("Below 0.08 under protocol assumptions" if upper < 0.08 else "Inconclusive at 0.08")
    return upper

def run():
    operators()
    e=(3-sqrt(7))/8
    assert abs((1-2*e)**2+(.5-2*e)**2-1)<1e-14
    print(f"Sharp classical worst-case probability error {e:.9f}.")
    assert F(23,25)**2+F(21,50)**2>1
    assert (F(2,25)+F(1,25)+F(2,23))**2<F(1,20)
    if len(sys.argv)==2:
        score(read(Path(sys.argv[1])))
        return
    assert len(sys.argv)==1
    # Expected frequencies as integer counts. No physical observations.
    print("Synthetic ideal frequencies at 32768 per setting. No random sampling.")
    assert score({k:(int(32768*ideal(k)),32768) for k in settings()})<0.08
    print("Synthetic classical fair coin control.")
    assert score({k:(16384,32768) for k in settings()})>0.08

if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions.")
    run()
