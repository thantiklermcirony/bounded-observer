"""Frame costs. Check the free group actions and the internal spaces over one orbit."""
from itertools import combinations
from math import comb, factorial
import numpy as np

def sylow(d,p):
    q=d
    while q%p==0:q//=p
    return [i for i in range(1,q+1) if q%i==0 and i%p==1]

def check(k,p,r):
    # prime translation order p, multiplier of order r
    m=comb(13,k)
    a=next(b for b in range(2,p) if pow(b,r,p)==1)
    G=[(t,b) for t in range(r) for b in range(p)]
    def mul(g,h):return ((g[0]+h[0])%r,(g[1]+pow(a,g[0],p)*h[1])%p)
    def inv(g):return (-g[0]%r,(-g[1]*pow(a,-g[0],p))%p)
    def act(g,i):return (pow(a,g[0],p)*i+g[1])%p if i<p else i
    # Necessary orders from free action and the normalizers of large primes.
    allowed=[]
    for d in range(1,m+1):
        if m%d:continue
        if any(d%q==0 and sylow(d,q)==[1] and q*(q-1)*factorial(13-q)%d
               for q in (11,13)):continue
        allowed.append(d)
    assert max(allowed)==p*r and all(x<=13 or x==p*r for x in allowed)
    seen=set()
    for S in combinations(range(13),k):
        if S in seen:continue
        orbit={tuple(sorted(act(g,i) for i in S)) for g in G}
        assert len(orbit)==len(G) and not orbit&seen
        seen.update(orbit)
    assert len(seen)==m
    # All irreducible sectors, with scalar characters and r-dimensional blocks.
    omega=np.exp(2j*np.pi/p)
    z=np.exp(2j*np.pi/r)
    reps=[{g:np.array([[z**(l*g[0])]]) for g in G} for l in range(r)]
    done={0}
    for o in range(1,p):
        if o in done:continue
        labels=[o*pow(a,j,p)%p for j in range(r)]
        done.update(labels)
        reps.append({g:np.diag([omega**((n*g[1])%p) for n in labels]) @
                          np.roll(np.eye(r),-g[0],axis=0) for g in G})
    assert sum(len(D[0,0])**2 for D in reps)==len(G)
    for d in (r,r+1):
        blocks=[]
        for D in reps:
            s=len(D[0,0])
            for g in G:
                for h in ((1,0),(0,1)):
                    assert np.max(abs(D[mul(g,h)]-D[g]@D[h]))<1.e-12
            for u in range(d):
                for v in range(s):
                    V=np.zeros((d,s),complex)
                    for j in range(s):V[(j+u)%d,j]=np.exp(2j*np.pi*j*v/s)
                    B=np.array([V@D[inv(g)] for g in G])
                    assert np.max(abs(B.conj().swapaxes(1,2)@B-np.eye(s)))<1.e-12
                    blocks.append(B.reshape(d*len(G),s))
        U=np.column_stack(blocks)/np.sqrt(len(G))
        assert U.shape==(len(G)*d,)*2
        assert np.max(abs(U.conj().T@U-np.eye(len(U))))<1.e-12
    print('k',k,'candidate orders',allowed,'multiplier',a,'orbits',m//len(G))
    print('  free action and scaled isometries checked at d',r,'and',r+1)
    print('  maximum stabilizer',len(G),'classical frame states',factorial(13)//len(G))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable Python assertions.')
    check(8,13,3)
    check(9,11,5)
