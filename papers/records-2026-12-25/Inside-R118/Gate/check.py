"""Direct finite Hamiltonian test. Energies are in units of one signal gap."""
import json, math
from pathlib import Path
import numpy as np

here=Path(__file__).resolve().parent
witness=(here.parent/'Rates'/'decision.txt').read_text(encoding='utf8')
r=np.array(json.loads(witness.split('W=8 integer weights ')[1].splitlines()[0]),float)
r/=sum(r)
L=7
b=L//2
J=.25
tstar=math.pi*(L+1)/(2*J)
x=np.arange(L)
hop=-J*np.sqrt((x+1)*(L-x))/(L+1)
K=np.eye(L+1)*J*L/(L+1)+np.diag(hop,1)+np.diag(hop,-1)
eps,U=np.linalg.eigh(K)
times=np.array([0.,.5,2/3,1.,4/3,1.5,2.])
pminus=np.zeros((len(times),2))
target=np.zeros((len(times),L+1,2),complex)
norms=np.zeros_like(pminus)
error=0.
joint=0.
dim=0
for n in range(11):
    # Symmetric two-spin subspace, clock and two labels. Antisymmetric spectator can be idle.
    basis=[(i,n-i,a) for i in range(3) if 0<=n-i<=8 for a in (0,1)]
    d=len(basis)
    dim+=(L+1)*d
    def vec(i,j,s):
        return math.sqrt([.25,.5,.25][i]*r[j])*(-1)**(s*i)
    X=np.array([[vec(i,j,s)*(a==0) for s in range(2)] for i,j,a in basis])
    T=np.array([[vec(i,j,s)*(a==s) for s in range(2)] for i,j,a in basis])
    G=X.T@X
    w=G[0,0]
    z=G[0,1]/w
    theta=.5*math.asin(np.clip(z,-1,1))
    c,s=math.cos(theta),math.sin(theta)
    Y=T@np.array([[c,s],[s,c]])
    error+=w*s*s
    joint+=w*c
    left,_,right=np.linalg.svd(Y@X.T)
    B=left@right
    assert np.linalg.norm(B@X-Y)<2e-14 and np.linalg.norm(B.T@B-np.eye(d))<2e-14
    H0=np.kron(K,np.eye(d))+n*np.eye((L+1)*d)
    H=H0.copy()
    lo=slice(b*d,(b+1)*d)
    hi=slice((b+1)*d,(b+2)*d)
    H[hi,lo]=hop[b]*B
    H[lo,hi]=hop[b]*B.T
    assert np.linalg.norm(H-H0,ord=2)<J+1.e-13
    E,A=np.linalg.eigh(H)
    assert np.max(np.abs(E-n-np.repeat(eps,d)))<2.e-13
    for row,f in enumerate(times):
        t=tstar*f
        phi=U@(np.exp(-1j*t*eps)*U[0,:])
        actual=(A@(np.exp(-1j*t*(E-n))[:,None]*(A[:d,:].T@X))).reshape(L+1,d,2)
        direct=np.stack([u*(X if site<=b else Y) for site,u in enumerate(phi)])
        assert np.linalg.norm(actual-direct)<2.e-12
        norms[row]+=np.sum(abs(actual)**2,axis=(0,1))
        pminus[row]+=np.sum(abs(actual[:,1::2])**2,axis=(0,1))
        target[row]+=np.einsum('xa,pxa->pa',T,actual)
assert np.max(abs(norms-1))<1.e-12
assert abs(error-.0054025211743765)<2e-15
assert abs(1-joint**2-.00584105752527764)<1e-14
print('Direct diagonalization of 11 sectors. Total dimension',dim)
print('t* = %.9f   J = %.2f   links = %d'%(tstar,J,L))
print('  t/t*   right weight    wrong sign    joint error')
for row,f in enumerate(times):
    q=math.sin(.5*math.pi*f)**2
    p=sum(math.comb(L,k)*q**k*(1-q)**(L-k) for k in range(b+1,L+1))
    wrong=.5*(pminus[row,0]+1-pminus[row,1])
    failure=1-np.mean(np.sum(abs(target[row])**2,axis=0))
    assert abs(wrong-(p*error+(1-p)/2))<2.e-12
    assert abs(failure-(1-p*joint**2-(1-p)/2))<2.e-12
    if abs(f-1)<.334:assert 1-p<=(math.sqrt(3)/2)**L+1e-13
    print('%7.4f   %12.9f  %12.9f   %12.9f'%(f,p,wrong,failure))
print('All amplitudes, norm, decision, joint error, spectrum and interaction checks passed.')
