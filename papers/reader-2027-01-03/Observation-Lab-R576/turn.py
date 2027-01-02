"""Two walks in one eight-dimensional internal basis. Integer Laurent identities.
Run next to Draft-R576, or pass its path as argument. No device data."""
from pathlib import Path
from itertools import product
import runpy,sys
import numpy as np
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'Draft-R576'
m=runpy.run_path(str(base/'localmass.py'))
R=m['rays']; I=np.eye(8); X=m['X']; B=np.array([1,0,0,1],complex)
G=np.kron(np.ones(2),B) # twice the pilot
H=np.kron(np.ones(2),np.kron(X,np.eye(2))@B)
def adj(M): return M.T.conj()
def equal(a,b): assert np.array_equal(a,b)
def neg(r):return tuple(-x for x in r)
# K_r are eight times the branch walk coefficients.
K={r:8*np.kron(m['step'](r),np.eye(2)) for r in R}
# N / sqrt(32) aligns the flip-flop labels with the travelling branch vectors.
N=np.column_stack([K[neg(r)]@G for r in R])
equal(adj(N)@N,32*I)
equal(N@np.ones(8),8*G)
C4=np.ones((8,8))-4*I
# Both full walks expressed with denominator 128.
A={r:np.outer(N[:,R.index(neg(r))],C4[R.index(r)]@adj(N)) for r in R}
D={r:16*K[r] for r in R}
for r in R:
    equal(A[r]@G,D[r]@G)
print('Shared launch and every marked outgoing vector agree exactly.')
for W in A,D:
    for ix in (-1,1):
        step=sum(W[r] for r in R if r[0]==ix)
        equal(step@G,64*(G+ix*H))
        equal(step@H,64*(H+ix*G))
    for k in product((-2,0,2),repeat=3):
        a=sum(adj(W[r])@W[s] for r,s in product(R,repeat=2)
              if tuple(x-y for x,y in zip(s,r))==k)
        equal(a,128**2*I if not any(k) else 0*I)
print('Both unitary polynomial identities and both actions on the common port space agree with the proof.')
# For local return after two moves retain only x charges adding to zero.
# Keep the second-axis Laurent powers instead of choosing angles.
for which,W in enumerate((A,D)):
    vec={n:sum(W[r]@W[s]@G for r,s in product(R,repeat=2)
                if r[0]+s[0]==0 and r[1]+s[1]==n) for n in (-2,0,2)}
    numerator=[sum(np.vdot(vec[i],vec[j]) for i,j in product(vec,repeat=2) if j-i==f)
               for f in (-4,-2,0,2,4)]
    # denominator 4*128^4. Gaussian integer calculations exact well below 2^53.
    v=np.array(numerator)/(4*128**4)
    target=np.array([0,-2,4,-2,0] if which==0 else [-1,0,2,0,-1])/8
    equal(v,target)
    print(('flip','branch')[which],'probability Fourier coefficients',v.real)
for M in [3,4,5,7]:
    E=np.eye(M); J=np.kron(E,G[:,None]/2)
    for y in [0,.21,np.pi/4,1.23,np.pi/2]:
        walks=[sum(np.kron(np.roll(E,r[0],axis=0)*np.exp(1j*y*r[1]),W[r]/128)
                   for r in R) for W in [A,D]]
        assert np.allclose(walks[0]@J,walks[1]@J,atol=1e-13,rtol=0)
        for U,p in zip(walks,[np.sin(y)**2,.5*np.sin(2*y)**2]):
            assert np.allclose(adj(U)@U,np.eye(8*M),atol=1e-13,rtol=0)
            for j in range(M):
                q=np.linalg.norm((U@U@J[:,j]).reshape(M,8)[j])**2
                assert abs(p-q)<1e-13
    print('ring',M,'unitary and site return tests pass for all launches')
print('At pi/2 one localized two-step site readout separates the two ideal laws with certainty.')
# Independent angles, including the rank-one launch projection.
M=3
G0=np.kron(np.eye(3),G[:,None]/2)
def pulse(W,y):
    return sum(np.kron(np.roll(np.eye(3),r[0],axis=0)*np.exp(1j*y*r[1]),W[r]/128) for r in R)
for y1,y2 in product(np.arange(8)*np.pi/4,repeat=2):
    for W,p,q in [(A,np.sin(y1)**2,np.sin(y1)**2*np.sin(y2)**2),
                  (D,.5*np.sin(y1+y2)**2,0)]:
        state=pulse(W,y2)@pulse(W,y1)@G0[:,0]
        assert abs(np.linalg.norm(state[:8])**2-p)<2e-13
        assert np.max(abs(np.linalg.norm(state.reshape(3,8),axis=1)[1:]**2-(1-p)/2))<2e-13
        assert abs(abs(np.vdot(G0[:,0],state))**2-q)<2e-13
for W,want in [(A,(11,9)),(D,(4,4))]:
    ev=np.linalg.eigvals(pulse(W,0))
    got=tuple(int(np.sum(abs(ev-v)<1e-8)) for v in [1,-1])
    assert got==want,(got,want)
print('64 ordered two-angle settings, whole-site and rank-one returns. Zero-twist multiplicities confirmed.')
