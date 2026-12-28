"""R359. Compile common spectra into finite reversible couplings.
The uniform controls are traced over, using their exact discrete average.
"""
import numpy as np
from math import sqrt

S = np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
I = np.eye(2,dtype=complex)
P = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])


def check(a,b):
    assert np.max(np.abs(a-b)) < 3e-12


def bank(r):
    assert -1/3-1e-14 <= r <= 1+1e-14
    a = sqrt(max(0.,(1+3*r)/4))
    b = sqrt(max(0.,(1-r)/4))
    matrices = []
    for s in S.T:
        u = a*I+1j*b*sum(coef*z for coef,z in zip(s,P))
        check(u.conj().T @ u,I)
        matrices.append(u)
    return matrices


def channel(weights,n,k,mismatch,q,negative=False):
    """Calibrate the frame of one receiver so its majority axes are the identity.
    A negative-source convention reflects the first axis on preparation.
    """
    d = len(weights)
    mass = np.repeat(np.array(weights)/n,n)
    check(sum(mass),1)
    # Output index pairs (copy, spectator). Good slots are filled first.
    slots = [i for i in range(n*d) if (i//d<k)==mismatch]
    p = sum(sorted(mass,reverse=True)[:len(slots)])
    slots += [i for i in range(n*d) if (i//d<k)!=mismatch]
    perm = np.zeros((n*d,n*d))
    perm[slots,np.argsort(-mass)] = 1
    check(perm.T @ perm,np.eye(n*d))
    assert 3*q <= 1+2*p+1e-12
    scale = 3*q/(1+2*p)
    ordinary = bank(scale)
    reflected = [P[0] @ u for u in bank(-scale/3)]
    labels = perm @ mass
    acc = np.zeros((3,4))
    x = S/sqrt(3)
    if negative:
        x[0] *= -1
    for pos,m in enumerate(labels):
        minority = pos//d<k
        maps = ordinary if minority==mismatch else reflected
        for j,col in enumerate(x.T):
            state = (I+sum(coef*z for coef,z in zip(col,P)))/2
            output = sum(u @ state @ u.conj().T for u in maps)/4
            answers = np.array([np.trace(a @ output).real for a in P])
            if minority:
                answers[0] *= -1
            acc[:,j] += m*answers
    check(acc,q*x*np.array([[-1 if mismatch else 1],[1],[1]]))
    return p,acc


if __name__=='__main__':
    p = [.5,.25,.25,0]
    a = [.5]+[.1]*5+[0]*2
    b = [.375]*2+[.0625]*4+[0]*2
    for v in (p,a,b):
        for r in (-1/3,-.15,.0,.37,.9,1):
            bank(r)
    for q in (0,1/3,2/3):
        channel(p,4,1,True,q)
    channel(p,4,1,False,1)
    for v in (a,b):
        for n in (8,4):
            channel(v,n,1,False,1)
    # The desired negative sign is on (sender 2,reader 1).
    # A tests the reversal there. B flips sender 2's convention, moving
    # the required reversed action to its second link instead.
    pa,aa = channel(a,8,1,True,2/3)
    pb,ab = channel(b,8,1,False,2/3,True)
    pc,ac = channel(a,4,1,False,5/6)
    pd,ad = channel(b,4,1,True,5/6,True)
    check(aa,ab)
    check(ac,ad)
    check(pa,.5)
    check(pd,.75)
    print('All controlled unitaries and slot permutations checked.')
    print('Two distinct supplies produce the same four response tables.')
    print('Optimal active reversal masses on the two candidate links: 1/2 and 3/4.')
