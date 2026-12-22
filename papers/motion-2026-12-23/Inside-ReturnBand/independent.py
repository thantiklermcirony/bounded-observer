"""A second solver uses exact Gaussian elimination. No spectral factorization."""
from fractions import Fraction as Q
from itertools import combinations
from bands import windows,build,verify

def independent(grid,P,n):
    # Normalize one measure. Match each moment of every other shifted grid to it.
    A=[[Q(x%1==P[0]) for x in grid]+[Q(1)]]
    for a in P[1:]:
        for j in range(n):
            A.append([(int(x%1==a)-int(x%1==P[0]))*x**j for x in grid]+[Q(0)])
    k=0
    for j in range(len(grid)):
        r=next((i for i in range(k,len(A)) if A[i][j]),None)
        if r is None:continue
        A[k],A[r]=A[r],A[k]
        A[k]=[x/A[k][j] for x in A[k]]
        for i in range(len(A)):
            if i!=k and A[i][j]:A[i]=[x-A[i][j]*y for x,y in zip(A[i],A[k])]
        k+=1
    if any(not any(row[:-1]) and row[-1] for row in A):return None
    assert k==len(grid),'not unique'
    return [row[-1] for row in A[:k]]

def walk(grid,n):
    # Build the laws by splitting probability between adjacent sites.
    P=sorted(set(x%1 for x in grid))
    G={a:[x for x in grid if x%1==a] for a in P}
    roots={x[0]-j for x in G.values() for j in range(n-len(x))}
    D={}
    for a,lattice in G.items():
        weights={lattice[0]:Q(1)}
        d=n-len(lattice)
        for z in sorted(roots):
            if z%1==a:continue
            d+=1
            new={}
            for x,p in weights.items():
                stay=(1+x-z)/d
                assert 0<stay<1
                new[x]=new.get(x,0)+p*stay
                new[x+1]=new.get(x+1,0)+p*(1-stay)
            weights=new
        D[a]=weights
    return D

def check():
    cases=0
    for n in (1,2,3,4,5,6,7):
        for k in range(1,5):
            for extra in combinations([Q(1,19),Q(3,8),Q(9,17),Q(11,12)],k):
                P=[Q(0),*extra]
                for _,g in windows(P,n):
                    weights=independent(g,P,n)
                    assert min(weights)>0
                    assert independent(g[:-1],P,n) is None
                    D=walk(g,n)
                    assert D==build(g,n)
                    assert weights==[D[x%1][x] for x in g]
                    cases+=1
    print(cases,'windows. Linear solution, probability walk and generating polynomial agree.')
    print(cases,'windows with final node removed. No signed solution.')
    # Count of physically occupied energies need not be the window count above threshold.
    D={}
    for lo,hi in [(-5,3),(-3,5),(-15,1)]:
        x,y=Q(lo,8),Q(hi,8)
        D[y]={x:y/(y-x), y:-x/(y-x)}
    assert verify(D,3)==[Q(1),Q(0),Q(15,64)]
    assert sum(map(len,D.values()))==6<7
    print('Wider support counterexample. Six occupied energies, three phases, equal moments 1,0,15/64.')
    print('Full width 5/2, minimum width',min(windows(D,3))[0])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()
