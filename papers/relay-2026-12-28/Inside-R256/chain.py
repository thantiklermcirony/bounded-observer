"""Inverse Jacobi construction, then independent dense spin checks."""
import numpy as np
from tail import F,witness,check
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])

def build(rows):
    t,w=np.array(rows).T
    assert min(t)>0 and min(w)>0
    assert len(np.unique(t))==len(t)
    assert abs(w.sum()-1)<1.e-11 and abs(w@t**2-1)<1.e-11
    n=len(t)
    q=[np.sqrt(w)]
    for j in range(1,n):
        z=-t*t*q[-1]
        for _ in range(2):
            for b in q:z-=b*(b@z)
        q.append(z/np.linalg.norm(z))
    U=np.stack(q)
    M=(U*t**2)@U.T
    L=np.linalg.cholesky(M)
    h=np.diag(L); J=-np.diag(L,-1)
    assert np.linalg.norm(L-np.diag(h)+np.diag(J,-1))<1.e-9
    assert np.all(J>0) and abs(h[0]-1)<1.e-10
    if n>1:assert abs(J[0]**2+1-w@t**4)<1.e-9
    return h,J

def site(n,j,op):
    return np.kron(np.eye(2**j),np.kron(op,np.eye(2**(n-1-j))))

def dense(h,J):
    n=len(h)
    H=-sum(e*site(n,j,Z) for j,e in enumerate(h))/2
    for j,g in enumerate(J):H-=g*site(n,j,X)@site(n,j+1,X)/2
    return H,site(n,0,X),site(n,0,Y),site(n,0,Z)

def test(rows,curvature=False):
    h,J=build(rows)
    H,x,y,z=dense(h,J)
    E,V=np.linalg.eigh(H)
    t=E[1:]-E[0]
    w=abs(V[:,1:].T@x@V[:,0])**2
    wy=abs(V[:,1:].T@y@V[:,0])**2
    assert abs(min(t)-min(a for a,b in rows))<1.e-9
    assert np.max(abs(w*t*t-wy))<1.e-9
    for a,b in rows:assert abs(w[abs(t-a)<1.e-8].sum()-b)<1.e-8
    u=w@(1/t); v=wy@(1/t)
    assert abs(v-V[:,0]@z@V[:,0])<1.e-9
    assert abs(u-sum(b/a for a,b in rows))<1.e-8
    assert abs(v-sum(b*a for a,b in rows))<1.e-8
    if curvature:
        f=1.e-4
        for op,a in [(x,u),(y,v)]:
            est=(2*E[0]-np.linalg.eigvalsh(H+f*op)[0]-np.linalg.eigvalsh(H-f*op)[0])/(2*f*f)
            assert abs(est-a)<5.e-6
    return u,v,h,J

def run():
    u,v,T=F(2),F(4,5),F(2)
    for p in (F(0),F(19,100)):
        rows=witness(u,v,T,p)
        tail=check(rows,u,v,T)
        a,b,h,J=test(rows,True)
        print(f'{len(rows)} spins. u={a:.6f}, v={b:.6f}, tail={tail:.6f}')
        print('  fields',*(f'{j:.9f}' for j in h))
        print('  bonds ',*(f'{j:.9f}' for j in J))
        print('  (energy, weight)',*(f'({t:.9f}, {w:.9f})' for t,w in sorted(rows)))
    rng=np.random.default_rng(256)
    for n in range(1,7):
        for _ in range(40):
            t=np.arange(n)+rng.uniform(.35,1.1,n)
            w=rng.uniform(.15,1,n);w/=w.sum()
            t/=np.sqrt(w@t**2)
            test(list(zip(t,w)))
    print('240 additional spectra. Full spin matrices, polarizations, gaps, weights and both static readings matched.')

if __name__=='__main__':run()
