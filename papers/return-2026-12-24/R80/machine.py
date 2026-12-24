"""One static machine on the three-excitation sector, no time-dependent controls."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'Device'))
from check import (kron,keys,score,apparatus,operators,rot,psi,dag,tr,tags,
                   N,N2,pi,ket,np,close,sqrt,product)
from scipy.linalg import null_space
from scipy.sparse import bmat,csr_matrix,identity,kron as skron
from scipy.sparse.linalg import expm_multiply
from math import acos
if not __debug__:
    raise RuntimeError('Enable assertions')

# Coordinate order is the three-excitation sector of S1,R,S2,A1,B,A2, then notebooks,
# the question and its binary answer. All registers after the sector are degenerate.
words=[w for w in product(range(2),repeat=6) if sum(w)==3]
def number(w):
    return sum(v*2**i for i,v in enumerate(w[::-1]))

def extend(blocks,charges):
    # Column for the blank register is fixed. Complete each sector separately.
    d=len(charges)
    r=len(blocks)
    U=np.zeros((d*r,d*r),complex)
    for v in sorted(set(charges)):
        ix=[i for i,n in enumerate(charges) if n==v]
        pos=[r*i+j for i in ix for j in range(r)]
        blank=[i*r for i in ix]
        extra=[i for i in pos if i not in blank]
        cols=np.stack(blocks,axis=1).reshape(d*r,d)[np.ix_(pos,ix)]
        U[np.ix_(pos,blank)]=cols
        U[np.ix_(pos,extra)]=null_space(dag(cols))
    close(dag(U)@U,np.eye(d*r))
    close(U[:,::r],np.stack(blocks,axis=1).reshape(d*r,d))
    return U

def write(angle):
    # U on two specified qubits and a record, in that order.
    K=operators(angle,sqrt(3/32))
    return extend([K[k] for k in keys],np.diag(N2))

def analyze(L):
    eigen,Q=np.linalg.eigh(L)
    parts=[(Q*np.sqrt(np.clip((1+f*eigen)/2,0,1)))@dag(Q) for f in [1,-1]]
    return extend(parts,np.diag(N))

def place(U,bits,radix):
    # Dense operator on a subset of the six bits and one register, lifted to all sector words
    L=np.zeros((len(words)*radix,)*2,complex)
    for i,a in enumerate(words):
        for j,b in enumerate(words):
            if any(a[k]!=b[k] for k in range(6) if k not in bits):
                continue
            x,y=[number([w[k] for k in bits]) for w in (a,b)]
            def S(k):
                return slice(radix*k,radix*(k+1))
            L[S(i),S(j)]=U[S(x),S(y)]
    close(dag(L)@L,np.eye(len(L)))
    return L

Id=np.eye
def gates():
    for i in range(3):
        yield skron(place(rot,[i,i+3],1),identity(192),format="csr")
    yield skron(place(write(pi/6),[0,1],4),identity(48),format="csr")
    yield identity(3840,format='csr')
    second=place(write(pi/4),[2,1],4)
    def swap_regs(M,a,b):
        perm=[0,2,1,3,5,4]
        return M.reshape(20,a,b,20,a,b).transpose(perm).reshape(M.shape)
    yield skron(swap_regs(kron(second,Id(4)),4,4),identity(12),format="csr")
    F=np.exp(2j*pi*np.outer(np.arange(6),np.arange(6))/6)/sqrt(6)
    yield skron(identity(320),kron(F,Id(2)),format="csr")
    M=np.zeros((240,240),complex)
    for c,L in enumerate([L for i in (0,2) for L in tags(i)]):
        ix=[12*i+2*c+j for i in range(20) for j in range(2)]
        M[np.ix_(ix,ix)]=place(analyze(L),[3,4,5],2)
    perm=np.arange(3840).reshape(20,12,16).transpose(0,2,1).ravel()
    yield skron(M,identity(16),format="csr")[perm][:,perm]

def check():
    G=list(gates())
    assert len(G)==8
    rows=[[None]*9 for i in range(9)]
    for i,U in enumerate(G):
        assert np.max(np.abs((U.getH()@U-identity(3840)).data),initial=0)<1.e-12
        rows[i+1][i]=sqrt((8-i)*(i+1))*U
        rows[i][i+1]=rows[i+1][i].getH()
    # Bare energy is 3 times identity and contributes only a common phase.
    H=bmat(rows,format='csr')
    assert H.shape==(34560,34560)
    start=np.zeros(34560,complex)
    start[192*words.index((0,0,0,1,1,1))]=1
    out=expm_multiply(-1j*H,start,start=0,stop=pi,num=9,traceA=0)
    print('Eight fixed bonds. Dimension',len(start),'on the three-excitation sector including the clock.')
    tables=apparatus()
    direct=np.zeros((4,4,6,2))
    for (a,b),E in tables.items():
        sig=psi.T@E.T@psi.conj()
        for c,L in enumerate([L for i in (0,2) for L in tags(i)]):
            for j,f in enumerate([1,-1]):
                direct[keys.index(a),keys.index(b),c,j]=tr(sig@(Id(8)+f*L))/12
    close(direct.sum(),1)
    for i,state in enumerate(out):
        t=pi*i/8
        ready=np.sin(t)**16
        law=(abs(state.reshape(9,20,4,4,6,2)[8])**2).sum(axis=0)
        close(law,ready*direct)
        close(np.vdot(state,state),1)
        if i==4:
            full=law
        print('time/pi %.3f ready %.9f'%(t/pi,law.sum()))
    close(out[-1],start)
    close(full.sum(axis=(0,1,3)),np.ones(6)/6)
    close(full.sum(axis=(0,1)),np.ones((6,2))/12)
    def avg(c,fun):
        return sum(6*(full[a,b,c,0]-full[a,b,c,1])*fun(keys[a],keys[b])
                   for a,b in product(range(4),repeat=2))
    six=[avg(c,lambda a,b:score((a,b)[c//3])[c%3]) for c in range(6)]
    trace=avg(0,lambda a,b:b[0])
    close(six,[sqrt(3/32)]*6)
    close(trace,sqrt(3/32)/4)
    print('All 192 joint probabilities matched at nine times, including readiness.')
    print('At transfer, minimum %.12f and H %.12f.'%(min(six),trace))
    print('Scoring unfinished as zero, q >= .30 for |gamma*dt| <= %.10f near peak.'%
        acos((.30/sqrt(3/32))**(1/16)))
    print('Full return to the launch state at pi/gamma, up to global phase.')

if __name__=='__main__':
    check()
