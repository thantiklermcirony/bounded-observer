"""R482. Verify the full five-coordinate trace table with direct matrices.
The check projects only to the real portion actually observed by the protocols.
"""
from functools import reduce
import numpy as np
def adj(a):return a.conj().T
def table(d):
    q=d**3
    I=np.eye(q)
    def p(v):
        return I.reshape(d,d,d,q).transpose(*v,3).reshape(q,q)
    R=p([2,0,1])
    return [I,p([1,0,2]),p([0,2,1]),p([2,1,0]),(R+R.T)/2,(R-R.T)/(2j)]
def coordinates(m):
    a,b,c=m
    x,y,z=adj(a)@b,adj(b)@c,adj(c)@a
    u=np.array([np.trace(t) for t in (x,y,z)])
    return np.array([*np.abs(u)**2,np.trace(x@z@y).real,np.prod(u).real,1.])
def expect(d,m):
    a=coordinates(m)
    s=a[:3]
    k,t=a[3:5]
    out=np.zeros((6,6))
    out[0,0]=d**3
    out[0,1:4]=out[1:4,0]=d**2
    out[0,4]=out[4,0]=d
    out[1:4,1:4]=d
    out[1:4,4]=out[4,1:4]=s
    for i in range(3):out[i+1,i+1]=s[i]*d
    out[4,4]=(k+t)/2
    out[5,5]=(t-k)/2
    return out
def check():
    rng=np.random.default_rng(48105)
    for d in range(2,7):
        E=table(d)
        vectors=[]
        def motion():
            return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        for _ in range(12):
            m=[motion() for i in range(3)]
            v=reduce(np.kron,m)
            x=np.array([a.reshape(-1) for a in E])
            y=np.array([(v@a@adj(v)).reshape(-1) for a in E])
            matrix=x.conj()@y.T
            # Retain even-even and odd-odd entries only, by averaging the conjugate experiment.
            vd=v.conj()
            z=np.array([(vd@a@adj(vd)).reshape(-1) for a in E])
            even=(matrix+x.conj()@z.T)/2
            assert np.max(abs(even-expect(d,m)))<1e-9
            vectors.append(coordinates(m))
        w=np.array(vectors)
        lower=np.column_stack([w[:,:3],w[:,3]+w[:,4],w[:,5]])
        full,small=[np.linalg.matrix_rank(z,tol=1e-8)-1 for z in (w,lower)]
        assert (full,small)==((4,3) if d==2 else (5,4))
        print('D',d,'twelve direct tables. Affine dimensions',full,small)
    m=[np.eye(3),np.diag([1,1,1j]),np.diag([1,-1,1j])]
    u=np.prod([np.trace(adj(m[j])@m[(j+1)%3]) for j in range(3)])
    assert u==1-2j
    assert np.array_equal(coordinates(m),coordinates([a.conj() for a in m]))
    print('Same list, opposite imaginary parts',u,u.conjugate())
if __name__=='__main__':check()
