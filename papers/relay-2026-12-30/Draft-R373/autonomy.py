"""R373. Finite energy meter. Python and NumPy, no files or external data."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from math import cos,sin,sqrt,pi,log,ceil
from itertools import combinations
import numpy as np

def check(a,b):
    assert np.max(abs(a-b))<2e-11

def evolution(A):
    x,V=np.linalg.eigh(A)
    return lambda t:(V*np.exp(-1j*t*x))@V.conj().T

def f(x,t,g=1.):
    q=np.sqrt(2*g*g+x*x/4)
    return (np.exp(-.5j*x*t)*(np.cos(q*t)+.5j*x*np.sin(q*t)/q)-1)/2

def compressed(D,t):
    x,V=np.linalg.eigh(D)
    return (V*f(x,t))@V.conj().T

def meter(L,D):
    d=len(L)
    assert len(D)==d
    M=2*(max(L)-min(L))+1
    # joint data labels i and signed modular meter j
    tag=np.zeros((d*M,d*M))
    for i,E in enumerate(L):
        for j in range(M):
            tag[i*M+(j+E)%M,i*M+j]=1
    return tag,np.kron(D,np.eye(M)),M

def path(gates,weights):
    d=len(gates[0])
    L=len(gates)+1
    C=np.zeros((L,d,L,d),complex)
    for i,(G,w) in enumerate(zip(gates,weights)):
        C[i+1,:,i,:]=w*G
        C[i,:,i+1,:]=w*G.conj().T
    return C.reshape(L*d,L*d)

def buckets(M,L,weights):
    out={-1:0.,0:0.,1:0.}
    for j,i in np.ndindex(M.shape):
        z=abs(M[j,i])**2*weights[i]
        if z>1e-15:
            out[L[j]-L[i]]+=z
    return np.array(list(out.values()))

def actual(V,c,d,m,weights,first):
    # probabilities on minus, same, plus. All other clock positions fail.
    outputs=V.reshape(c,d,m,c,d,m)[first:,:,:,0,:,0]
    vals=np.einsum('cjmi,i->m',abs(outputs)**2,weights)
    return vals[[-1,0,1]]

def transfer(E,Hb,D):
    tag,G,m=meter(E,D)
    w=np.full(4,.25)
    I=np.eye(len(G))
    gates=[tag.T,G,tag,I,I]
    weights=[sqrt(j*(6-j)) for j in range(1,6)]
    V=path(gates,weights)
    assert norm(V)<5+1e-10
    U=evolution(V+np.kron(np.eye(6),np.kron(Hb,np.eye(m))))
    p=buckets(D,E,w)
    for t in (0.,.12,.62,1.,pi/2,pi,3.7):
        y=sin(t)**2
        success=10*y**3*(1-y)**2+5*y**4*(1-y)+y**5
        check(actual(U(t),6,4,m,w,3),success*p)
    C=path([np.eye(1)]*5,weights)
    T=evolution(C)
    P=np.diag([0,0,0,1,1,1])
    for offset in (.0,.127,.461):
        twirl=sum(T(t).conj().T@P@T(t) for t in offset+np.arange(6)*pi/6)/6
        check(twirl,np.eye(6)/2)
    # Nonselective coarse failures, no data reset before retry.
    failure=np.kron(np.eye(6)-P,np.eye(len(G)))
    rho=np.zeros(V.shape,complex)
    for i in range(4):rho[i*m,i*m]=w[i]
    visits=[U(.127+j*pi/6) for j in range(6)]
    for k in range(1,11):
        rho=sum(A@rho@A.conj().T for A in visits)/6
        done=rho.reshape(6,4,m,6,4,m)
        vals=np.einsum('cjmcjm->m',done[3:,:,:,3:,:,:]).real
        check(vals[[-1,0,1]],p*2.**(-k))
        rho=failure@rho@failure
        check(np.trace(rho),2.**(-k))
    print('Gate model: 72 levels. Conditional (-,0,+)',p)
    print('Six offset phases, 10 coarse attempts. Remaining mass %.10f'%np.trace(rho).real)

def norm(a):
    return np.linalg.norm(a,2)

def load(E,Hb,D):
    d=len(E)
    tag,B,m=meter(E,D)
    C=path([tag.T,tag],[1.,1.])
    K=C+np.kron(np.diag([0.,1.,0.]),B)
    base=np.kron(np.eye(3),np.kron(Hb,np.eye(m)))
    check(K@base,base@K)
    assert norm(K)<2+1e-10
    U=evolution(K+base)
    for t in (.1,1.,1.5,1.7,1.9,2.7,pi):
        M=compressed(D,t)
        w=np.ones(d)/d
        p=actual(U(t),3,d,m,w,2)
        check(p,buckets(M,E,w))
        if t==1.7:
            print('  tracial, t=1.7, (-,0,+,incomplete)', np.r_[p,1-p.sum()].round(7))
            wt=np.array([3.,3.,1.,1.])/8
            y=actual(U(t),3,d,m,wt,2)
            check(y,buckets(M,E,wt))
            check(y[2],3*y[0])
            print('  cold target, t=1.7, (-,0,+,incomplete)', np.r_[y,1-y.sum()].round(7))
    check(D@D,np.eye(d))
    comm=np.diag(E)@D-D@np.diag(E)
    k2=np.vdot(comm,comm).real/d
    for offset in (0.,.02,.397,2.342):
        vals=np.mean([actual(U(t),3,d,m,w,2) for t in offset+2*pi*np.arange(5)/5],axis=0)
        check(sum(vals),7/18)
        check(vals[0]+vals[2],5*k2/72)
    check(actual(U(pi),3,d,m,w,2),[0.,4/9,0.])
    print('  five offset phases: done %.9f, raw jump %.9f. At pi: done 4/9, no jump.'%
          (sum(vals),vals[0]+vals[2]))
    return U

def band(D,E):
    L=np.diag(E)
    diff=L@D-D@L
    k2=np.vdot(diff,diff).real/len(L)
    lo,hi=1.5,1.9
    omega=1.5
    lower=cos(hi/2)*(sin(omega*lo)-omega*lo*cos(omega*lo))/(2*omega**3)
    lower=lower**2*k2
    top=hi**6*k2/36
    vals=[]
    for t in np.linspace(lo,hi,41):
        A=compressed(D,t)
        M=L@A-A@L
        raw=np.vdot(M,M).real/len(L)
        assert lower-1e-12<=raw<=t**6*k2/36+1e-12
        vals.append(raw)
    print('  commutator squared %.5f, band bound [%.8f,%.8f], 41 values [%.8f,%.8f]'%
          (k2,lower,top,min(vals),max(vals)))
    return lower

def chain():
    # Two hard-core particles on five sites. A single hidden battery bit.
    states=[(s,a) for s in combinations(range(5),2) for a in range(2)]
    E=np.array([sum(s)-int(1 in s and 2 in s) for s,a in states])
    bare=np.array([sum(s) for s,a in states])
    total=E+np.array([a for s,a in states])
    D=np.zeros((len(E),len(E)))
    for j in (2,3,4):
        # Moving 0 to 1 is free beside occupied 2, and costs one elsewhere.
        for a in range(2):
            b=a-int(j!=2)
            if b<0:continue
            i=states.index(((0,j),a))
            l=states.index(((1,j),b))
            D[i,l]=D[l,i]=1
    check(np.diag(total)@D,D@np.diag(total))
    check(norm(D),1)
    print('Five-site k=2: 20 data levels, signed meter',2*(max(E)-min(E))+1)
    for name,L,expect in [('full',E,.2),('bare',bare,.4)]:
        C=np.diag(L)@D-D@np.diag(L)
        check(np.vdot(C,C)/len(E),expect)
        print(name)
        band(D,L)

if __name__=='__main__':
    E=np.array([0,0,1,1])
    total=E+np.array([0,1,0,1])
    Hb=np.diag(total)
    swap=np.eye(4)[[0,2,1,3]]
    check(swap@Hb,Hb@swap)
    transfer(E,Hb,swap)
    for name,D in [('resonant swap',swap),('joint phase',np.diag([1,-1,-1,1]))]:
        print('Static center:',name)
        load(E,Hb,D)
        b=band(D,E)
        if b:
            print('  99% chance of at least one jump within',ceil(log(.01)/log(1-b)),'independent launches')
    print('Swap, total energy tag:')
    band(swap,total)
    chain()
    print('All dense clock, retry, spectral formula and finite bounds passed.')
