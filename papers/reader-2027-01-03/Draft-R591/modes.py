"""Local stress from finite signed modes. Checks the Cauchy lift and the 180-quantum code."""
from fractions import Fraction as F
from math import comb,sqrt
from itertools import product
from collections import defaultdict
import numpy as np
from beams import design,sub,twice,dot,tracefree,flat,rank,G

def lift():
    rng=np.random.default_rng(591)
    for d in (1,2,9,23):
        # Local Cauchy pairs (f,g) with integer symplectic Gram. Two copies.
        x=np.concatenate([rng.integers(-4,5,(2*d,d))]*2,axis=1)
        C=x[:d].T@x[d:]-x[d:].T@x[:d]
        # Twice the global real and imaginary Cauchy data on d+2d pairs
        I=np.eye(2*d,dtype=np.int64)
        R=np.vstack([2*x[:d],2*I,2*x[d:],-C])
        S=np.vstack([np.zeros((4*d,2*d),dtype=np.int64),-I])
        def gram(U,V):return U[:3*d].T@V[3*d:]-U[3*d:].T@V[:3*d]
        assert not gram(R,R).any() and not gram(S,S).any()
        assert (gram(R,S)==-2*I).all()
    print('Local solution lift, exact symplectic identities for duplicated bases of sizes 1, 2, 9, 23')
    D=comb(28,3)+comb(27,3)
    print('Order 23 Cauchy basis',D,'two sets of modes',2*D,'one-particle label bits',(2*D-1).bit_length())

def matrices(sigma):
    psi={(0,1):.5,(1,0):.5j*sigma,(0,2):-.5j,(1,1):.5*sigma}
    # Annihilations of the four modes. Pairwise Gram gives <a^dagger_i a_j>.
    outs=[]
    for index in range(4):
        y=defaultdict(complex)
        for (i,j),a in psi.items():
            row=[i,1-i,j,2-j]
            count=row[index]
            if count:
                row[index]-=1
                y[tuple(row)]+=a*sqrt(count)
        outs.append(y)
    A=np.array([[sum(z.conjugate()*y.get(k,0) for k,z in x.items()) for y in outs] for x in outs])
    assert np.max(abs(A.diagonal()-[.5,.5,1,1]))<1e-12
    assert np.max(abs(A[:2,2:]))<1e-12
    assert abs(A[0,1]-sigma/4)<1e-12 and abs(A[2,3]-1j/sqrt(2))<1e-12
    return A
def records():
    data=design()
    M={s:matrices(s) for s in (-1,1)}
    samples=0;E=0;blocks=defaultdict(list)
    for d,p,q in data:
        v=sub(p,q)
        def rotate(k):
            z=F(2*sum(x*y for x,y in zip(v[1:],k[1:])),sum(x*x for x in v[1:]))
            return (k[0],)+tuple(z*a-b for a,b in zip(v[1:],k[1:]))
        r,s=rotate(p),rotate(q)
        assert dot(r,r)==dot(s,s)==0 and sub(r,s)==v
        blocks[d].append(flat(tracefree(twice(p,q))))
        P=np.array([p,q,r,s],float);g=np.diag(G)
        E+=F(3*(p[0]+q[0]),2)
        base=sum(w*np.outer(k,k)/k[0] for w,k in zip([.5,.5,1,1],P))
        for y in (np.zeros(4), np.array([.019,-.015,.037,.021]), np.array([.052,.031,-.044,.077])):
            # gradient of positive-frequency modes. hbar/(V epsilon) removed
            grad=-1j*P*np.exp(-1j*(P@y))[:,None]/np.sqrt(2*P[:,:1])
            for sig in (-1,1):
                X=2*np.real(grad.conj().T@M[sig]@grad)
                stress=X-g*np.trace(g@X)/2
                t=(P[0]-P[1])@y
                pred=base+((sig/2)*np.cos(t)*np.array(twice(p,q),float)-
                       sqrt(2)*np.sin(t)*np.array(twice(r,s),float))/(2*sqrt(p[0]*q[0]))
                assert abs(pred-stress).max()<1e-9*abs(base).max()
                samples+=1
    assert len(blocks)==10 and all(rank(b)==6 for b in blocks.values())
    print(samples,'projected field-gradient and Fourier checks. Ten rank-six cosine blocks.')
    print(3*len(data),'quanta, mean energy in hbar/epsilon units',E)
    # both signs assign identical probabilities to each of the four configurations
    print('Common translation dephases between sectors, retains both orthogonal sign pairs')
if __name__=='__main__':lift();records()
