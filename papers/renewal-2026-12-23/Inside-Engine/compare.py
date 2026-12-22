"""Exact clock counts, primitive alternatives and extra hidden frequencies."""
from fractions import Fraction as Q
from itertools import combinations,product
from collections import Counter,defaultdict
from math import gcd,log2,sqrt
import numpy as np
regular=[1,3,5,7]
sparse=[7,11,17,19]
def labels(pos):
    levels=[*pos,*[-z for z in pos]]
    n=len(levels)
    assert all(x%2 for x in levels)
    a=sorted(((k-1)//2 for k in levels),key=lambda j:j%n)
    assert [x%n for x in a]==list(range(n))
    return a

def sectors(a):
    g=defaultdict(list)
    for i,x in enumerate(a):
        for j,y in enumerate(a):
            g[x+y].append((i,j))
    return g
def optimum(a):
    n=len(a)
    blocks=sectors(a)
    S=sorted(a)
    miss=sum(x+z-y not in S for x,y,z in combinations(S,3))
    E=sum(len(v)**2 for v in blocks.values())
    assert 3*E+12*miss==2*n**3+n
    assert (not miss)==(len({t-s for s,t in zip(S,S[1:])})==1)
    return Q(E,n**3),miss
def readouts(a):
    n=len(a)
    u=np.exp(-2j*np.pi*np.outer(a,np.arange(n))/n)/sqrt(n)
    f=np.stack([np.kron(u[:,0],u[:,d]) for d in range(n)])
    energy=np.add.outer(a,a).ravel()
    keep=(energy[:,None]==energy)
    rho=np.array([np.outer(v,v.conj())*keep for v in f])
    # Unrestricted equal-prior dual certificate on the energy blocks.
    rad=np.array([sum(energy==z) for z in energy])
    dual=np.diag(rad/n**3)
    target=float(optimum(a)[0])
    assert np.allclose(rho.mean(0),np.eye(n*n)/(n*n))
    assert abs(dual.trace()-target)<1e-12
    povm=[]
    local=[]
    for d,D in enumerate(rho):
        assert np.linalg.eigvalsh(dual-D/n).min()>-1e-11
        AB=D.reshape((n,n,n,n))
        for t1,t2 in [(0,2),(1,3)]:assert np.allclose(np.trace(AB,axis1=t1,axis2=t2),np.eye(n)/n)
        states=[np.kron(u[:,j],u[:,(j+d)%n]) for j in range(n)]
        local.append(sum(np.outer(v,v.conj()) for v in states))
        povm.append(n*D)
        assert np.allclose(local[-1]*keep,povm[-1])
    assert np.allclose(sum(povm),np.eye(n*n))
    C=np.array([[np.trace(D@E).real for E in local] for D in rho])
    assert np.allclose(C.sum(1),1) and np.allclose(C.diagonal(),target)
    return C[0]
def enlarged(n,mult):
    assert mult%2==1
    size=n*mult
    seq=list(range(-size//2,size//2))
    counts=[]
    for s,w in sectors(seq).items():
        q=Counter(seq[y]%n for _,y in w)
        counts.append(sum(sqrt(k) for k in q.values())**2/(n*size**2))
    return sum(counts)
def run():
    print('     frequencies in positive half       gcd  missing    optimum  shared order (bits)')
    for p in [regular,[1,3,5,9],sparse,[3,9,15,21]]:
        a=labels(p)
        P,d=optimum(a)
        I=sum(len(x)*log2(len(x)) for x in sectors(a).values())/len(a)**2
        print('%36s %5d %7d %11s %14.6f'%(str(p),gcd(*p),d,P,I))
        print('  probabilities given zero offset', ' '.join('%.6f'%abs(x) for x in readouts(a)))
    print('Primitive representatives: shifts by -1, 0 or 1 full windings per positive base line')
    for n in (4,6,8,10,12):
        counts=Counter()
        for shift in product([-1,0,1],repeat=n//2):
            p=[1+2*j+2*n*k for j,k in enumerate(shift)]
            if gcd(*p)!=1:continue
            P,_=optimum(labels(p))
            assert Q(3*(n-1),n*n)<=P<=Q(2*n*n+1,3*n*n)
            counts[P]+=1
        print(' n=%2d  tested %3d  min %8s  max %8s  maximisers %d'%(n,sum(counts.values()),
              min(counts),max(counts),counts[max(counts)]))
    print('Eight tick states, enlarged orbit')
    for mult in [1,3,5,7,15,31]:
        print(' orbit dimension %3d    score %.7f'%(8*mult,enlarged(8,mult)))
if __name__=='__main__':run()
