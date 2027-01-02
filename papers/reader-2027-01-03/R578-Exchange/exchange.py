"""Reversible copy, syndrome and correction in the rest dynamics of a two-speed pencil."""
import numpy as np
from scipy.linalg import schur
from numpy.linalg import eigh,eigvalsh,norm

def bits(j):return [(j>>i)&1 for i in range(6)]
def basis(a,b,c,s,t,l):return a+2*b+4*c+8*s+16*t+32*l
def tick(j):
    a,b,c,s,t,l=bits(j)
    if l==0:
        b,c=b^a,c^a
    else:
        b,c=b^a,c^a
        a^=b&c
        b,c,s,t=s,t,b,c
        b,c=b^a,c^a
    return basis(a,b,c,s,t,1-l)
image=[tick(i) for i in range(64)]
assert sorted(image)==list(range(64))
U=np.eye(64)[:,image]
D=np.diag([1.]*32+[2.]*32)
def generator(U):
    T,V=schur(U,output="complex")
    ang=(-np.angle(np.diag(T)))%(2*np.pi)
    ang[ang<1e-10]=2*np.pi
    return (V*ang)@V.conj().T
def evolve(H):
    w,V=eigh(H)
    return (V*np.exp(-1j*w))@V.conj().T
A=generator(U)
assert eigvalsh(A).min()>0 and norm(A-A.conj().T)<1e-11
assert norm(evolve(A)-U)<1e-11 and norm(D@A-A@D)>1
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
M=np.kron(np.kron(Z,I),A)
G=[np.kron(X,s) for s in (X,Y,Z)]
B=[np.kron(g,D) for g in G]
Id=np.eye(256)
for i,F in enumerate(B):
    assert norm(M@F+F@M)>1 and abs(np.trace(F))<1e-13
    assert abs(norm(F@F-2.5*Id)/16-1.5)<1e-13
    for j in range(i):assert norm(F@B[j]+B[j]@F)==0
print("Rest log bounded by 2pi, invertible, noncommuting with speed. 64-state permutation verified.")
print("Three isotropic input axes. Normalized square defect on each axis: 1.500000")
def tests(B):
    y,Q=eigh(Id-B)
    mm=abs(Q.conj().T@M@Q)**2
    v=np.outer(y,y)
    r=(mm*v).sum()/mm.sum()
    a=(mm/v).sum()/mm.sum()
    return np.exp(2*np.log(y).mean())*a,r*a-1
for speed in ["single","double"]:
    for sign in [1,-1]:
        B0=B[2] if speed=="double" else np.kron(G[2],np.eye(64))
        R,delta=tests(.25*sign*B0)
        if speed=="single":assert abs(R-1)+abs(delta)<1e-12
        else:assert delta>1e-4
        print(speed,"sign",sign,"R %.7f complementary excess %.7f"%(R,delta))
# A classical bit encoded in a standard basis state. Same error flips throughout the spinor.
starts=np.eye(256)[:,[0,1]]
for p in [0,.001,.01,.05]:
    H=M+(2*B[0]-B[1]+2*B[2])*(p/3)
    V=evolve(H)
    worst=0
    for msg in (0,1):
        x=starts[:,msg]
        for err in [0,1,2,4]:
            y=V@((V@x)[np.arange(256)^err])
            k=tick(tick(msg)^err)
            assert bits(k)[:3]==[msg]*3 and bits(k)[5]==0
            assert len(set(tick(tick(msg)^e) for e in [0,1,2,4]))==4
            # Bound failure of complete output including clock, spinor and syndrome.
            bad=norm(np.delete(y,k))**2
            assert bad<=(4*p)**2+1e-20
            if p==0:assert norm(y-Id[:,k])<1e-10
            worst=max(worst,bad)
    print("momentum %.3f worst joint failure %.9f, upper %.9f"%(p,worst,(4*p)**2))
print("Both input bits and all four single-error cases passed per momentum")
