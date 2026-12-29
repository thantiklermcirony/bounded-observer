"""Weighted score checks for Parity section 4. No interaction-size bound."""
from itertools import combinations,product
import numpy as np
from loops import I,X,Z,near
from tests import test,kron,unitary,push,inner

N=5
pairs=list(combinations(range(N),2))
T=np.pi/2
waits=np.array([0.,.23,.5,.89,1.])*T
signs=[kron(*[Z if i==j else I for j in range(N)]) for i in range(N)]

def model(bits):
    # Every nontrivial partition with station zero fixed on the left.
    k1=kron(*[X if not bit else I for bit in bits])
    k2=kron(Z,*[X if bit else I for bit in bits[1:]])
    return (k1+k2)/np.sqrt(2)

def scores(h,obs):
    # Full-tick joint parity via the expectation of two sign products.
    w=unitary(h,T)
    tick=[push(w.conj().T,a) for a in obs]
    parity=np.array([inner(obs[i]@obs[j],tick[i]@tick[j]) for i,j in pairs])
    data=[]
    for t in waits:
        a=unitary(h,t)
        u=[push(a.conj().T,z)@z for z in obs]
        x=[(z+push(w.conj().T,z))/2 for z in u]
        mat,_=test(h,obs,t,T,measure=False)
        v=np.array([(mat[i,j]+mat[j,i])/2 for i,j in pairs])
        diff=np.array([inner(x[i]-x[j],x[i]-x[j])/2 for i,j in pairs])
        near(v,np.cos(t)**2-np.sin(t)**2*parity-diff)
        data.append(v)
    return np.array(data)

if __name__=="__main__":
    cuts=[(0,)+z for z in product((0,1),repeat=N-1) if any(z)]
    split=np.array([[b[i]!=b[j] for i,j in pairs] for b in cuts],dtype=float)
    tables=np.array([scores(model(z),signs) for z in cuts])
    near(tables[:,2,:],split)
    # An independent control with the same one-station orbits.
    control=scores(sum(signs),[(z+kron(*[X if i==j else I for j in range(N)]))/np.sqrt(2)
                               for i,z in enumerate(signs)])
    near(control,np.outer(np.cos(waits)**4,np.ones(len(pairs))))
    rng=np.random.default_rng(403)
    weights=np.vstack([np.array(list(product((0,1),repeat=len(pairs)))),
                       rng.integers(0,50,size=(100,len(pairs)))])
    W=weights.sum(axis=1)
    M=(weights@split.T).max(axis=1)
    expected=W[None,:]-2*np.outer(np.sin(waits)**2,W-M)
    near((tables@weights.T).max(axis=0),expected)
    assert (control@weights.T<=expected+1e-10).all()
    near(expected[2],M)
    print("5 stations, 15 nontrivial unlabelled splits. All operator scores checked.")
    print("All 1024 labelled simple graphs and 100 integer-weighted examples passed.")
    print("Five delays for each graph. Sharp maximum matches 5620 calculations.")
    print("Half tick on K5: 6 of 10. Independent control: 2.5 of 10.")
    near(expected[2,1023],6.)
    near(control[2].sum(),2.5)
