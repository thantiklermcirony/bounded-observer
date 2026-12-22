"""Blind pair comparison on a register plus a deliberately ambiguous code."""
from sites import *
from math import log,pi,ceil
from itertools import combinations
from scipy.linalg import svd

def split(psi,L):
    n=psi.size.bit_length()-1
    R=[i for i in range(n) if i not in L]
    return psi.reshape((2,)*n).transpose(list(L)+R).reshape(2**len(L),-1)
def reorder(M,L):
    n=M.size.bit_length()-1
    R=[i for i in range(n) if i not in L]
    return M.reshape((2,)*n).transpose(np.argsort(list(L)+R)).flatten()
def dm(psi,L):
    M=split(psi,L)
    return M@M.conj().T
def shift(psi,L,t):
    p,U=np.linalg.eigh(dm(psi,L))
    assert p.min()>1e-13
    return (U*np.exp(1j*t*np.log(p)))@U.conj().T
def put(psi,L,V):
    return reorder(V@split(psi,L),L)
def diff(x,y):
    return float(norm(x-y))
def edges(x,y):
    n=x.size.bit_length()-1
    return [(i,j) for i,j in combinations(range(n),2)
            if diff(dm(x,[i,j]),dm(y,[i,j]))>1e-9]
def echo(x,L,U,i,allaxes=True):
    y=put(x,L,U)
    ps=pauli if allaxes else [X]
    n=x.size.bit_length()-1
    return sum(diff(field(P,i,n)@y,put(field(P,i,n)@x,L,U))**2 for P in ps)/(4*len(ps))
def bitwords():
    # Left-to-right bit order 01,02,03,12,13,23
    for x in range(8):
        a,b,c=x%2,(x//2)%2,x//4
        yield (a,b,c,a^b,a^c,b^c)
def mark(t):
    p=np.array([2.**x for x in range(8)])/255.
    a=np.zeros((2,)*6,complex)
    for w,v in zip(bitwords(),p): a[w]=v**(.5+1j*t)
    return a.flatten()

def support(x,L):
    p,U=np.linalg.eigh(dm(x,L))
    H=-(U*np.log(p))@U.conj().T
    ans=[]
    for bits in product([0,1],repeat=3):
        P=kron([Z if b else I for b in bits])
        c=pair(P,H)*2/log(2)
        if sum(bits)>0 and abs(c)>1e-7:
            assert abs(c-round(c))<1e-7
            ans.append(str(round(c))+'*'+''.join(str(L[i]+1) for i,b in enumerate(bits) if b))
    return ', '.join(ans)

if __name__=='__main__':
    rng=np.random.default_rng(484943)
    z=0
    for n in (2,3,4):
        for _ in range(32):
            psi=rng.normal(size=4**n)+1j*rng.normal(size=4**n)
            psi=psi/norm(psi)
            L=sorted(rng.choice(2*n,n,replace=False))
            t=.31
            U=shift(psi,L,t)
            y=put(psi,L,U)
            assert edges(psi,y)==[(i,j) for i,j in combinations(range(2*n),2) if (i in L)!=(j in L)]
            p=eigvalsh(dm(psi,L))
            phases=np.exp(1j*t*np.log(p))
            gap=min(abs(a-b)**2 for a,b in combinations(phases,2))
            for i in range(2*n):
                q=echo(psi,L,U,i)
                assert (q>=gap/6-1e-11 if i in L else q<1e-24)
            z+=1
    print(z,'random splits. Every cross pair changed. Every site met its echo bound.')
    x=mark(0)
    h=pi/(4*log(2))
    ts=[h*k for k in range(16)]+[-.231,1.052]
    answers=[]
    for L in combinations(range(6),3):
        if np.linalg.matrix_rank(split(x,L))!=8:continue
        answers.append(L)
        for t in ts:
            y=mark(t)
            assert not edges(x,y)
            assert diff(put(x,L,shift(x,L,t)),y)<1e-11
        U=shift(x,L,h)
        q=[echo(x,L,U,i) for i in range(6)]
        assert all(q[i]>=(2-np.sqrt(2))/6-1e-10 if i in L else q[i]<1e-24 for i in range(6))
        print(''.join(str(i+1) for i in L),'  '.join('%.5f'%v for v in q),'  log terms:',support(x,L))
    assert len(answers)==12
    print('6 unordered splits. Same history at',len(ts),'tested times. No pair response.')
    # An independent spectral check of the packets and their ranks.
    F=np.array([mark(h*k)*np.exp(1j*h*k*np.log(255)) for k in range(8)])
    packets=np.fft.fft(F,axis=0)/8
    for i,vec in enumerate(packets):
        assert abs(norm(vec)**2-2.**i/255)<1e-11
        assert all(np.linalg.matrix_rank(split(vec,L),tol=1e-10)==1 for L in answers)
    print('All eight packets are rank one on each of the 12 oriented cuts.')
    print('Worst-case ideal repetitions at 1% family error:',ceil(log(.01/3)/log(1-(2-np.sqrt(2))/6)))
