"""Lossless contacts and a free propagation counterexample."""
import numpy as np
from numpy.linalg import norm, solve

rng=np.random.default_rng(760390)

def random_contact(d):
    a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return (a+a.conj().T)/(2*np.sqrt(d))

def adj(a):
    return a.conj().T

def eq(x,y):
    assert norm(x-y) < 2e-11

def contact(X):
    d=len(X)
    I=np.eye(d)
    t=solve(I+1j*X,I)
    r=t-I
    S=np.block([[r,t],[t,r]])
    eq(adj(S)@S,np.eye(2*d))
    eq(adj(t)+t,2*adj(t)@t)
    eq(-1j*(solve(t,I)-I),X)
    # Independent point boundary solve with c+d=a+b and
    # i[(c-d)-(a-b)] = 2X(a+b), scaled by the common wave number.
    L=np.block([[I,-I],[1j*I-2*X,1j*I]])
    R=np.block([[-I,I],[1j*I+2*X,1j*I]])
    eq(solve(L,R),S)
    return S

def join(S1,S2,phase):
    # Solve for both internal waves, column by column for a basis of inputs.
    d=len(S1)//2
    I=np.eye(d)
    O=np.zeros_like(I)
    a=np.hstack((I,O))
    b=np.hstack((O,I))
    r,t=S1[:d,:d],S1[:d,d:]
    R,T=S2[:d,:d],S2[:d,d:]
    p=np.exp(1j*phase)
    y,z=np.vsplit(solve(np.block([[I,-p*r],[-p*R,I]]),
                         np.vstack((t@a,T@b))),2)
    S=np.vstack((r@a+p*t@z,p*T@y+R@b))
    eq(adj(S)@S,np.eye(2*d))
    return S

count=0
for d in (1,2,3,4,7):
    I=np.eye(d)
    for _ in range(12):
        X,Y=random_contact(d),random_contact(d)
        if d>1:
            assert norm(X@Y-Y@X)>1.e-6
        A,B=contact(X),contact(Y)
        C=contact(X+Y)
        eq(join(A,B,0.),C)
        eq(join(B,A,0.),C)
        eq(join(A,contact(-X),0.),contact(0*X))
        for phase in (0.001,0.37,np.pi/2,np.pi):
            p=np.exp(1j*phase)
            H=join(A,B,phase)
            U=H[d:,:d]/p
            eq(solve(U,I),I+1j*(X+Y)+(p*p-1)*X@Y)
            assert norm(U-C[d:,:d],2) <= 2*abs(np.sin(phase))*norm(X,2)*norm(Y,2)+1.e-12
            count+=1
print("60 contact pairs, including 48 noncommuting. Boundary matching, lossless composition and cancellation passed.")
print(count,"spaced pair tests passed the inverse formula and norm estimate.")
X=np.array([[0.,-.5j],[.5j,0.]])
t=contact(X)[2:,:2]
eq(t,np.array([[.8,-.4],[.4,.8]]))
p=norm(t[:,0])**2
q=abs(t[1,0])**2/p
assert abs(p-.8)<1.e-14 and abs(q-.2)<1.e-14
print("Pauli y at half strength. Transmission %.6f, conditional flip %.6f."%(p,q))
Z=np.array([[.5]])
for sign in (1,-1):
    a,b=contact(Z),contact(sign*Z)
    v=abs(join(a,b,0.)[1,0])**2
    w=abs(join(a,b,np.pi/2)[1,0])**2
    assert abs(v-(.5 if sign==1 else 1.))<1.e-13
    assert abs(w-(.8 if sign==1 else 4/9))<1.e-13
    print("Second sign %+d. Matched %.8f, quarter wavelength %.8f."%(sign,v,w))
