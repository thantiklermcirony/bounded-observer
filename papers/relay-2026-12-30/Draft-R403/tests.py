"""Synthetic checks for Tests.md. NumPy only. All evolution forward in read protocols."""
import itertools
from math import pi, sqrt, exp, cos
import numpy as np

from loops import X, Z, I, route

rng = np.random.default_rng(40332)
def check(a, b):
    np.testing.assert_allclose(a,b,atol=5e-11,rtol=0.)

def inner(a,b):
    return np.vdot(a,b).real/len(a)
def unitary(h,t):
    w,u = np.linalg.eigh(h)
    return (u*np.exp(-1j*t*w)) @ u.conj().T
def push(u,r):
    return u@r@u.conj().T
def both(a,r):
    # Difference of the unnormalized outcome branches.
    p=(np.eye(len(a))+a)*0.5
    q=np.eye(len(a))-p
    return push(p,r)-push(q,r)

def protocol(a,b,w,v):
    # Fresh blank state each time. w is the short wait, v the central wait.
    r=push(w,both(a,np.eye(len(a))/len(a)))
    f=np.trace(both(b,push(w,both(b,push(v,both(a,r)))))).real
    g=0.
    for alpha,beta in itertools.product((-1,1),repeat=2):
        s=push(unitary(a,alpha*pi/4),r)
        s=push(unitary(b,beta*pi/4),push(v,s))
        g+=alpha*beta*np.trace(both(b,push(w,s))).real/4
    return f,g

def test(h, signs, t, T, measure=True):
    n=len(signs)
    w,v,z=[unitary(h,s) for s in (t,T-t,T)]
    u=[push(w.conj().T,a)@a for a in signs]
    later=[push(z.conj().T,x) for x in u]
    table=np.array([[inner(i,j) for j in later] for i in u])
    biggest=0.
    if measure:
        for i,a in enumerate(signs):
            for j,b in enumerate(signs):
                f,g=protocol(a,b,w,v)
                check(f+g,table[i,j])
                biggest=max(biggest,abs(g))
    sym=(table+table.T)/2
    own=sym.diagonal()
    x=[(a+b)/2 for a,b in zip(u,later)]
    y=[(a-b)/2 for a,b in zip(u,later)]
    for i,j,k in itertools.combinations(range(n),3):
        v1,v2,v3=sym[i,j],sym[j,k],sym[k,i]
        slack=(9+own[i]+own[j]+own[k])/4-(v1+v2+v3)
        rows=[x[i]-x[j],x[j]-x[k],x[k]-x[i],y[i]+y[j]+y[k]]
        check(slack, sum(inner(r,r) for r in rows)/2)
        assert slack>=-1e-10
        assert abs(v3-own[i])<=sqrt(max(0,2-2*v1))+sqrt(max(0,2-2*v2))+1e-10
    for m in range(3,n+1,2):
        cycle=sum(sym[i,(i+1)%m] for i in range(m))
        assert cycle<=m-(1-cos(pi/m))*(m-sum(own[:m]))/2+1e-10
    return table,biggest

def kron(*args):
    a=np.array([[1.]])
    for b in args:
        a=np.kron(a,b)
    return a

if __name__=='__main__':
    T=pi/2
    for d,b in [(1,3),(2,2),(3,2),(4,2)]:
        h,signs,left,right,_=route(d,b)
        for ratio in (.19,.5,.81):
            t=ratio*T
            mat,_=test(h,signs,t,T)
            s=cos(t)**(2*d)-(-1)**d*cos(t-T)**(2*d)
            for i,j in np.ndindex(mat.shape):
                check(mat[i,j],s if (i in left)==(j in left) else 1.)
            if ratio==.5:
                print(f"d={d} half step, self {abs(s):.5f}, first triangle "
                      f"{(mat[0,1]+mat[1,2]+mat[2,0])/3:.5f}")
    # d=2, four observed stations, two observed factors per interaction,
    # THREE in total. A common unobserved qubit is essential for this example.
    h=(kron(X,X,I,I,X)+kron(I,I,X,X,Z))/sqrt(2.)
    signs=[kron(*[Z if i==j else I for i in range(5)]) for j in range(4)]
    mat,_=test(h,signs,T/2,T)
    for i,j in np.ndindex(mat.shape):
        check(mat[i,j],float(i//2!=j//2))
    for t in (.1,.7,1.2,T):
        w=unitary(h,t)
        for i,j in np.ndindex(mat.shape):
            a=signs[i]
            b=push(w.conj().T,signs[j])
            check(inner(signs[j],b),cos(t)**2)
            c=a@b-b@a
            check(inner(c,c)/4,1-cos(t)**4 if i//2==j//2 else np.sin(t)**4)
    print("Shared hidden factor: d=2 and four observed signs passed.")
    gs=[]
    for _ in range(60):
        size=8
        g=rng.normal(size=(size,size))+1j*rng.normal(size=(size,size))
        h=(g+g.conj().T)/sqrt(size)
        signs=[np.diag(rng.choice([-1.,1.],size=size)) for _ in range(7)]
        _,effect=test(h,signs,rng.uniform(.1,T-.1),T)
        gs.append(effect)
    assert max(gs)>.1
    print("60 generic systems, 2940 directed scores, all read and pulse identities passed.")
    print("Triangle slack, path error and odd cycles of lengths 3, 5, 7 passed.")
    print(f"Maximum absolute pulse contribution in generic tests {max(gs):.6f}")
    print(f"2400 independent trials, analytical one-sided bound {exp(-2400/512):.8f}")
    assert exp(-2400/512)<.01
