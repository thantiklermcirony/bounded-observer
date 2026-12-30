"""Synthetic calibration checks. No data files or network."""
from fractions import Fraction as Q
from itertools import product
from math import exp
import numpy as np

energies = [x+y-2*z for x,y,z in product([0,1], repeat=3)]

def exact(switch):
    mat = np.full((3,3), Q(0))
    for d in energies:
        r = (Q(1,2), Q(2), Q(2))[abs(d)]
        t = switch*(Q(5,9), Q(1,3), Q(1))[abs(d)]
        for p,rate in [(t,r),(1-t,Q(1))]:
            v = [rate, Q(1), Q(d)]
            mat += np.outer(v,v)*(p/(8*(rate**2+1+d**2)))
    return mat

L,H = exact(0),exact(1)
assert all(L[:,1]==H[:,1]) and H[0,0]-L[0,0]==Q(1,12)
for m in [L,H]:
    print('A B C G J =',m[0,0],m[1,1],m[0,1],m[0,2],m[1,2])
print('A gap =',H[0,0]-L[0,0])
d=np.array(energies)
l=10
R=np.where(abs(d)==1,0.1,1000.)
q=R**2+l**2+d**2
A,B,C=[np.mean(t/q) for t in [R**2,l*l,R*l]]
gaps=(A-.375,B-.375,.125-C)
assert min(gaps)>0
print('Power example l=10, R=0.1 on |d|=1, 1000 elsewhere')
print('A B C = %.8f %.8f %.8f'%(A,B,C))
print('1200 signs per arm. False alarm <= %.9f, miss <= %.9f'%(
    exp(-1200/128),sum(exp(-600*x*x) for x in gaps)))

def moment(v,p):
    return (v.T*(p/(v*v).sum(axis=1)))@v

def T(M):
    (a,c,g),(_,b,j),(_,_,f)=M
    return np.array([[1-f,-g,j],[g,a,-c],[j,c,1-b]])

def realize(M):
    lam,U=np.linalg.eigh(M)
    idx=lam>1e-11
    Y=U[:,idx]*np.sqrt(lam[idx])
    cols=[]
    while Y.shape[1]>1:
        H=np.outer(Y[0],Y[1])
        ev,V=np.linalg.eigh((H+H.T)/2)
        diff=ev[-1]-ev[0]
        p=0.5 if diff<1e-14 else (ev.mean()-ev[0])/diff
        a,b=np.sqrt(1-p),np.sqrt(p)
        cols.append(Y@(a*V[:,0]+b*V[:,-1]))
        Y=Y@np.column_stack([a*V[:,-1]-b*V[:,0],V[:,1:-1]])
    cols.append(Y[:,0])
    Z=np.array(cols)
    Z*=np.sign(Z[:,1:2])
    assert np.all(Z[:,:2]>0)
    check(Z[:,0]*Z[:,1],M[0,1]/len(Z))
    # Rate and offset in units of drive
    check(moment(Z/Z[:,1:2],(Z*Z).sum(axis=1)),M)
    return len(Z)

def check(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-9

def nearest(M,a):
    w=np.array([1,-a,0])/np.hypot(1,a)
    P=np.eye(3)-np.outer(w,w)
    m=w@M@w
    v=P@M@w
    s=v/np.linalg.norm(v) if np.linalg.norm(v)>1e-12 else np.array([0.,0.,1.])
    N=P@M@P+m*np.outer(s,s)
    check(N@w,0)
    check(np.trace(N),1.)
    assert np.linalg.eigvalsh(N).min()>-1e-11 and N[0,1]>0
    check(np.linalg.norm(M-N,2),np.linalg.norm(M@w))
    b=np.array([0,1,a])/np.hypot(1,a)
    check(T(N)@b,b*[0,0,1])
    check(np.linalg.norm((T(M)-T(N))@b),np.linalg.norm(M@w))
    check((b*[0,1,-1])@T(M)@b+a*a/(1+a*a),m)
    realize(N)

X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
rng=np.random.default_rng(421)
def generate(n):
    v=np.column_stack([np.exp(rng.normal(size=n)),np.ones(n),rng.normal(size=n)])
    p=rng.dirichlet(np.ones(n))
    M=moment(v,p)
    assert realize(M)==min(n,3)
    bloch=np.zeros((3,3))
    choi=np.zeros((4,4),complex)
    for (r,l,d),prob in zip(v,p):
        cross=np.array([[0,-d,0],[d,0,-l],[0,l,0]])
        bloch+=prob*r*np.linalg.inv(r*np.eye(3)-cross)
        U=(r*np.eye(2)-1j*(l*X+d*Z))/np.sqrt(r*r+l*l+d*d)
        check(U@U.conj().T,np.eye(2))
        choi+=prob*np.outer(U.ravel(),U.ravel().conj())/4 # identity part cancels
    check(T(M),bloch)
    return M,choi

for i in range(240):
    M,K=generate(1+i%7)
    N,J=generate(1+i%5)
    norm=np.linalg.norm(M-N,2)
    check(np.linalg.norm(T(M)-T(N),2),norm)
    check(np.linalg.norm(K-J,'nuc'),norm)
    nearest(M,np.exp(rng.normal()))
nearest(np.array(H,dtype=float),1.)
print('240 random pairs verified with resolvent, rank synthesis, Choi and Bloch norms')
print('241 nearest-rate constructions, tilted outputs and scalar signals verified')
