"""Exact recurrence tests and a floating-point simulation using only Python 3."""
from fractions import Fraction as F
from math import prod, sqrt, sin, cos, pi
from cmath import exp

def det(diagonal, squares, x):
    p,q=1,x-diagonal[0]
    for d,t in zip(diagonal[1:],squares):
        p,q=q,(x-d)*q-t*p
    return q

a=[F(21,16),F(5,2),6,6,F(5,2),F(21,16)]
x=[0,1,2,3,4,5,8]
bias=[0,0,F(3,4),F(9,4),F(3,4),0,0]
w=[F(y,1024) for y in (21,120,280,336,210,56,1)]
assert sum(w)==1
Ms=[]
for sign in (1,-1):
    D=[F(21,4)+sign*y for y in bias]
    E=[F(21,4)+sign*(j-F(11,4)) for j in x]
    assert all(e>=0 and (2*e)%2==int(sign==1) for e in E)
    # Parity blocks, characteristic roots and endpoint spectral weights.
    for e,j,m in zip(E,x,w):
        assert det(D,a,e)==0
        even=det(D[:4],a[:2]+[12],e)
        odd=det(D[:3],a[:2],e)
        assert (even==0)==(j%2==0) and (odd==0)==(j%2==1)
        assert det(D[1:],a[1:],e)/prod(e-y for y in E if e!=y)==m
    Ms.append([sum(m*e**k for m,e in zip(w,E)) for k in range(6)])
    print('Seven positions, sign',sign,'energies',*E)
    print('Moments through five',*Ms[-1])
    for r in range(301):
        u=r*pi/150
        arrival=sum(m*(-1)**j*exp(-1j*u*e) for m,j,e in zip(w,x,E))
        y=cos(u/2)**2
        assert abs(abs(arrival)**2-(1-y)**6*(1+3*y/4+21*y*y/16))<1e-12
assert Ms[0][:5]==Ms[1][:5]
assert Ms[0][5]-Ms[1][5]==F(315,64)
assert sum(m*m for m in w)==F(126687,524288)
print("Difference at order five", Ms[0][5]-Ms[1][5])
print("Uniform-time success", sum(m*m for m in w))
A=[F(218405,4),87362,F(3315,2)**2,87362,F(218405,4)]
subsets=[]
for sign in [1,-1]:
    E=([2508,2783,2926,3249,3344,6061] if sign==1 else [0,2717,2812,3135,3278,3553])
    D=[F(6061,2)+sign*t for t in [0,0,1344,1344,0,0]]
    for e in E:
        assert det(D,A,e)==0
        parity=(-1)**e
        assert det(D[:2]+[D[2]-parity*F(3315,2)],A[:2],e)==0
    subsets.append({e%13 for e in E})
    print("Six positions, sign",sign,"mod 13",*sorted(subsets[-1]))
assert subsets[0].isdisjoint(subsets[1])

def inner(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))

def simulate(n,j,b):
    # One fixed shell. Energy-pair coordinates, then order bit.
    def packet(b):
        return [exp(-2j*pi*k*b/n)/sqrt(n) for k in range(n)]
    m=2*n
    psi=packet(b) if b is not None else [(p+2j*q)/sqrt(5) for p,q in zip(packet(1),packet(2))]
    data=[z/sqrt(2) for z in psi+psi]
    W=[exp(-2j*pi*k*j/n) for k in range(n)]
    def pulse(x):
        mean=sum(x)/n
        return [z-2*mean for z in x]
    def shift(x,adj=False):
        return [u*(v.conjugate() if adj else v) for u,v in zip(x,W)]
    def had(t):
        a,b=t[:n],t[n:]
        return [(u+s*v)/sqrt(2) for s in (1,-1) for u,v in zip(a,b)]
    def gate(k,t,adj=False):
        if k==1:
            return pulse(t[:n])+shift(t[n:],adj)
        if k==2:
            if adj:
                z=had(t)
                return shift(z[:n],True)+pulse(z[n:])
            return had(shift(t[:n])+pulse(t[n:]))
        return t
    read=gate(2,gate(1,data))
    p=inner(read[n:],read[n:]).real
    if b is not None:
        assert abs(p-int((b==0)!=((b+j)%n==0)))<1e-12
    def K(t):
        # Actual seven-position block Hamiltonian with 21/4 shift removed.
        z=[s*bias[k]*(1 if i<n else -1)
           for k in range(7) for i,s in enumerate(t[k*m:(k+1)*m])]
        for k in range(1,7):
            for src,r,adj in [(k-1,k,False),(k,k-1,True)]:
                for i,x in enumerate(gate(k,t[src*m:(src+1)*m],adj)):
                    z[r*m+i]-=sqrt(a[k-1])*x
        return z
    # Fifty small exponential steps. Bare energy (n-1)g is a common shift.
    tau=2*pi/50
    state=data+[0j]*(6*m)
    shift0=n-1+21/4
    for q in range(51):
        u=q*tau
        z=state[6*m:]
        y=cos(u/2)**2
        success=(1-y)**6*(1+.75*y+21*y*y/16)
        assert abs(inner(z,z)-success)<3e-12
        assert abs(inner(z[n:],z[n:])-success*p)<3e-12
        if q==25:
            expected=[exp(-1j*u*(n-1))*v*(-1j if i<n else 1) for i,v in enumerate(read)]
            assert max(abs(v-w) for v,w in zip(expected,z))<3e-12
        if q==50:
            assert abs(inner(data,state[:m])-(2*p-1))<3e-12
            break
        term=state[:]
        for i in range(1,17):
            term=[(-1j*tau/i)*v for v in K(term)]
            state=[v+w for v,w in zip(state,term)]
        state=[v*exp(-1j*tau*shift0) for v in state]
    return p

for n in [3,9]:
    for j in (1,n-1):
        answer=[simulate(n,j,b) for b in (0,1,2,None)]
        print("n, j =",n,j,"minus probabilities",*(f"{max(0,p):.3f}" for p in answer))
print("816 direct block-evolution snapshots checked. PASS")
