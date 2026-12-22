"""Unlabelled-by-edge experiment. Only signed return tables enter the decoder.
Exact fractions. No samples are used. Run from this directory without -O.
"""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from modes import mul, cheb

if not __debug__:
    raise RuntimeError("Use assertions.")

def forward(n, edges, v=F(4,5)):
    # x is a configuration. A column of X is an observable on configurations.
    I, states = range(n), range(1<<n)
    signs = [[1-2*((x>>i)&1) for i in I] for x in states]
    weights = [prod((1+v*s[i]*s[j] for i,j in edges),start=F(1)) for s in signs]
    total = sum(weights)
    dual = [[weights[x]*signs[x][i]/total for x in states] for i in I]
    rate = (1+v*v)*(1+3*v*v)/(8*n)
    flips = [[(y,rate*weights[y]/(weights[x]+weights[y]))
              for y in (x^(1<<i) for i in I)] for x in states]
    def move(X):
        return [[u+sum(r*(X[y][j]-u) for y,r in flips[x])
                 for j,u in enumerate(row)] for x,row in enumerate(X)]
    Z = signs
    M, C = [], []
    for t,Y in enumerate(cheb(move,signs,n)):
        if t: Z=move(Z)
        M.append(mul(dual,Y))
        C.append(mul(dual,Z))
    return M,C

def decode(table):
    pairs = list(combinations(range(len(table[0])),2))
    first = {(i,j):next((t for t,z in enumerate(table)
                     if z[i][j]!=table[0][i][j]),None) for i,j in pairs}
    edges = {(i,j) for i,j in pairs if table[2][i][j]<table[0][i][j]}
    return edges,first

def check(n, edges):
    M,C = forward(n,edges)
    found,first = decode(M)
    assert found==set(edges)
    assert decode(C)==(found,first)
    adj=[set() for _ in range(n)]
    for i,j in edges:
        adj[i].add(j)
        adj[j].add(i)
    for i in range(n):
        dist={i:0}
        queue=[i]
        for k in queue:
            for j in adj[k]:
                if j not in dist:
                    dist[j]=dist[k]+1
                    queue.append(j)
        for j in range(i+1,n):
            t=first[i,j]
            if j not in dist:
                assert t is None
                continue
            assert t==dist[j]+1
            assert M[t][i][j]-M[0][i][j]==2**dist[j]*(C[t][i][j]-C[0][i][j])<0
    return M,C,first

def examples():
    line=[(i,i+1) for i in range(5)]
    for name,edges in [('Line',line),('Shortcut',line+[(1,4)]),
                       ('Ring',line+[(0,5)]),('Break',line[:2]+line[3:])]:
        M,C,Ft=check(6,edges)
        # The stored numbers are drops, each computed before rounding.
        def drops(W,i,j):
            return [float(W[0][i][j]-z[i][j]) for z in W]
        yield dict(name=name,pairs=[dict(i=i,j=j,w=drops(M,i,j),c=drops(C,i,j))
                                     for i,j in Ft])

if __name__=='__main__':
    count=pairs=0
    for n in range(1,5):
        allpairs=list(combinations(range(n),2))
        for bits in range(1<<len(allpairs)):
            check(n,[p for k,p in enumerate(allpairs) if (bits>>k)&1])
            count+=1
            pairs+=len(allpairs)
    print('All',count,'labelled graphs on 1..4 sites,',pairs,'distinct-site pair tests passed.')
    for case in examples():
        pairs=case['pairs']
        edge=[p['w'][2] for p in pairs if p['w'][2]>0]
        a=next(p for p in pairs if (p['i'],p['j'])==(0,5))
        t=next((k for k,d in enumerate(a['w']) if d),None)
        print(case['name'],len(edge),'edges, smallest step-2 edge drop %.10g'%min(edge))
        if t:
            print('A-F first step %d, wave drop %.10g, classical %.10g, ratio %d'%
                  (t,a['w'][t],a['c'][t],2**(t-1)))
        else: print('A-F unchanged through step 6, separate components.')
    print('60 further pairs. Exact fractions before display. PASS.')
