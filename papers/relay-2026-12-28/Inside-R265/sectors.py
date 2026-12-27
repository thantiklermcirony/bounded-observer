"""How accurately can old emissions recover one Bell partner if all time stamps are lost?"""
import numpy as np
from math import comb
from recovery import emission,slice_state,certificate,small
from itertools import combinations

def independent(z):
    # The full independent twirl is a classical basis measurement.
    blocks=np.einsum('axr,bxr->xab',z,z.conj())
    return np.linalg.eigvalsh(blocks)[:,-1].sum()/2

def joint(z,period):
    # Common time twirls weight classes. The state in each class is unnormalized.
    weights=np.array([i.bit_count()%period for i in range(z.shape[1])])
    results=[]
    for j in np.unique(weights):
        w=z[:,weights==j,:]
        mass=np.vdot(w,w).real
        w=w/np.sqrt(mass)
        s=w.shape[1]
        if s==1:
            lo=hi=independent(w)
        elif s<8:
            lo,hi,_=small(w,2000,1.e-10)
        else:
            _,lo,hi,_=certificate(w)
        assert hi-lo<1.e-5 and lo-hi<1.e-10
        results.append([s,mass,lo,hi])
    assert abs(sum(x[1] for x in results)-1)<1e-12
    return np.sum([p*np.array([u,v]) for _,p,u,v in results],axis=0)

def data():
    psi,*_=emission()
    allsets=tuple(range(1,8))
    z=slice_state(psi,allsets)
    g=np.array([np.mean([independent(slice_state(psi,s)) for s in combinations(allsets,k)])
                for k in range(8)])
    b=np.array([joint(z,h) for h in range(1,9)])
    return g,b

def values(g,b,q):
    I=sum(comb(7,k)*q**k*(1-q)**(7-k)*x for k,x in enumerate(g))
    C=q*b[-1].mean()+(1-q)*g[0]
    encoded=q*b[0].mean()+(1-q)*g[0]
    return I,C,encoded

if __name__=="__main__":
    g,b=data()
    print("Seven old outputs. Bell score after a common unobserved phase.")
    print("order   numerical lower   numerical upper")
    for h,(l,u) in enumerate(b,1):
        print("%2d        %.9f       %.9f"%(h,l,u))
    print("Order 8 also applies to every higher order and the uniform circle for seven labels.")
    print("Independent hidden phases. Average Bell recovery by number of old pieces delivered.")
    print(" ".join("%.7f"%x for x in g))
    assert g.max()<=.5 and abs(b[0].mean()-.988526522)<1.e-8
    line=np.linspace(g[0],b[-1,0],8)
    print("Common lower minus independent, coefficients",*(("%.6f"%x) for x in line-g))
    assert np.min(line[1:]-g[1:])>0
    print("Success       independent    common      protected common")
    for q in (0,2/3,8/9,.95,1):
        print("%.7f    %.7f      %.7f    %.7f"%(q,*values(g,b,q)))
    assert comb(9,4)==126 and comb(10,5)==252
    for n in range(1,10):
        assert max(comb(n,j) for j in range(n+1))<128
    states=[i for i in range(1<<10) if i.bit_count()==5][:128]
    for theta in np.linspace(-2.8,2.8,13):
        marks=np.exp(1j*theta*np.array([i.bit_count() for i in states]))
        assert np.max(abs(marks-np.exp(5j*theta)))<1e-12
    print("Fixed-weight code: 9 physical qubits give at most 126 states; 10 give 252.")
