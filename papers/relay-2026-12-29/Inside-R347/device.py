"""R347. Fixed-number rail simulation and logical checks."""
from itertools import combinations, product
from math import sqrt, pi, ceil, log
import numpy as np
from functools import reduce
if not __debug__: raise RuntimeError('Assertions required.')
def check(a,b,tol=1e-10):assert np.max(abs(np.asarray(a)-b))<tol,(np.max(abs(np.asarray(a)-b)),tol)
def kron(*v):return reduce(np.kron,v)
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
H=(X+Z)/sqrt(2)
R=(I-1j*X)/sqrt(2)
check(R.conj().T@Z@R,Y)
def density(v):return v@v.conj().T
def traceval(r,m):return np.trace(r@m).real
def place(op,k,n=4):return kron(*(op if k==i else I for i in range(n)))
def cnot(c,t):return place((I+Z)/2,c)+place((I-Z)/2,c)@place(X,t)
def trace_env(v):return density(v.reshape(16,-1))
S1=kron(Y,Z,Y,I)
S2=kron(I,Y,Z,Y)
def score(r):return [traceval(r,S1),traceval(r,S2)]
strings=[sum(1<<j for j in c) for c in combinations(range(12),5)]
index={x:i for i,x in enumerate(strings)}
def encoded(bits):return sum(1<<(2*j+b) for j,b in enumerate(bits))
words=list(product((0,1),repeat=5))
code=np.array([index[encoded(bits)] for bits in words])
assert len(set(code))==32
def pulse(psi,i,j,t,delta):
    b1,b2=1<<i,1<<j
    paired=np.array([n for n,x in enumerate(strings) if x&b1 and x&b2])
    L=np.array([n for n,x in enumerate(strings) if x&b1 and not x&b2])
    M=np.array([index[strings[n]^b1^b2] for n in L])
    c,s=np.cos(t),-1j*np.sin(t)
    psi[L],psi[M]=c*psi[L]+s*psi[M],s*psi[L]+c*psi[M]
    psi[paired]*=np.exp(-1j*t*delta)
def rotate(v,delta):
    for i,j in ((0,5),(1,0),(2,1),(3,2),(5,3)):
        for b in (0,1):pulse(v,2*i+b,2*j+b,pi/2,delta)
def fixed(v,delta,err=0.):
    pulse(v,1,9,pi*(1+err),delta)
    pulse(v,8,9,pi/4,delta)
    rotate(v,delta)
def input_state(delta):
    v=np.zeros((len(strings),2),complex)
    v[code[:2]]=I/sqrt(2)
    for p in range(4):pulse(v,2*p,2*p+1,pi/4,delta)
    return v
def observe(v,delta,locations):
    y=v.copy()
    for p in locations[::2]:pulse(y,2*p,2*p+1,pi/4,delta)
    a=np.array([(-1)**sum(bits[i] for i in locations) for bits in words])
    probability=(abs(y[code])**2).sum(axis=1)
    check(probability.sum(),1)
    return probability@a
def audit():
    print('12 physical sites,',len(strings),'occupation strings at N=5, 32 encoded states.')
    for delta in (1.,-1.,3.,-3.):
        m=np.zeros((len(strings),32),complex)
        m[code]=np.eye(32)
        for n in range(1,17):
            fixed(m,delta)
            check(m[code].conj().T@m[code],np.eye(32))
            if n==4:first=m[code].copy()
        check(m[code],np.eye(32))
        v=input_state(delta)
        start=v[code].copy()
        for n in range(1,17):
            fixed(v,delta)
            if n%8==4:
                check([observe(v,delta,(0,1,2)),observe(v,delta,(1,2,3))],[1,1])
                r=trace_env(v[code])
                check(score(r),[1,1])
                check(r,(np.eye(16)+S1)@(np.eye(16)+S2)/16)
                if n==4:check(v[code],first@start)
        check(v[code],start)
    print('Delta = +/-1 and +/-3. Full 16-step return. Both native readouts at steps 4 and 12 equal +1.')
    phase=np.diag([1.,1j])
    decode=place(H,2)@cnot(3,2)@cnot(0,1)@place(H,0)@place(H,3)@kron(*([phase]*4))
    bell=np.array([1,0,0,1])/sqrt(2)
    check(decode@r@decode.conj().T,kron(I/2,np.outer(bell,bell),I/2))
    print('Local decoding gives a pure Bell pair and two maximally mixed outer probes.')
    for n in (8,16):
        hand=np.eye(n,dtype=complex)
        for t in range(2*n):
            check(abs(hand[:,0])**2,np.eye(n)[:,t%n])
            for j in reversed(range(n-1)):
                hand[[j,j+1]]=-1j*hand[[j+1,j]]
    print('One particle marks the selected steps on an eight-position cycle.')
if __name__=="__main__":audit()
def dependence():
    print('Delta, Y1, Y1 Z2 Y3, Y2 Z3 Y4, ideal filter probability')
    for j in range(-32,33):
        delta=j/16
        v=input_state(delta)
        for _ in range(4):fixed(v,delta)
        r=trace_env(v[code])
        m=traceval(r,place(Y,0))
        check(m,np.cos(pi*delta/2)**2)
        y,z=score(r)
        check([y,z],[(1-m)**3]*2)
        check([observe(v,delta,(0,1,2)),observe(v,delta,(1,2,3))],[y,z])
        p=(1-sqrt(max(0.,min(m,1.))))**4
        if 0<=j<=16 and j in (0,4,8,10,11,12,14,16):
            print('%6.4f %.8f %.8f %.8f %.8f'%(delta,m,y,z,p))
        if j%32:
            alpha=np.exp(-1j*pi*delta)
            # Columns are the two outgoing probe states at a definite clock site.
            M=np.array([[1,1],[1j,1j*alpha]])/sqrt(2)
            F=sqrt(1-abs(np.cos(pi*delta/2)))*np.linalg.inv(M)
            check(np.linalg.norm(F,ord=2),1)
            F4=kron(F,F,F,F)
            re=F4@r@F4.conj().T
            check(np.trace(re),p)
            # F removes the phases in W and makes a copy of each clock Z label.
            # The clock then undergoes B=R Z. Test entanglement directly.
            ev=np.linalg.eigvalsh(re.reshape(4,4,4,4).transpose(0,3,2,1).reshape(16,16))
            check(sum(abs(ev)),2*p)
    print('65 strengths, all occupation readouts and the cubic relation matched.')
    print('62 nondegenerate local filters passed, including probability and partial transpose.')
    print('Fractional contact timing error, leakage, Y1, score sum, cubic residual sum')
    for eps in (0,.01,.025,.05,.10,.20):
        v=input_state(1.)
        for _ in range(4):fixed(v,1.,eps)
        # Score a trial outside the code as zero. No conditioning.
        r=trace_env(v[code])
        pr=np.trace(r).real
        m=traceval(r,place(Y,0))
        s=sum(score(r))
        if eps>.02:assert abs(s-2*(1-m)**3)>1e-5
        print('%5.3f %.8f %.8f %.8f %+.8f'%(eps,max(0.,1-pr),m,s,s-2*(1-m)**3))
    print('Product null, one-sided type I 0.01, ideal true score sum 2.')
    for threshold in (1.5,1.8):
        n=ceil(4*log(100)/(threshold-1)**2)
        print('Threshold %.1f. %d trials per setting for false positive bound.'%(threshold,n))
if __name__=="__main__":dependence()
