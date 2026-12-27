"""Build the observation maps directly. NumPy, no geometric data."""
import numpy as np
from math import comb
from capacity import blocks,caps,miss

def optimal(n,q,t):
    # Vectors in disjoint (outgoing charge j, retained charge q-j) blocks.
    # Store all coefficients by block, then trace the hidden columns.
    dist=tot=0.
    for j,a,d in blocks(n,q,t):
        h=min(a,d)
        mass=a*d/comb(n,q)
        F=np.exp(2j*np.pi*np.outer(np.arange(a),np.arange(h))/a)/np.sqrt(a)
        psi=np.zeros((a,d),complex)
        psi[:,:h]=F*np.sqrt(mass/h)
        seen=psi@psi.conj().T
        target=np.eye(a)*mass/a
        assert np.allclose(seen.diagonal(),target.diagonal(),atol=1e-12,rtol=0)
        assert np.linalg.norm(F.conj().T@F-np.eye(h))<1e-11
        tot+=np.trace(seen).real
        diff=seen-target
        dist+=np.sum(abs(np.linalg.eigvalsh(diff)))/2
        if (n,q,t,j)==(12,3,4,3):
            P=F@F.conj().T
            assert np.allclose(P,np.full((4,4),.25))
            assert abs(np.trace(P@seen)-4/220)<1e-12
            assert abs(np.trace(P@target)-1/220)<1e-12
    assert abs(tot-1)<1e-11
    assert abs(dist-float(miss(n,q,t)))<1e-11
    return dist

def check_frame(n,q,t,kind,K):
    # Build each basis ket as a column. Check all diagonal and cross
    # input matrix units, not only selected logical words.
    gram=np.zeros((K,K),complex)
    for j,a,d in blocks(n,q,t):
        P=a*d/comb(n,q)
        ket=np.zeros((a,d,K),complex)
        for i in range(K):
            if kind==0:
                ket[i//d,i%d,i]=np.sqrt(P)
            if kind==1:
                ket[:,i,i]=np.sqrt(P/a)
            if kind==2:
                for w in range(a):
                    ket[w,i*a+w,i]=np.sqrt(P/a)
        V=ket.reshape(a*d,K)
        delta=V.conj().T@V
        gram+=delta
        assert np.linalg.norm(delta-P*np.eye(K))<1e-11
        if kind>=1:
            for w in range(a):
                assert np.linalg.norm(ket[w].conj().T@ket[w]-np.eye(K)*P/a)<1e-11
        if kind==2:
            for w in range(a):
                for x in range(w):
                    assert np.linalg.norm(ket[w].conj().T@ket[x])<1e-11
    assert np.linalg.norm(gram-np.eye(K))<1e-11

def one_bit():
    # Test the effect on a K-dimensional code for each allowed pair
    # of sector dimensions. The optimum is a worst-case probability error.
    cases=0
    for n in range(2,15):
        for q in range(1,n):
            a,b=comb(n-1,q),comb(n-1,q-1)
            p=q/n
            for K in range(1,min(a+b,50)+1):
                if K<=min(a,b):e=np.full(K,p)
                elif a<K<=b:e=np.ones(K)
                elif b<K<=a:e=np.zeros(K)
                else:e=np.array([0.]*a+[1.]*(K-a))
                assert np.count_nonzero(e)<=b and np.count_nonzero(e!=1)<=a
                err=max([0]+([p] if K>b else [])+([1-p] if K>a else []))
                assert abs(np.max(abs(e-p))-err)<1e-12
                cases+=1
    print(cases,"single-output minimax constructions passed.")

if __name__=='__main__':
    count=0
    for n in range(1,9):
        for q in range(n+1):
            for t in range(n+1):
                optimal(n,q,t)
                for kind,K in enumerate(caps(n,q,t)):
                    if K:
                        check_frame(n,q,t,kind,K)
                        count+=1
    print(count,"nonempty optimal frames, all cuts and charges through eight sites.")
    for t in range(5):
        for kind,K in enumerate(caps(12,3,t)):
            if K:check_frame(12,3,t,kind,K)
        print("n=12 q=3 t=%d diagonal exact, coherent trace distance %.10f"%(t,optimal(12,3,t)))
    print("t=4 j=3 symmetric projection probabilities for optimal word-matched ket and target")
    print("4/220 and 1/220. Absolute discrepancy 3/220.")
    one_bit()
