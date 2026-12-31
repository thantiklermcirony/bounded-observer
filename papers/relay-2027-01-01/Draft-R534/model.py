"""A three-bit label, one flying two-level system and a reversible comparison.
No physical data. A real rotation is carried out on every coherent arm.
"""
from itertools import product
from fractions import Fraction as F
from math import sqrt
import numpy as np

def check(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=2e-12)

def rot(x):
    a,b=x
    return np.array([[a,-b],[b,a]])

def projection(x):
    return np.outer(x,x)

def run():
    v=np.array([1.,0.])
    # Plane basis = normalized direction 3, direction 13.
    rays=(v,np.array([-sqrt(2/3),sqrt(1/3)]),np.array([sqrt(2/3),sqrt(1/3)]),np.array([0.,1.]))
    targets=[(1,1),(1,0),(0,1),(0,0)]
    gain=F(3,4)
    b=float(gain)
    anc=np.kron(v,v)
    case=[]
    for i,j in product(range(4),range(2)):
        U=rot(rays[j+1]).T@rot(rays[i])
        # Register order: flying qubit then indicator. Bright corresponds to basis state 0.
        u=np.kron(U,np.eye(2))
        hit=1-targets[i][j]
        attenuate=np.zeros((4,4))
        for m in range(2):
            a=1. if hit==m else b
            attenuate[2*m:2*m+2,2*m:2*m+2]=rot([a,sqrt(1-a*a)])
        joint=u.T@attenuate@u
        check(joint.T@joint,np.eye(4))
        p=(U@v)[hit]**2
        check(anc@joint@anc,b+(1-b)*p)
        case.append(joint@anc)
    # Projection of label onto all-plus, and both work bits onto the initial blank.
    flat=np.ones(8)/sqrt(8)
    uniform=np.array(case)/sqrt(8)
    amplitude=flat@uniform@anc
    check(amplitude,137/144)
    ceiling=(6+2*gain**2)/8
    print('Honest return',F(137,144)**2,'classical peak',ceiling,'gap',F(137,144)**2-ceiling)
    peak=F(0)
    for enc in product(range(2),repeat=4):
        for a,d in product(targets,repeat=2):
            h=np.array([int((a,d)[enc[i]][j]==targets[i][j])
                        for i in range(4) for j in range(2)])
            w=h.sum().item()
            score=(w+(8-w)*gain**2)/8
            peak=max(peak,score)
            K=h+(1-h)*b
            malicious=K/np.linalg.norm(K)
            check((flat@(K*malicious))**2,float(score))
    assert peak==ceiling==F(57,64)
    # Two coherent strategy labels predict j. The message carries the predicted digit.
    # A wrong undo sends both labels into the same output conditional on the probe.
    initial=np.array([[1.,0.] if i%2==0 else [0.,1.] for i in range(8)])/sqrt(8)
    wrong=np.array([x[::-1] if k%2 else x for k,x in enumerate(initial)])
    check(np.linalg.norm(flat@wrong)**2,1)
    check(np.linalg.norm(flat@initial)**2,.5)
    print('All 256 pure strategies tested. Correct undo with a probe copy gives 1/2.')
    print('A probe-dependent false undo on the same copy gives 1.')
    # Single-block operator perturbation tolerance for equal errors on both sides.
    print(f'Symmetric amplitude tolerance < {(137/144-sqrt(57/64))/2:.10f}')
if __name__=='__main__':run()
