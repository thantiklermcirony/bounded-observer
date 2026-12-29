"""Exact finite certificates and a numerical propagation check for Source.md.

Run with assertions enabled and NumPy. No other local files required.
"""
from itertools import product
from fractions import Fraction as Q
import numpy as np

bits=list(product(range(2),repeat=2))
walsh=np.array([[(-1)**(a*c+b*d) for c,d in bits] for a,b in bits],dtype=np.int64)
m=np.array([[b+c+a*d for c,d in bits] for a,b in bits])
eye=np.eye(16,dtype=np.int64)
S=eye.reshape((4,)*4).swapaxes(0,1).reshape(16,16)
v=np.array([1,1,1,1,1,1,-1,-1,1,-1,1,-1,1,-1,-1,1],dtype=np.int64)
D=np.outer(v,v)                # 16 times the fixed one-dimensional projection
R=16*eye-D
B=[((m==j)*walsh)@walsh.T for j in range(4)]   # 4 times W coefficients
G={l:sum(np.kron(B[j],B[k].T)@S for j,k in product(range(4),repeat=2) if j-k==l)
   for l in range(-3,4)}       # 16 times F coefficients
assert all(np.array_equal(A@v,16*v*(l==0)) for l,A in G.items())
assert all(np.array_equal(G[-l],A.T) for l,A in G.items())
assert np.array_equal(sum(G.values()),16*S)

# Exact Laurent coefficients for tr F(z) F(iz) F(-z).
# Powers of i are handled by pairs of integer coefficients.
I4=[(1,0),(0,1),(-1,0),(0,-1)]
trace={j:[0,0] for j in range(-9,10)}
for a,b,c in product(G,repeat=3):
    q=int(np.trace(G[a]@G[b]@G[c]))
    i,j=I4[(b+2*c)%4]
    trace[a+b+c][0]+=i*q
    trace[a+b+c][1]+=j*q
expected={-1:[0,-2048],0:[4096,0],1:[0,2048]}
assert {k:q for k,q in trace.items() if any(q)}==expected
print("Common positive line and triple trace 1 - sin(t) verified coefficientwise.")

def quarter(t):
    return tuple(sum(I4[(t*l)%4][j]*A for l,A in G.items()) for j in (0,1))
quarters=[quarter(t) for t in range(4)]
for A,Bi in quarters:
    assert np.array_equal(A@A-Bi@Bi,256*eye)
    assert not (A@Bi+Bi@A).any()

# The unread channel minus the projection onto span{D,R}, at scale L.
# All arrays are signed int64, including products and rounding.
L=15*2**19
assert 2*256**2*L**2 < 2**63
proj=(15*np.outer(D,D)+np.outer(R,R))*(L//(256*15))

def contraction(four):
    real=np.eye(256,dtype=np.int64)*(L//2)-proj
    imag=np.zeros_like(real)
    if four:
        for A,Bi in quarters:
            real+=(np.kron(A,A)+np.kron(Bi,Bi))*(L//2048)
            imag+=(np.kron(Bi,A)-np.kron(A,Bi))*(L//2048)
    else:
        for A in G.values():
            real+=np.kron(A,A)*(L//512)
    # Seven rounded squarings. The exact initial matrix has norm <= 1.
    err=Q(0)
    for _ in range(7):
        assert max(np.abs(real).max(),np.abs(imag).max())<=L
        a=real@real-imag@imag
        b=real@imag+imag@real
        real,imag=(a+L//2)//L,(b+L//2)//L
        err=2*err+err**2+Q(1,40000)
    assert max(np.abs(real).max(),np.abs(imag).max())<=L
    sq=int(np.sum(real*real+imag*imag))
    assert 400*sq<L**2 and Q(1,20)+err<Q(1,16)
    return sq

for label,four in [("N=4",True),("N>=8",False)]:
    sq=contraction(four)
    print(label,"128 steps: rounded Frobenius norm squared",Q(sq,L**2),
          "certified operator norm on complement < 1/16")

# A nonzero minor after reduction i -> 16 modulo 257 is a nonzero
# Gaussian integer minor. Rows are scaled effects with up to 4 readings.
p=257
ops=[(16*eye+z*(A+16*Bi))%p for A,Bi in quarters for z in (1,-1)]
basis={}
layers=[]
def accept(row):
    w=row.ravel().copy()%p
    for pivot,row0 in basis.items():
        z=w[pivot]
        if z:
            w=(w-z*row0)%p
    where=np.flatnonzero(w)
    if len(where)==0:
        return None
    key=int(where[0])
    w=(w*pow(int(w[key]),-1,p))%p
    basis[key]=w
    return w.reshape(16,16)

front=[accept(R)]
for _ in range(4):
    nxt=[]
    for M in front:
        for A in ops:
            w=accept(A@M@A)
            if w is not None:
                nxt.append(w)
    layers.append(len(basis))
    front=nxt
assert layers==[5,21,89,120]
print("Active-sector history rank lower bounds at lengths 1 to 4:",layers)

# Independent direct floating-point propagation in the clock x pair space.
def W(t):
    return (walsh*np.exp(1j*t*m))@walsh.T/4

def frame(t):
    return np.kron(W(t),np.eye(4))

def ideal(times):
    fs=[frame(t)@S@frame(t).conj().T for t in times]
    ans=[]
    for signs in product((1,-1),repeat=len(times)):
        state=eye
        for z,F in zip(signs,fs):
            state=(eye+z*F)@state/2
        ans.append(np.vdot(state,state).real/16)
    return np.array(ans)

def source(times,n,amps):
    # Dress, translate by the time increment, undress, read ordinary swap.
    angles=np.arange(n)*(2*np.pi/n)
    frames=np.array([frame(t) for t in angles])
    table=np.exp(1j*np.outer(angles,np.arange(n)))/np.sqrt(n)
    init=(table@amps)[:,None,None]*eye
    def advance(x,dt):
        trans=(table*np.exp(-1j*np.arange(n)*dt))@table.conj().T
        translated=(trans@(frames@x).reshape(n,-1)).reshape(n,16,16)
        return frames.conj().swapaxes(1,2)@translated
    states=[init]
    last=0
    for t in times:
        evolved=[advance(x,t-last) for x in states]
        states=[(eye+z*S)@x/2 for x in evolved for z in (1,-1)]
        last=t
    ans=np.array([np.vdot(x,x).real/16 for x in states])
    assert abs(sum(ans)-1)<1e-11
    return ans

for n in (4,8):
    for j in range(n):
        times=(np.array([0,1,3,4,5,12])+j)*2*np.pi/n
        actual=source(times,n,np.ones(n)/np.sqrt(n))
        assert np.max(np.abs(actual-ideal(times)))<1e-11
print("Localized clock: 12 starts x 64 histories matched exactly on grid to 1e-11.")

times=np.array([.37,1.49,3.1,17.73])
for width in (8,24,48):
    n=width+6*len(times)+3
    amps=np.zeros(n)
    packet=np.sqrt(2/(width+1))*np.sin(np.pi*np.arange(1,width+1)/(width+1))
    amps[3*len(times):3*len(times)+width]=packet
    actual=source(times,n,amps)
    quad=np.arange(2*n+1)*(2*np.pi/(2*n+1))
    weights=abs(np.exp(1j*np.outer(quad,np.arange(n)))@amps)**2/len(quad)
    averaged=sum(w*ideal(times+u) for u,w in zip(quad,weights))
    assert np.max(np.abs(actual-averaged))<1e-11
    tv=np.sum(abs(actual-ideal(times)))/2
    assert tv<=9*len(times)**2*np.pi**4/(4*(width+1)**2)
    print("Smooth packet: width",width,"levels",n,"TV against target",format(tv,'.7f'),
          "phase-average identity to 1e-11")
