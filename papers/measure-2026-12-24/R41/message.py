"""R41. Integer midpoint enumeration and direct channel checks."""
from itertools import product
from fractions import Fraction as Q
from math import prod,sqrt
import numpy as np

words=list(product((1,-1),repeat=3))
sigma=np.array([prod(w) for w in words])
def rows(k):
    a,b,c,d,e,f,g,h=[1]+[(-1)**((k>>j)&1) for j in range(7)]
    return (3*a+3*g+c+e,-3*e-3*h+f+g,3*a+3*d+c+b,-3*b-3*h+f+d)
def vertex(k):
    A=rows(k)
    signs=np.array([1]+[(-1)**((k>>j)&1) for j in range(7)])
    V=np.diag(np.exp(1j*np.pi*sigma/4)*signs)
    hits=[];messages=[]
    for idle in (2,0):
        # Basis is ordered as local record then idle system.
        idx=[j for j,w in sorted(enumerate(words),key=lambda u:tuple([-x for i,x in enumerate(u[1]) if i!=idle]+[-u[1][idle]]))]
        U=V[np.ix_(idx,idx)].reshape(4,2,4,2)
        weights=np.array([3,1,1,3])/8
        D=np.exp(1j*np.pi*np.array([1,-1,-1,1])/4)
        ops=[U[:,c,:,c] for c in range(2)]
        clock=sum(abs(weights@(np.conj(D)*v.diagonal()))**2 for v in ops)/2
        hits.append(clock)
        v=abs(weights@np.diag(ops[0].conj().T@ops[1]))
        prob=.5+.5*sqrt(max(0,1-v**2))
        messages.append(prob)
        # Direct Helstrom score for a uniform ensemble of four labelled states.
        states=[np.sqrt(weights)*np.exp(1j*j*np.pi*np.arange(4)/2) for j in range(4)]
        def projector(x):return np.outer(x,x.conj())
        assert np.max(abs(sum(map(projector,states))/4-np.diag(weights)))<1e-12
        for phi in states:
            out=[projector(op@phi) for op in ops]
            actual=.5+abs(np.linalg.eigvalsh(out[0]-out[1])).sum()/4
            assert abs(actual-prob)<1e-7
    assert abs(sum(hits)/2-sum(r*r for r in A)/256)<1e-12
    return sum(r*r for r in A),messages,hits

def main():
    V={k:vertex(k) for k in range(128)}
    for local in [False,True]:
        good=168 if local else 200
        domain=[k for k in V if not local or k.bit_count()%2==0]
        winners=[k for k in domain if V[k][0]==good]
        assert winners==([20,48,65,72] if local else [16,73])
        gap=Q(good-max(V[k][0] for k in domain if k not in winners),256)
        points=[tuple(s*x for x in rows(k)) for k in winners for s in (-1,1)]
        distances=[sum((x-y)**2 for x,y in zip(a,b)) for i,a in enumerate(points) for b in points[i+1:]]
        sep=Q(min(distances),256)
        assert gap>0 and sep>0
        print("pairwise" if local else "unrestricted", "gap",gap,"minimum squared separation",sep)
        for k in winners:
            v,m,h=V[k]
            expected=[.5,1] if local else [.5+sqrt(7)/8]*2
            assert max(abs(i-j) for i,j in zip(sorted(m),expected))<1e-7
            print("%2d"%k,rows(k),"clock %.6f %.6f"%tuple(h),"message %.9f %.9f"%tuple(m))
        for eps in [1e-5,1e-4]:
            small=float(eps/gap)
            eta=small+2*eps/(float(sep)*(1-small))
            print("deficit %.5f sufficient message tolerance %.8f"%(eps,sqrt(6*eta)))
    print("128 sign assignments, 1024 phase-labelled input checks.")
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
