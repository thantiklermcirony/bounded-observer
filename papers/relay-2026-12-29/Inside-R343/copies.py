"""R343. Rational interval check of the copy minimum.
Usage: python -B copies.py PATH_TO_R341 [WITNESS_DIRECTORY]
The pinned R341 interval functions use only the standard library.
"""
import csv,sys
from math import comb
from pathlib import Path
from fractions import Fraction as R

if not __debug__:raise RuntimeError("Enable assertions.")
prev=Path(sys.argv[1]).resolve()
root=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).with_name("witness")
sys.path.insert(0,str(prev))
import cert as c
S=10**50
assert c.S%S==0

def table(name):
    with (root/(name+'.csv')).open(encoding='utf8',newline='') as fh:
        rows=[[R(s)*S for s in r] for r in csv.reader(fh)]
    assert all(x.denominator==1 for r in rows for x in r)
    return [[int(x) for x in r] for r in rows]

def matrix(name,n):
    t=table(name)
    assert len(t)==n and all(len(r)==i+1 for i,r in enumerate(t))
    return [[t[max(i,j)][min(i,j)] for j in range(n)] for i in range(n)]

def pd(a):
    """Check positive definiteness of a symmetric integer matrix.
    Replace each Schur complement by its entrywise floor
    minus the dimension times identity, a lower bound in matrix order.
    """
    assert all(len(r)==len(a) and all(x==a[j][i] for j,x in enumerate(r)) for i,r in enumerate(a))
    while a:
        v=a[0][1:]
        pivot=a[0][0]
        assert pivot>0
        d=len(v)
        a=[[a[i+1][j+1]+((-b*t)//pivot)-(d if i==j else 0)
            for j,t in enumerate(v)] for i,b in enumerate(v)]

def power(interval,k):
    a=c.ONE
    while k:
        if k%2:a=c.mul(a,interval)
        interval=c.mul(interval,interval)
        k//=2
    return a

def data(name):
    cols=["k_phi","k_phi_err"] if name=="Bao60" else ["P0e","P0e_err"]
    rows=[tuple(map(R,r)) for r in c.read_csv(name,["phase_rad"]+cols)]
    assert all(e>0 for _,_,e in rows)
    return rows

def smaller(name,n):
    Y=matrix(name,n+1)
    pd(Y)
    pd([[(comb(n,i)*S if i==j else 0)-v for j,v in enumerate(r)] for i,r in enumerate(Y)])
    worst=R(0)
    for x,m,e in data(name):
        a,b=c.rotation(x/2)
        u=[c.mul(power(a,n-i),power(b,i)) for i in range(n+1)]
        p=c.ZERO
        for i,r in enumerate(Y):
            for j,value in enumerate(r):
                p=c.add(p,c.scale(c.mul(u[i],u[j]),value,S))
        worst=max(worst,max(abs(R(t,c.S)-m) for t in p)/e)
    assert worst<3
    return worst

def gram_base(rows):
    saved={}
    def entry(x):
        x=abs(x)
        if x not in saved:saved[x]=c.rotation(x/2)[0]
        return saved[x]
    return [[entry(x-y) for y,_,_ in rows] for x,_,_ in rows]

def gram(base,n):
    def entry(t):
        lo,hi=power(t,n)
        v=((lo+hi)*S+c.S)//(2*c.S)
        assert (v-1)*c.S<=lo*S<=hi*S<=(v+1)*c.S
        return v
    return [[entry(t) for t in r] for r in base]

def test():
    g=c.split_table("gates",["trace","step","a_real","a_imag","b_real","b_imag"])
    weights=c.split_table("witness",["trace","row","weight"])
    print("Diamond         copies  upper bars   fewer copies lower bars")
    total=0
    for name in c.NAMES[:-1]:
        k,n,_,lower=c.verify(name,g[name],weights[name])
        upper=smaller(name,n)
        print(f"{name:14} {n:5d}   {c.show(upper,True)}    {c.show(lower,False)}")
        total+=k
    rows=data("Bao60")
    m=len(rows)
    assert m==122 and total+m==273
    base=gram_base(rows)

    G=gram(base,1035)
    Y=matrix("yes",m)
    pd(Y)
    pd([[G[i][j]-v-(m if i==j else 0) for j,v in enumerate(r)]
        for i,r in enumerate(Y)])
    upper=max(abs(R(Y[i][i],S)-u)/e for i,(_,u,e) in enumerate(rows))
    assert upper<3

    G=gram(base,1034)
    Z=matrix("dual",m)
    v=[t for t, in table("weights")]
    assert len(v)==m
    pd(Z)
    pd([[a-(v[i] if j==i else 0) for j,a in enumerate(r)] for i,r in enumerate(Z)])
    score=sum(w*y for w,(_,y,e) in zip(v,rows))
    den=sum(abs(w)*e for w,(_,y,e) in zip(v,rows))
    # tr(Z G), rounded up in common units of 1/S.
    bound=R(sum(z*a+abs(z) for r,t in zip(Z,G) for z,a in zip(r,t)),S)
    lower=(score-bound)/den
    assert lower>3
    print("Bao60          1035    "+c.show(upper,True)+"    "+c.show(lower,False))
    print("All 273 rows checked. The minimum for Bao60 is 1035 equatorial copies.")
    print("Positive definiteness checked by integer Schur complements with downward rounding.")
    print("One fixed binary measurement per trace. Printed angles, three bars per row.")
if __name__=="__main__":test()
