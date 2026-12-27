"""R289. From an ordinary blank bit to the real probe."""
from math import pi, sin, cos, sqrt, gcd
import numpy as np
from numpy import kron as K

I = np.eye(2)
Z = np.diag([1., -1.])
X = I[::-1]
P = (I+Z)/2
e = I[:,0]
minus = (e-I[:,1])/sqrt(2)
plus = Z@minus
def close(x,y):
    np.testing.assert_allclose(x,y,atol=3e-12,rtol=0)

def xor_no(A):
    return K(A,I)+K(I-A,X)

def native(N,k):
    x = k*pi/(2*N)
    a = np.array([cos(x), sin(x)])
    Q = np.outer(a,a)
    m = N//2 if k==1 or N%2==0 else max(range(1,N),key=lambda j:sin(2*j*x)**2)
    s,c = sin(2*m*x),cos(2*m*x)
    U = np.linalg.matrix_power(xor_no(Q)@xor_no(P),m)
    w = (U @ K(e,e)).reshape(2,2)
    close(w[1],s*minus/sqrt(2))
    close(w[0],(plus+c*minus)/sqrt(2))
    # Returned sign implementation of B=R^m Z, tested on both columns.
    embed = K(I,minus[:,None])
    W = U@xor_no(P)@embed
    B = embed.T@W
    close(W,embed@B)
    close(B,c*Z+s*X)
    # One untouched address, two carriers. Address 0 selects A, 1 selects B.
    def select(M):
        return K(P,K(M,I))+K(I-P,K(I,M))
    flag0 = K(np.eye(8),e[:,None])
    flag1 = K(np.eye(8),I[:,1:2])
    G = K(select(P),I)+K(select(I-P),X)
    circuit = G@K(select(B),I)@G@flag0
    close(flag1.T@circuit,s*select(X))
    close(select(Z)@flag0.T@circuit,c*np.eye(8))
    return m,s*s

def probe(n,b):
    # Amplitudes from actual pair toggles. The coin is uncomputed by B.
    state = {b:1.0}
    for _ in range(n-1):
        new = {}
        for prev,amp in state.items():
            for coin in (0,1):
                phase = -1 if coin and not (prev&1) else 1
                after_first = (prev<<1)^2
                word = after_first^(1 if coin else 2)
                assert word&1 == coin and word not in new
                new[word] = amp*phase/sqrt(2)
        state = new
    vec = np.zeros(2**n)
    for i,v in state.items():
        vec[i] = v
        assert i.bit_count()%2==b
        assert np.sign(v)==(-1)**(i.bit_count()//2)
    close(vec@vec,1)
    return vec

def budget(n,m,r,A,B):
    fail = min(1,n*(1-r/2)**A+(2*n-1)*(1-r)**B)
    return fail,n*A*(4*m+2)+(2*n-1)*B*(8*m+16)+6*(n-1)

if __name__=="__main__":
    count = 0
    for n in range(2,50):
        for k in range(1,n):
            if gcd(k,4*n)!=1:
                continue
            m,r = native(n,k)
            assert r>=.75-1e-12
            count+=1
    for n in range(2,15):
        z = np.array([1.,-1j])/sqrt(2)
        u = z.copy()
        for _ in range(n-1):
            u = K(u,z)
        for b in (0,1):
            close(probe(n,b),1j**b*(u+(-1)**b*u.conj())/sqrt(2))
    print(count,"native angles. All herald, flag and correction matrices passed.")
    print("26 real probes from 2 through 14 carriers, both parities passed.")
    print("k=1  N    m     success per blank     abort bound (A=24, B=12)   reader cap")
    for n in (2,3,4,5,8,31,32,101):
        m,r=native(n,1)
        abort,cap=budget(n,m,r,24,12)
        print(f"   {n:3d} {m:4d}        {r/2:.8f}             {abort:.9f}          {cap:10d}")
