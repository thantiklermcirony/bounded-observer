"""Numerical product-clock family and exact eight-dimensional minors."""
from itertools import permutations
from fractions import Fraction
import numpy as np
from walk import X,Y,Z

def pair(n,twist):
    a=np.roll(np.eye(n),1,axis=0)
    b=np.diag(np.exp(1j*(2*np.arange(n)+twist)*np.pi/n))
    if n==4 and twist==0:
        b=np.diag([1,1j,-1,-1j])
    re=lambda c:(c+c.conj().T)/2
    im=lambda c:(c-c.conj().T)/2j
    return im(a),im(b),re(a),re(b)


s,t,c,d=pair(4,0)
j=np.kron(Z,np.eye(4))
h=np.kron(X,s)+np.kron(Y,t)+np.kron(Z,np.eye(4)-c-d)


def minor(a):
    # Determinant of twice the input via permutation expansion.
    # Built-in integer pairs are used after the entrywise check.
    a=a*2
    v=[[(int(z.real),int(z.imag)) for z in row] for row in a]
    assert np.array_equal(a,[[complex(x,y) for x,y in row] for row in v])
    total=imag=0
    for p in permutations(range(len(a))):
        x=(-1)**sum(p[l]>p[r] for r in range(len(a)) for l in range(r))
        y=0
        for i,k in enumerate(p):
            u,w=v[i][k]
            x,y=x*u-y*w,x*w+y*u
            if not (x or y):
                break
        total+=x
        imag+=y
    assert imag==0
    return Fraction(total,2**len(a))


def probe(n):
    a,b,cc,dd=pair(n,1)
    g=np.kron(h,np.eye(n))+np.kron(j,2*np.eye(n)-cc-dd)
    f=np.kron(X,g)+np.kron(Y,np.kron(np.eye(8),a))+np.kron(Z,np.kron(np.eye(8),b))
    e=np.linalg.eigvalsh(f)
    gap=np.min(np.abs(e))
    index=abs(np.sign(e).sum())/2
    J4=2*np.sin(np.pi/n)**2
    assert index==1 and gap>.15
    assert index*gap**2<2*np.sqrt(6)*4*n*np.sqrt(J4)
    print(f"{n:3d} {gap:.9f} {index:.0f} {J4:.9f} {index/(4*n*np.sqrt(J4)):.9f}")


if __name__=="__main__":
    m=h[np.ix_([1,2,3,4,5,6,7,0],[1,2,3,4,5,6,7,0])]
    minors=[minor(m[:k,:k]) for k in range(1,9)]
    assert minors==[1,Fraction(7,4),Fraction(3,2),Fraction(-3,4),2,Fraction(-13,4),5,-3]
    print("exact leading minors",*minors)
    print("  N gap         abs_index J4      abs_index/(d sqrt(J4))")
    for n in (12,16,20,24,32,48,64):
        probe(n)
