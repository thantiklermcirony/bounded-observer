"""Exact interpolation for the R190 demonstrations."""
from fractions import Fraction as Q

def solve(rows):
    n=len(rows)
    rows=[[Q(x) for x in row] for row in rows]
    for i in range(n):
        j=next(j for j in range(i,n) if rows[j][i])
        rows[i],rows[j]=rows[j],rows[i]
        rows[i]=[x/rows[i][i] for x in rows[i]]
        for r in range(n):
            if r!=i:
                rows[r]=[x-rows[r][i]*y for x,y in zip(rows[r],rows[i])]
    return [row[-1] for row in rows]

def line(data,n):
    rows=[]
    for t,v in data:
        rows.append([t**j for j in range(n+1)]+[-v*t**j for j in range(n)]+[v*t**n])
    sol=solve(rows)
    den=sol[n+1:]+[Q(1)]
    residual=[x-sol[n]*y for x,y in zip(sol[:n],den)]
    return den,[z/residual[-1] for z in residual]+[Q(0)]

def cross(L,R):
    p,d=L
    q,e=R
    delta=q[-2]-p[-2]
    j=next(j for j in range(len(d)) if d[j]!=e[j])
    alpha=(q[j]-p[j]-delta*e[j])/(d[j]-e[j])
    ans=[x+alpha*y for x,y in zip(p,d)]
    assert ans==[x+(alpha-delta)*y for x,y in zip(q,e)]
    return ans

def evaluate(coef,s):
    return sum(c*s**i for i,c in enumerate(coef))
