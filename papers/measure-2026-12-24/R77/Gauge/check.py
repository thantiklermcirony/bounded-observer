"""Signed lapse controls, static and dynamic. Independent matrix checks in memory."""
import numpy as np
from scipy.linalg import expm
from itertools import combinations
from math import pi
from flint import arb, acb, acb_mat, ctx
rng=np.random.default_rng(77009)
def eq(x,y):
    assert np.max(abs(np.asarray(x)-y))<3e-10
def evolve(H,t):
    return expm(-1j*t*H)
def test_clock():
    m=4
    n=2*m
    words=sorted(combinations(range(n),m),key=sum,reverse=True)
    idx={w:i for i,w in enumerate(words)}
    N=len(words)
    heights=np.array([np.maximum(np.arange(n+1)%2,
               np.r_[0,np.cumsum([1 if j in w else -1 for j in range(n)])]) for w in words])
    z=np.diff(heights,axis=1)
    eq(z*z,1.)
    edges=[]
    A=np.zeros((n,N,N),complex)
    for e in range(n):
        A[e]=np.diag(1.1+.04*(1+z[:,e]/2)**2)
    for a,w in enumerate(words):
        for j in w:
            if j and j-1 not in w:
                b=idx[tuple(j-1 if q==j else q for q in w)]
                h=np.sqrt(j*(n-j))/m*np.exp(1j*rng.normal())
                active=heights[b,j]!=heights[a,j]
                edges.append((a,b,j,h,active))
                for e in [j-1,j]:
                    A[e,b,a]=h/2
                    A[e,a,b]=h.conjugate()/2
    assert min(np.linalg.eigvalsh(A).flatten())>0
    assert sum(e[-1] for e in edges)==38
    for _ in range(36):
        s=rng.uniform(-1.,1.,n)
        angle=rng.uniform(-7.,7.,n)
        w=rng.uniform(.6,1.2,n)
        def make(angle):
            R=np.exp(z.T*(s+1j*angle)[:,None]/2)
            return np.einsum('i,ij,ijk,ik->jk',w,R.conj(),A,R)
        H=make(angle)
        F=make(-angle)
        assert np.linalg.eigvalsh(H)[0]>0
        factors=(w[:-1]*np.exp(-1j*angle[:-1])+w[1:]*np.exp(1j*angle[1:]))/2
        phase=np.exp(1j*heights[:,1:-1]@np.angle(factors)/2)
        ref=make(np.zeros(n))
        for a,b,j,h,active in edges:
            if active:
                ref[b,a]=h*abs(factors[j-1])
                ref[a,b]=ref[b,a].conjugate()
            eq(H[b,a],ref[b,a]*phase[b]*phase[a].conjugate())
        eq(H,phase[:,None]*ref*phase[None,:].conj())
        eq(F,phase[:,None].conj()*ref*phase[None,:])
        # Intrinsic phases are deliberately complex and need not reverse.
        eq(abs(evolve(H,.57))**2,abs(evolve(F,.57))**2)
        eq(abs(factors)**2,(w[:-1]**2+w[1:]**2+2*w[:-1]*w[1:]*np.cos(angle[:-1]+angle[1:]))/4)
    print('36 static fields on 70 cuts. 38 active and 102 idle exchanges. Both orientations passed.')
test_clock()

def contact(d,u,L,g=.3,rate=1.,C=.8):
    # sigma in (-1,+1) runs fastest. Idle settings fully interconnected.
    count=len(d)
    bare=np.kron(np.eye(count),np.array([[2*C,g],[g,2*C]]))
    bare+=rate*np.kron(np.ones((count,count))-np.eye(count),np.eye(2))
    total=0
    for k in [1,-1]:
        arg=np.kron(d+k*u,[-1,1])
        R=np.exp((1+1j*L)*arg/2)
        total+=R[:,None].conj()*bare*R[None,:]/2
    assert np.linalg.eigvalsh(total)[0]>0
    return total

for trial in range(64):
    d=rng.normal(size=2)
    u=rng.normal(size=2)
    L=rng.uniform(-2,2)
    H=contact(d,u,L)
    B=contact(d,u,-L)
    eq(abs(evolve(H,.64))**2,abs(evolve(B,.64))**2)
    loop=H[1,0]*H[3,1]*H[2,3]*H[0,2]
    eq(loop.imag,0)
print('64 arbitrary binary controls. Opposite signs indistinguishable at fixed generator.')

def pulse(s,L):
    return contact(np.array([s]),np.zeros(1),L,g=1.,C=1.)
mix=evolve(pulse(0,0),pi/4)
for s in np.linspace(-1,1,11):
    for L in (-1.,0.,1.):
        d=2*np.sinh(s)
        O=np.hypot(1,d)
        for t in (.71,pi/(2*O)):
            U=evolve(pulse(s,L),t)
            eq(abs((U@mix)[1,0])**2-abs((mix@U)[1,0])**2,
               2*d*np.sin(L*s)*np.sin(O*t)**2/O**2)
s=np.arcsinh(.5)
U=evolve(pulse(s,1),pi/(2*np.sqrt(2)))
print('66 pulse pairs. Matched P(0 then s) %.9f, P(s then 0) %.9f.'%
      (abs((U@mix)[1,0])**2, abs((mix@U)[1,0])**2))

def square(s,L,A):
    H=contact(np.array([0,s]),np.zeros(2),A)
    H[3,2]=.3*np.exp(-1j*L*s)
    H[2,3]=H[3,2].conjugate()
    assert np.linalg.eigvalsh(H)[0]>0
    x=(H@H)[3,0]
    y=(H@H@H)[3,0]
    eq(abs(x)**2,.09*(2*np.cosh(s)+2*np.cos((A-L)*s)))
    eq((x.conjugate()*y).imag,.09*1.6*np.expm1(-s)*np.sin((A-L)*s))
    return H
for A in (-1.,0.,1.):
    for L in (-1.,0.,1.):
        for s in np.linspace(-1,1,11):
            H=square(s,L,A)
            if A==L:
                eq(H,contact(np.array([0,s]),np.zeros(2),A))
                eq(abs(evolve(H,.64)[3,0])**2,abs(evolve(H,.64)[0,3])**2)
print('99 reference squares. Fourth and fifth order coefficients checked.')

def triangle(h,L):
    s=h*np.arange(3)
    H=contact(np.zeros(3),s,L)
    K=H[::2,::2]
    M=H[::2,1::2]
    eq(M,np.diag(.3*np.cos(L*s)))
    loop=K[1,0]*K[2,1]*K[0,2]
    eq(loop.imag,.5*np.sinh(h)*np.sin(L*h)*(np.cosh(h)-np.cos(L*h)))
    direct=abs(evolve(H,.5))**2
    a=direct[:2,2].sum()
    b=direct[2:4,0].sum()
    pred=0.
    for m in [-1,1]:
        delta=np.diff(np.linalg.eigvalsh(K+m*M))
        x=np.r_[delta,delta.sum()]
        pred+=8*loop.imag*np.prod(.25*np.sinc(.25*x/pi))
    eq(a-b,pred)
    F=np.kron(abs(K),np.eye(2))+np.kron(M,[[0,1],[1,0]])
    assert np.linalg.eigvalsh(F)[0]>0
    eq(abs(F),abs(H))
    eq(evolve(F,.5),evolve(F,.5).T)
    for i,j in combinations(range(3),2):
        ix=np.ix_([2*i,2*i+1,2*j,2*j+1],[2*i,2*i+1,2*j,2*j+1])
        eq(abs(evolve(F[ix],.46))**2,abs(evolve(H[ix],.46))**2)
    return a,b
for L in np.linspace(-2,2,21):
    for h in (.3,.6,1.):
        a,b=triangle(h,L)
        if L:assert (a-b)*L>0
print('63 triangles. All 189 two-setting restrictions matched the real competitor.')

ctx.prec=200
# Independent enclosures from the sign-even and sign-odd 3 by 3 blocks.
a=arb(0)
b=arb(0)
for m in (-1,1):
    def elem(i,j):
        y=acb(i+j,j-i)/2
        return y.cosh() + (arb(i).cosh()*3/5 + m*arb(i).cos()*3/10 if i==j else 0)
    H=acb_mat([[elem(i,j) for j in range(3)]for i in range(3)])
    U=(-acb(0,1)*H/2).exp()
    a+=abs(U[0,1])**2/2
    b+=abs(U[1,0])**2/2
assert arb('.09947')<a<arb('.09949')
assert arb('.05061')<b<arb('.05063')
assert arb('.04886')<a-b<arb('.04887')
print('Triangle P(1 to 0)',a.str(12),'P(0 to 1)',b.str(12),'difference',(a-b).str(12))

# Finite-time gain decisions after fixing the controller gain to +1.
s=arb(3)/4
g=arb(3)/10
price=arb(8)/5
x=acb(1,-1)*s/2
for l,low,high in [(-1,'.03967','.03968'),(0,'.06924','.06925'),(1,'.09343','.09344')]:
    a=(-x).exp()
    b=x.exp()
    k=g*acb(0,-l*s).exp()
    H=acb_mat([[price,g,a.conjugate(),0],[g,price,0,b.conjugate()],
               [a,0,price*(-s).exp(),k.conjugate()],[0,b,k,price*s.exp()]])
    U=(-acb(0,arb(3)/2)*H).exp()
    f=abs(U[3,0])**2
    rev=abs(U[0,3])**2
    assert arb(low)<f<arb(high)
    assert price*(2+s.exp()+(-s).exp())<8
    eq(complex(U[3,0]),evolve(square(.75,l,1.),1.5)[3,0])
    print('Controller +1, active %+d. Forward'%l,f.str(12),'reverse',rev.str(12))
