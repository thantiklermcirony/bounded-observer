"""R486. Direct simulation, including the readout entanglement and hidden phases."""
import numpy as np
from math import sin, cos, pi, sqrt

I = np.eye(2,dtype=complex)
X = I[::-1]
Z = np.diag([1.,-1.])
Y = 1j*X@Z
S = np.array([0.,1.,-1.,0.])/sqrt(2)
P = np.outer(S,S)
E = np.eye(4)-P
J = np.array([[0.,-1.],[1.,0.]])
H = np.array([[0,-1,-1,-1],[1,0,-1,1],[1,1,0,-1],[1,-1,1,0]])/sqrt(3)
close = lambda a,b:np.testing.assert_allclose(a,b,atol=2e-12,rtol=1e-11)


def apply(M,v,positions):
    axes = list(positions)+[i for i in range(v.ndim) if i not in positions]
    w = v.transpose(axes)
    return (M@w.reshape(len(M),-1)).reshape(w.shape).transpose(np.argsort(axes))


def read(R,T,double=False,extra=False):
    # Last axis stores incoherent initial alternatives, first is hidden.
    # Each tensor contains all pure start amplitudes, with their weights.
    assert not (double and extra)
    h = len(T)
    v = np.eye(h)/sqrt(h)
    for _ in range(1+double):
        v = np.einsum('i...j,ab->i...abj',v,S.reshape(2,2))
    if extra:
        v = np.einsum('i...j,ab->i...ajb',v,I/sqrt(2))
    for i in range(1+double):
        v = apply(R,v,[1+2*i,0])
    v = apply(T,v,[0])
    if extra:
        v = apply(R,v,[3,0])
        v = apply(T,v,[0])
    for i in range(1+double):
        v = apply(R,v,[2+2*i,0])
    close(np.linalg.norm(v),1)
    if not double:
        return np.linalg.norm(apply(E,v,[1,2]))**2
    return np.array([[np.linalg.norm(apply(b,apply(a,v,[1,2]),[3,4]))**2
                      for b in [P,E]] for a in [P,E]])


def example(k,labels,L,rng):
    h = len(k)
    a = pi/(2*L)
    R = sum(np.kron(U*np.exp(1j*rng.uniform(-pi,pi)),np.diag(np.eye(h)[i]))
            for i,U in enumerate(labels))
    V = cos(a)*np.eye(h)+sin(a)*k
    close(V.T@V,np.eye(h))
    close(k@k,-np.eye(h))
    close(R.conj().T@R,np.eye(2*h))
    for n in range(2*L+2):
        T = np.linalg.matrix_power(V,n)
        p = sin(n*a)**2
        close(read(R,T),p)
        close(read(R,T,True),np.diag([1-p,p]))
    half = np.linalg.matrix_power(V,L)
    r = read(R,half,extra=True)
    close(r,0 if h==2 else 2/3)
    # Sum the squared commutators for the unread visit.
    B = R.reshape(2,h,2,h).transpose(0,2,1,3).reshape(4,h,h)/sqrt(2)
    defect = 0
    for b in B:
        for c in B:
            C = k.conj().T@b.conj().T@c@k
            for t in B:
                defect += np.linalg.norm(C@t-t@C)**2
    close(defect/(2*h),r)
    rank = np.linalg.matrix_rank(B.reshape(4,h*h))
    assert rank == h
    return r


def general(h,rng):
    def unit(n):
        return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    U = [unit(2) for _ in range(h)]
    T = unit(h)
    R = sum(np.kron(u,np.diag(np.eye(h)[i])) for i,u in enumerate(U))
    x = 1-abs(np.array([[np.trace(v.conj().T@u)/2 for u in U] for v in U]))**2
    w = abs(T)**2/h
    close(read(R,T),(x*w).sum())
    z = read(R,T,True)
    close(z[1,1],(w*x*x).sum())
    close(z[1,0]+z[0,1],2*(w*x*(1-x)).sum())
    close(read(R,I if h==2 else np.eye(h)),0)


if __name__ == '__main__':
    rng = np.random.default_rng(486)
    for h in [2,3,4,5]:
        for _ in range(12):
            general(h,rng)
    print('48 complex devices matched single and double pair formulas.')
    for L in [4,5,6,8,11,16]:
        a = example(J,[I,Z],L,rng)
        b = example(H,[I,X,Y,Z],L,rng)
        print('L',L,'all gaps 0 to',2*L+1,'match, unread midpoint',round(abs(a),8),round(b,8))
    print('Midpoint commutator identity and read ranks 2,4 checked.')
