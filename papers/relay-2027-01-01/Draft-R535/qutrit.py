"""Exact Gaussian-rational check of the protected qutrit bound. Python standard library."""
from fractions import Fraction as F
from itertools import combinations,product
R=range(3)
upper=list(combinations(R,2))
eye=tuple(map(F,[1,1,1,0,0,0,0,0,0]))
def add(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))
def mul(r,a):
    return tuple(r*x for x in a)
def trace(a,b):
    return sum(x*y*(1 if j<3 else 2) for j,(x,y) in enumerate(zip(a,b,strict=True)))

# Diagonal, real upper 01 02 12, imaginary upper 01 02 12.
def outer(x,y):
    return tuple([x[i]**2+y[i]**2 for i in R]+
                 [x[i]*x[j]+y[i]*y[j] for i,j in upper]+
                 [y[i]*x[j]-x[i]*y[j] for i,j in upper])

def minors(H):
    a,b,c,x,y,z,s,t,u=H
    A=x*x+s*s
    B=y*y+t*t
    C=z*z+u*u
    real=(x*z-s*u)*y+(x*u+s*z)*t
    return a,b,c,a*b-A,a*c-B,b*c-C,a*b*c+2*real-a*C-b*B-c*A

def encode(r):
    zero=(F(0),)*3
    edges={}
    for i in range(4):
        edges[i,i+4]=outer(r[i],zero)
        for k in (i,i+4):
            a=r[i];d=mul(1 if k<4 else -1,r[(i+1)%4])
            p=outer(add(a,d),zero) if i==0 else outer(a,d)
            edges[k,(k+1)%8]=mul(F(1,2),p)
    assert all(trace(p,eye)==trace(p,p)==1 and min(minors(p))>=0 for p in edges.values())
    return edges

def observables(edges):
    M=[[x*(1 if k<3 else 2) for k,x in enumerate(p)]+
       [F(i in edge) for i in range(8)] for edge,p in edges.items()]
    piv=[]
    for c in range(9):
        t=len(piv)
        k=next((k for k in range(t,len(M)) if M[k][c]),None)
        if k is None:continue
        M[t],M[k]=M[k],M[t]
        M[t]=[v/M[t][c] for v in M[t]]
        for i in range(len(M)):
            if i!=t:
                M[i]=[v-M[i][c]*u for v,u in zip(M[i],M[t],strict=True)]
        piv.append(c)
    assert len(piv)==8 and not any(map(any,M[8:]))
    vals=[tuple(M[piv.index(j)][9+i] if j in piv else F(0) for j in range(9))
          for i in range(8)]
    mean=tuple(sum(x)/8 for x in zip(*vals))
    vals=[add(add(a,mul(-1,mean)),mul(F(1,4),eye)) for a in vals]
    # The remaining free direction is orthogonal to all projectors.
    free=next(j for j in range(9) if j not in piv)
    null=tuple(-M[piv.index(j)][free] if j in piv else F(1) for j in range(9))
    vals=[add(a,mul((trace(eye,null)/4-trace(a,null))/trace(null,null),null)) for a in vals]
    assert tuple(sum(x) for x in zip(*vals))==mul(2,eye)
    assert all(trace(a,p)==int(i in e) for i,a in enumerate(vals)
               for e,p in edges.items())
    return vals

def check(edges,vals,b,eta,show=False):
    d=1-b*b
    C=1+eta-d/4
    ideal=((29+7*b)/36)**2
    H=[add(mul(1+eta,eye),mul(-d,a)) for a in vals]
    assert tuple(sum(x)/8 for x in zip(*H))==mul(C,eye)
    cases=[minors(add(H[i],mul(-(b*b if i in e else 1),p)))
           for i in range(8) for e,p in edges.items()]
    least=tuple(min(x) for x in zip(*cases))
    if show:
        assert min(least)>0 and C<ideal
        print("Miss amplitude",b,"slack",eta)
        print("All 96 matrices positive definite. Least principal minors:")
        print(" ".join(map(str,least)))
        print("Classical bound",C,f"{float(C):.12f}")
        print("Clean design",ideal,f"{float(ideal):.12f}")
        print("Certified gap",ideal-C,f"{float(ideal-C):.12f}")
    return min(least)>0 and C<ideal

cycle=(0,2,5,1,6,4,3,7)
rows=list(product(range(2),repeat=2))
masks={frozenset(cycle.index(2*i+j) for i,row in enumerate(rows)
                 for j in range(2) if answers[rule[i]][j]!=row[j])
       for rule in product(range(2),repeat=4) for answers in product(rows,repeat=2)}
r=[tuple(F(x,3) for x in v) for v in [(3,0,0),(0,3,0),(1,2,2),(2,1,-2)]]
edges=encode(r)
assert {frozenset(p) for p in edges}=={s for s in masks if len(s)==2}
assert all(any(set(p)<=s for p in edges) for s in masks)
assert all(any(set(p).isdisjoint(q) for p in edges) for q in combinations(range(8),4))
vals=observables(edges)
print("All 70 four-question intersections and 96 interpolations verified.")

for H in vals:
    assert all((20*x).denominator==1 for x in H)
    print("20F:"," ".join(str(int(20*x)) for x in H))
assert check(edges,vals,F(124,125),F(1,2250),True)

# Independently compare both integer tables to the input of the Lean check.
from pathlib import Path
from ast import literal_eval
source=Path(__file__).with_name("Witness.lean").read_text("utf8")
def table(name):
    text=source.split("def "+name+" :",1)[1].split(":= [",1)[1].split("]",1)[0]
    return literal_eval("["+text+"]")
assert table("frames")==[mul(20,H) for H in vals]
assert table("records")==[(i,j,mul(18,H)) for (i,j),H in edges.items()]
assert 2812500*(1+F(1,2250))==2813750
assert 2812500*(1-F(124,125)**2)==2241*20
assert 2812500*F(124,125)**2==153760*18
assert 2812500==156250*18
print("Lean input matched all 8 signed rows, 12 pure projectors and integer scales.")
