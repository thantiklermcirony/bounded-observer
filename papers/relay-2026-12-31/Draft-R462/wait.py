"""Deterministic grid check of a uniform-in-time inequality."""
from itertools import permutations,combinations
from math import ceil,log,log1p
import numpy as np

eps=0.1
m=ceil(log(.01)/log1p(-eps**2/24))
assert (1-eps**2/24)**m<=.01<(1-eps**2/24)**(m-1)
print('trials for 0.1 at 1%',m)
for n in (4,5):
    I=np.eye(n)
    pairs=list(combinations(range(n),2))
    group=np.array([I[:,p] for p in permutations(range(n))])
    trans=[]
    for i,j in pairs:
        S=I.copy()
        S[[i,j]]=S[[j,i]]
        trans.append(S)
    A=sum(v*S for v,S in zip(np.cos(np.arange(len(pairs))),trans))
    chiral=1j*(trans[0]@trans[1]-trans[1]@trans[0])
    def unitary(H,t):
        z,V=np.linalg.eigh(H)
        return (V*np.exp(-1j*t*z))@V.conj().T
    for q in (0,.02,.5,1.7):
        means=[]
        cheap=[]
        worst=0
        for t in np.linspace(0,3,61):
            U=unitary(A+q*chiral,t)
            V=unitary(A,t)
            W=U@V.conj().T
            diff=group@U-U@(V.conj().T@group@V)
            p=np.sum(abs(diff)**2,axis=(1,2))/(4*n)
            W0=np.mean(group@W@group.transpose((0,2,1)),axis=0)
            assert abs(p.mean()-np.linalg.norm(W-W0)**2/(2*n))<1e-11
            means.append(p.mean())
            b=np.array(trans)
            cheap.append(np.sum(abs(W@b-b@W)**2)/(4*n*len(b)))
            worst=max(worst,4*p.max())
        assert worst<=24*np.mean(means)+1e-10
        assert worst<=12*(n-1)*np.mean(cheap)+1e-10
        print('n=%d perturbation=%.2f mean=%.7f max permutation error^2=%.7f'%(
            n,q,np.mean(means),worst))

# A clock returning at every integer time hides the entire signal.
S=np.array([[0.,1.],[1.,0.]])
phase=lambda t:np.diag([1.,np.exp(2j*np.pi*t)])
err=lambda t:np.linalg.norm(S@phase(t)-phase(t)@S)/np.sqrt(2)
assert max(err(t) for t in range(100))<1e-10 and abs(err(.5)-2)<1e-10
print('clock grid hides discrepancy',round(err(.5),6),'at half a tick')
