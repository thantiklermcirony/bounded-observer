"""Replacement error after each logical CNOT of Observe section 3.
Noiseless singles, selection, flags, classical logic and storage. No rerouting.
"""
import numpy as np
from fractions import Fraction as F
from math import comb, degrees, asin, sqrt

def source():
    # Blocks scaled as in Observe, presented in order (left label, XOR).
    M = np.zeros((16,16),dtype=int)
    for d,(a,b) in enumerate(((0,0),(0,1),(0,2),(1,2))):
        v = np.array([-1,1,1,0])
        if d==0:
            block = 8*np.outer(v,v)-np.diag([16,16,16,24])
        else:
            block = 8*np.eye(4,dtype=int)
            block[[a,b]] = block[[b,a]]
        M[d::4,d::4] = block
    assert np.trace(M)==0
    return M

def replace(M,j):
    # Return four times pair replacement on (left_j, XOR_j).
    mask = 10 if j==0 else 5
    return np.array([[sum(M[a^v,b^v] for v in [0,mask,mask//5,4*(mask//5)]) if (a^b)&mask==0 else 0 for b in range(16)] for a in range(16)])

def read(M,mask):
    # Six times signed trace, optionally after replacement at last gate, scaled by 4.
    tot = 0
    for d,(a,b) in enumerate(((0,0),(0,1),(0,2),(1,2))):
        B=M[d::4,d::4]
        if d==0:
            v=np.array([-1,1,1,0])
            L=4*np.outer(v,v)-6*np.eye(4,dtype=int)
        else:
            v=np.eye(4,dtype=int)[a]-np.eye(4,dtype=int)[b]
            L=6*(np.eye(4,dtype=int)-np.outer(v,v))
        if mask and d in (0,3):
            tot += np.trace(B)*np.trace(L)
        else:
            tot += 4*np.trace(B@L)
    return int(tot)

M=source()
co=[]
for mask in range(8):
    A=M
    if mask&1:A=replace(A,0)
    if mask&2:A=replace(A,1)
    co.append(F(read(A,mask&4),24*4**((mask&1)+bool(mask&2))))
print("Balanced signed reads by replacement mask XOR1, XOR2, conditional",*(str(x) for x in co))
assert co[0]==160
def balanced(v):
    return sum(c*(1-v)**i.bit_count()*v**(3-i.bit_count()) for i,c in enumerate(co))
d=np.polynomial.Polynomial([F(0),F(1)])
print("Balanced signed trace polynomial in v", *(str(x) for x in balanced(d).coef))
def col(v):
    return v**2 * (F(3,8)+balanced(v)/256)
def pairs(v):
    return F(3,4)*v**2
def threshold(g):
    lo,hi=0.,1.
    for _ in range(70):
        mid=(lo+hi)/2
        if g(mid)<0:lo=mid
        else:hi=mid
    return 1-hi
def tail(p,k=3,N=6):
    return sum(comb(N,i)*p**i*(1-p)**(N-i) for i in range(k,N+1))
print("Joint fraction of full ideal advantage",*(str(x) for x in col(d).coef))
for pair in [lambda v:pairs(v)-9/16,lambda v:col(v)-9/16,lambda v:col(v)-pairs(v)]:
    print("Replacement probability at crossing, %",round(100*threshold(pair),6))
q=.084
print("Per-label replacement limit", 1-sqrt(3)/2, "actual label mismatch",.75*(1-sqrt(3)/2))
qexact = 1-threshold(lambda q:tail(q)-.01)
print("Exact FP ceiling",qexact,"phase deg",degrees(.5*asin(sqrt(2*qexact))))
print("Conservative q=.084",tail(q),"phase deg",degrees(.5*asin(sqrt(2*q))))
print("Assumed Bernoulli FN", 1-tail(.75*(1-q)))
print("Bound from zero of six at 99%",1-.01**(1/6))
print("All zero runs to certify q=.084 at 99%",next(i for i in range(300) if (1-q)**i<=.01))

# Derive phase-error rates by averaging the explicit 4x4 walk on ring momenta.
X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]])
I = np.eye(2)
H = np.array([[1,1],[1,-1]])/sqrt(2)
def step(x,y,d):
    u = np.cos(x)*I + 1j*np.sin(x)*X
    v = np.cos(y)*I + 1j*np.sin(y)*Y
    h = np.kron(H,I)
    return h@np.block([[0*I,u@v],[v@u,0*I]])@h@np.diag([1,1,d,d])
rng = np.random.default_rng(577)
for _ in range(200):
    y1,y2,phi = rng.uniform(-np.pi,np.pi,3)
    d = np.exp(1j*phi)
    L = sum(step(x,y2,d)@step(x,y1,d) for x in [0,2*np.pi/3,-2*np.pi/3])/3
    k = np.sin(phi/2)**2
    site = np.linalg.norm(L[:,:2])**2/2
    launch = abs(np.trace(L[:2,:2])/2)**2
    assert abs(site-(.5*np.sin(y1+y2)**2-k*np.sin(y1)*np.sin(y2)*np.cos(y1+y2)))<1e-12
    assert abs(launch-k*np.sin(y1)**2*np.sin(y2)**2)<1e-12
print("Two-phase site and launch rates matched in 200 tests")
z=(1+sqrt(1-2*q))/2
site=q+.75*z*(2*z-1)
launch=.75*z*z
print("Alternative at phase offset setting q=.084, site and launch",site,launch)
print("Phase-only false negatives",1-tail(site),1-tail(launch))
print("Matched 6+6 contrast >=5, FP ceiling and ideal success",13/4096,tail(.75,5))
assert tail(.75,5)==2187/4096
