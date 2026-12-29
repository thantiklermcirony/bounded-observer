"""Mode.md. Synthetic hidden filtering, singular normalization and phase recovery."""
import numpy as np

def dag(a):
    return a.conj().T
def chk(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=1e-10)
def tr(a):
    return np.trace(a)
def op(ks,x):
    return sum(k@x@dag(k) for k in ks)
def spmat(ks):
    return sum(np.kron(k,k.conj()) for k in ks)
def pick(S,x,z):
    val,vec=np.linalg.eig(S)
    keep=np.isclose(val,z,rtol=0,atol=1e-8)
    assert np.any(keep)
    return (vec@(keep*np.linalg.solve(vec,x.ravel()))).reshape(x.shape)
def pad(x,d):
    out=np.zeros((d,d),dtype=complex)
    out[:len(x),:len(x)]=x
    return out
def ineq(ks,E):
    g=np.eye(len(E))-E-sum(dag(k)@k for k in ks)
    assert np.linalg.eigvalsh(g).min()>=-1e-12

theta=np.arccos(-1/3)
z=np.exp(1j*theta)
U=np.array([[np.cos(theta/2),-np.sin(theta/2)],[np.sin(theta/2),np.cos(theta/2)]])
Z=np.diag([1.,-1.])
a=.5
zero=np.diag([1.,0.])
I=np.eye(2)
def filtered(r):
    F=np.diag([1.,r])
    L=np.linalg.inv(F)
    k=np.sqrt(a)*F@U@L
    E=.125*L@L
    D=.125*L@Z@L
    ineq([k],E)
    assert np.linalg.eigvalsh(E+D).min()>=0 and np.linalg.eigvalsh(E-D).min()>=0
    x=zero
    for j in range(128):
        chk(tr(E@x),.125)
        chk(tr(D@x),.125*np.cos(j*theta))
        chk(tr(x),1+(r*r-1)*np.sin(j*theta/2)**2)
        x=k@x@dag(k)/a
    return tr(k@zero@dag(k))

def hidden():
    # Core, live but transient direction, and a never-reporting direction.
    F=np.diag([1.,1.2])
    L=np.linalg.inv(F)
    T=[pad(np.sqrt(a)*F@U@L,4)]
    for j in range(2):
        k=np.zeros((4,4))
        k[2,:2]=np.sqrt(.2*a)*L[j]
        T.append(k)
    T.append(np.diag([0.,0.,0.,1.]))
    E=np.diag([.12,.12/1.2**2,.1,0.])
    D=pad(.12*L@Z@L,4)
    ineq(T,E)
    for sign in [-1,1]:
        assert np.linalg.eigvalsh(E+sign*D).min()>=-1e-14
    launch=np.diag([.8,0.,.16,.04])
    x=launch
    for n in range(100):
        chk(tr(E@x)/a**n,.112)
        chk(tr(D@x)/a**n,.096*np.cos(n*theta))
        x=op(T,x)
    W=np.linalg.solve(np.eye(16)-dag(spmat(T))/2,E.ravel()).reshape(4,4)
    assert np.linalg.matrix_rank(W)==3
    chk(W[3],0.)
    ks=[k[:3,:3]/np.sqrt(a) for k in T]
    S=spmat(ks)
    h=pick(dag(S),np.eye(3),1.)
    R=pick(S,launch[:3,:3],1.)
    X=pick(S,launch[:3,:3],z)
    chk(h,1.42*pad(L@L,3))
    chk(R,np.diag([.4,.4*1.2**2,.16]))
    chk(tr(X@D[:3,:3]),.048)
    assert np.linalg.matrix_rank(h)==2 and np.linalg.matrix_rank(R)==3
    H=np.diag(np.sqrt(np.diag(h[:2,:2]).real))
    Y=H@X[:2,:2]@H
    V=[H@k[:2,:2]@np.linalg.inv(H) for k in ks]
    chk(op([dag(k) for k in V],I),I)
    chk(op(V,Y),z*Y)
    chk(V[0],U)
    chk(H@R[:2,:2]@H,.4*1.42*I)
    A=pick(dag(spmat(V)),Z,z)
    A/=np.linalg.norm(A)
    P=A@dag(A)
    Q=dag(A)@A
    for x,t in [(P,1),(Q,1),(A,z),(dag(A),z.conjugate())]:
        chk(op([dag(k) for k in V],x),t*x)
    for x,y in [(P@P,P),(Q@Q,Q),(P+Q,I),(P@Q,0.),(A@A,0.),(P@A@Q,A)]:
        chk(x,y)

if __name__=='__main__':
    s0,s1=filtered(1.),filtered(1.2)
    assert abs(s0-s1)>.1
    print(f"128 identical pairs of terminal probabilities. One-round survival {s0:.6f} vs {s1:.6f}.")
    hidden()
    print("4 input dimensions, 3 with terminal access, 2 after positive normalization.")
    print("Both terminal sequences checked through round 99 with singular conditioning.")
    print("The rotating matrix units, two projections and phase checked.")
    for eps in (.1,.001,.00001):
        B=(1-eps)*np.kron(U,U)+eps*np.outer(I.ravel(),I.ravel())/2
        mod=np.sort(abs(np.linalg.eigvals(B)))
        chk(mod,[1-eps]*3+[1.])
        x=zero
        for j in range(65):
            chk(tr(Z@x),np.cos(j*theta)*(1-eps)**j)
            x=(B@x.ravel()).reshape(2,2)
    print("Depolarized alternatives: 3 contracting phase examples passed.")
