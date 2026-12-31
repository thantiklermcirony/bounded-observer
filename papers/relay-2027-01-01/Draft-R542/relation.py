"""Simultaneous site read, orbit classification and conserving repair."""
import numpy as np
from itertools import permutations,product
from math import sqrt,pi,atan
w=np.exp(2j*pi/3)
g=(2,-3,1)
bad=(3,-2,-1)
rev=(2,1,-3)
digits=range(3)
L=list(product(digits,repeat=3))
alpha=3*atan(1/(3*sqrt(3)))
def close(x,y):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y)))<2.e-11
def ket(*idx):
    a=np.zeros((3,)*len(idx),complex)
    a[idx]=1
    return a.ravel()
def pure(x):return np.outer(x,x.conj())
def cutoff(H):return H[:,None]-H[None,:]
def basis(t):
    return np.exp(-1j*np.outer(np.arange(3),2*pi*np.arange(3)+t)/3)/sqrt(3)
def energies(e):
    return np.array([sum(h[m] for h,m in zip(e,t)) for t in product(digits,repeat=len(e))])
def partial(r,i,n=3):
    return np.trace(r.reshape((3,)*(2*n)),axis1=i,axis2=i+n).reshape(3**(n-1),-1)
def orbit(q,s=1):
    return sum(w**(q*i)*ket(i,(i+s)%3,(i-s)%3) for i in digits)/sqrt(3)
def phasepair(q):
    return sum(w**(q*i)*ket(i,(1-i)%3) for i in digits)/sqrt(3)
def triple_test():
    # Complete Latin square and cube enumeration by slices.
    squares=[sum(rows,()) for rows in product(permutations(digits),repeat=3)
             if all(len(set(col))==3 for col in zip(*rows))]
    cubes=[sum(p,()) for p in product(squares,repeat=3)
           if all(len(set(col))==3 for col in zip(*p))]
    for n,T in [(2,squares),(3,cubes)]:
        aff={tuple((b+sum(i*j for i,j in zip(m,c)))%3 for m in product(digits,repeat=n))
             for c in product((1,2),repeat=n) for b in digits}
        assert aff==set(T)
    print('Latin squares and cubes',len(squares),len(cubes),'all affine')
    for n in [2,3]:
        for E in product((bad,g,rev),repeat=n):
            z=energies(E).reshape((3,)*n)
            signs=set()
            for c in product((1,2),repeat=n):
                if any(len({z[tuple((a+k*b)%3 for a,b in zip(m,c))] for k in digits})==1
                       for m in product(digits,repeat=n)):signs.add(c)
            if n==3:
                assert len(signs)==(2 if (all(e==bad for e in E) or bad not in E) else 0)
            else:assert len(signs)==(2 if E.count(bad)==1 else 0)
    print('All 36 choices of two or three ring types checked for constant orbits')
    A=np.stack([orbit(q,s) for s in [1,2] for q in digits],axis=1)
    close(A.conj().T@A,np.eye(6))
    for e,t in [(g,pi-alpha),(bad,alpha),(rev,alpha-pi)]:
        H=energies((e,)*3)
        close(H[:,None]*A,0)
        u=basis(t)
        U=np.kron(u,np.kron(u,u))
        sums=np.array([sum(x)%3 for x in L])
        for q in digits:
            P=U.conj().T@np.diag((sums==q).astype(float))@U
            F=pure(orbit(q))+pure(orbit(q,2))
            close(P*(cutoff(H)==0),F+np.diag((H!=0)/3))
            for s in [1,2]:
                v=orbit(q,s)
                close(abs(U@v)**2,(sums==q)/9)
                for i in digits:
                    close(partial(pure(v),i),partial(pure(orbit(0,s)),i))
                    z=partial(np.outer(v,orbit(q,3-s).conj()),i)
                    close(np.linalg.norm(z),1/sqrt(3))
        for x,y in zip(*np.where(cutoff(H)==0)):
            assert sorted(L[x])==sorted(L[y])
    # Solve all equality constraints on the three 2x2 density matrices
    # after perfect decoding. Unknowns are populations and complex coherences.
    def constraints(a):
        r=[]
        for q,(p,x,y) in enumerate(a.reshape(3,3)):
            M=np.stack((orbit(q),orbit(q,2)),axis=1)
            r.append(M@np.array([[p,x+1j*y],[x-1j*y,1-p]])@M.conj().T)
        return np.concatenate([partial(r[q]-r[0],i).ravel() for q in [1,2] for i in digits])
    B=np.stack([constraints(x) for x in np.eye(9)],axis=1)
    close(constraints(np.zeros(9)),0)
    assert np.linalg.matrix_rank(np.vstack((B.real,B.imag)),tol=1.e-10)==8
    close(B@np.array([1,0,0]*3),0)
    print('Energy-dephased site projector exact form to tolerance, constraint rank 8 of 9')
    for q in digits:
        for eps in [0,.01,.39]:
            a=sqrt(1-eps)*orbit(q)+sqrt(eps)*orbit((q+1)%3)
            b=sqrt(1-eps)*orbit(0)+sqrt(eps)*orbit(1)
            close(abs(np.vdot(orbit(q),a))**2,1-eps)
            for i in digits:close(partial(pure(a),i),partial(pure(b),i))
    # Stationary data when one spectrum changes. Check every integer gap solution.
    assert {(u,v) for u,v in product(range(6),repeat=2) if u*u+u*v+v*v==21}=={(1,4),(4,1)}
    gaps={x-y for x in g for y in g if x!=y}
    assert set(range(6))<={x+y for x in gaps for y in gaps}
    for m,n in product(L,repeat=2):
        if g[m[0]]+g[m[1]]-g[m[2]]==g[n[0]]+g[n[1]]-g[n[2]]:
            assert (m[0]+m[1]-m[2]-n[0]-n[1]+n[2])%3==0
    print('Sharpness example and detuning gap cases passed')

def discriminate(r,angle,sgn=-1):
    U=np.kron(basis(angle),basis(angle))
    P=np.stack([np.diag(U@a@U.conj().T).real for a in r])
    decoder=np.array([(i+sgn*j)%3 for i,j in product(digits,repeat=2)])
    return P.max(axis=0).sum()/3,P[decoder,np.arange(9)].sum()/3
def checks(r,ceiling,success,orth=False):
    H=energies((g,g))
    for a in r:
        close(a*cutoff(H),0)
        close(np.trace(a),1)
        assert np.linalg.eigvalsh(a).min()>-1.e-11
        close(np.diag(a)[H>ceiling].sum(),0)
        for i in [0,1]:close(partial(a,i,2),partial(r[0],i,2))
    if orth:close([np.trace(x@y) for x,y in permutations(r,2)],0)
    if success is not None:close(discriminate(r,pi-alpha),[success]*2)
def pairs():
    for q in digits:
        b=phasepair(q)
        close(energies((bad,g))*b,0)
        y=np.kron(basis(alpha),basis(pi-alpha))@b
        close(abs(y)**2,[int((i-j)%3==q)/3 for i,j in product(digits,repeat=2)])
    bell=lambda i,j,s:(ket(i,j)+s*ket(j,i))/sqrt(2)
    trine=lambda i,j,q:pure(bell(i,j,w**((j-i)*q)))
    checks([trine(1,2,q) for q in digits],0,2/3)
    checks([pure(bell(1,2,s)) for s in [1,-1]]+
           [(pure(ket(1,1))+pure(ket(2,2)))/2],2,None,True)
    checks([2*trine(0,1,q)/3+pure(ket(2,2))/3 for q in digits],2,5/9)
    r=[(2*pure(bell(0,j,1))+pure(ket(3-j,3-j)))/3 for j in (1,2)]
    r.append(sum(pure(bell(i,j,-1)) for i,j in [(0,1),(1,2),(2,0)])/3)
    checks(r,3,None,True)
    for X in [0,1,2,3,4]:
        p=np.zeros((3,3))
        if X<3:
            p[1,0]=p[1,2]=1/3
            p[0,1]=p[2,1]=1/6
        else:p=(1-np.eye(3))/6
        T=np.zeros((3,X+7,3),complex)
        for j,k in zip(*np.where(p>0)):
            h=X-g[j]-g[k]
            assert h>=0
            T[j,h,(1-k)%3]=sqrt(3*p[j,k])
        close(T.reshape(-1,3).T@T.reshape(-1,3),np.eye(3))
        r=[]
        for q in digits:
            v=np.einsum('jtm,mk->jkt',T,phasepair(q).reshape(3,3)).reshape(9,-1)
            r.append(v@v.conj().T)
        checks(r,X,(3+2*sqrt(2))/9 if X<3 else 2/3)
    print('Pair transfers, untouched spectator, and uniform singles checked')

def transfer():
    # Direct sum over the eight orthogonal wrong offset words.
    # Gate on 48 launches + 48 orthonormal images, identity elsewhere.
    src=[(b,s,q) for b in product((1,2),repeat=3) for s in (1,2) for q in digits]
    dest=[((b,q),s,q) for b,s,q in src]
    assert len({i[0] for i in dest})==24 and len(set(dest))==48
    for E in (g,rev):
        for (_,s,q) in src:
            close(energies((bad,)*3)*orbit(q,s),0)
            close(energies((E,)*3)*orbit(q,s),0)
    T=np.zeros((96,96))
    T[48:,:48]=np.eye(48)
    V=1j*(T-T.T)
    e,U=np.linalg.eigh(V)
    launch=np.zeros(96)
    launch[:3]=1/sqrt(3)
    close(sum(orbit(q) for q in digits)/sqrt(3),ket(0,1,2))
    for t in [0.,.37,pi/2,2.7,pi]:
        result=U@(np.exp(-1j*t*e)*(U.conj().T@launch))
        close(result,np.cos(t)*launch+np.sin(t)*T@launch)
        close(abs(result[48:51])**2,np.sin(t)**2/3)
    print('96-dimensional active transfer, 24 archive values plus blank, recurrence passed')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    triple_test()
    pairs()
    transfer()
