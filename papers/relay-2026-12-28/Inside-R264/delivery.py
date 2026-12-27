"""A timed receiver with individually flagged, state-independent losses."""
from itertools import combinations
from math import comb
import numpy as np
from turn import emission,slice_state,score,bell_lower
from dual import certificate,small

ALL = tuple(range(1,8))

def table():
    psi,*_ = emission()
    bounds = {}
    for k in range(8):
        for s in combinations(ALL,k):
            state = slice_state(psi,s)
            m,lo,hi,c,_ = score(state,True)
            q = bell_lower(state)
            lo = max(q,lo,c)
            hi = min(hi,(1+np.sqrt(max(0,3*(4*q-1))))/4)
            if k>=5:
                _,l,h,_ = certificate(state)
                lo,hi = max(lo,l-2e-10),min(hi,h+2e-10)
            assert lo<=hi+1e-8
            if k<5:
                l,h,_ = small(state,600,2e-9)
                lo,hi = max(lo,l-2e-10),min(hi,h+2e-10)
            assert lo<=hi+1e-8
            bounds[s] = np.array([lo,max(lo,hi)])
    assert len(bounds)==128
    for s in bounds:
        for i in s:
            assert bounds[s][1]+1e-8>=bounds[tuple(x for x in s if x!=i)][0]
    return bounds

def grouped(bounds,held=ALL):
    return np.array([np.mean([bounds[s] for s in combinations(held,k)],axis=0)
                     for k in range(len(held)+1)])

def delivered(coeff,q):
    k = len(coeff)-1
    return sum(v*comb(k,j)*q**j*(1-q)**(k-j) for j,v in enumerate(coeff))

def crossing(coeff,cut):
    # Exact optimum is monotone by optional erasure. These two numerical
    # polynomial envelopes are monotone too, by their coefficients here.
    assert np.min(np.diff(coeff,axis=0))>=0
    pts = []
    for ix in (1,0):
        a,b = 0.,1.
        for _ in range(48):
            p = (a+b)/2
            if delivered(coeff,p)[ix]<cut:
                a=p
            else:
                b=p
        pts.append((a+b)/2)
    return pts

if __name__=='__main__':
    B = table()
    print("Worst width among 128 numerical brackets %.2e"%max(h-l for l,h in B.values()))
    print("Perfect links. Sink at origin. Light i starts at site 8-i.")
    for t in range(8):
        print("T=%d  %.8f %.8f"%(t,*B[ALL[7-t:]]))
    G = grouped(B)
    print("Uniformly sampled subsets. Mean bounds, not the best subset.")
    for i,g in enumerate(G):
        print("k=%d  %.8f %.8f"%(i,*g))
    print("Independent delivery flags versus common all-or-none delivery. Same marginals.")
    for q in (2/3,8/9,.90,.95,.98,.99,1.):
        alt = B[()]*(1-q)+B[ALL]*q
        print("%.7f    %.8f %.8f    %.8f %.8f"%(q,*delivered(G,q),*alt))
    for cut in (.9,.95,.98):
        print("p=%.2f delivery crossing bracket %.8f %.8f"%(cut,*crossing(G,cut)))
    def speed(t):
        s = np.sqrt(1-t)
        return (1-s)/(1+s)
    def compare(c):
        C = c.copy()
        C[0] = C[-1] = 0.
        assert max(C[1:5])<0<min(C[5:7])
        a,b = 0.,1.
        for _ in range(52):
            t = (a+b)/2
            if delivered(C,t)<0:
                a=t
            else:
                b=t
        return (a+b)/2
    line = np.linspace(B[()],B[ALL],8)
    i = compare(G[:,1]-line[:,0])
    j = compare(G[:,0]-line[:,1])
    print("Unique inner crossing %.9f %.9f   opposite speeds %.9f %.9f"%(i,j,speed(i),speed(j)))
    print("Speed threshold for 95 percent, independent %.9f %.9f"%tuple(map(speed,crossing(G,.95))))
    print("Sign margins",*(("%.5f"%v) for v in np.mean(G-line,axis=1)[1:7]))
    q = 8/9
    assert delivered(G,q)[1] < .95 and delivered(G,q)[0]>.90
