"""One register with n+1 labels, no intermediate records. Python 3.11 and NumPy."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Inside-R349'))
from room import make
from port import np, close
from math import sqrt,comb
from fractions import Fraction as Fr

def counter(t,n,parity):
    # At a given parity, pairs (j,j-1) never overlap. Unknown p never enters.
    R=np.eye(n+1)
    for j in range(1,t+1):
        if j%2!=parity: continue
        u=(-1)**j*sqrt((t-j)/t)
        v=sqrt(j/t)
        R[j,j],R[j,j-1],R[j-1,j],R[j-1,j-1]=u,v,-v,u
    close(R.T@R,np.eye(n+1),2e-14)
    return R

def combine(state,t,e):
    n=state.shape[1]-1
    result=state@counter(t,n,1).T
    result[e]=state[e]@counter(t,n,0).T
    return result

def binom(t,k,x):
    return comb(t,k)*x**k*(1-x)**(t-k)

def check(state,t,e,p):
    n=state.shape[1]-1
    actual=np.sum(abs(state)**2,axis=0)
    wanted=[binom(t,j,1-p) for j in range(t+1)]+[0.]*(n-t)
    close(actual,wanted,1.e-10)
    close(abs(state[e])**2,[w if j%2==0 else 0 for j,w in enumerate(wanted)],1.e-10)

def generic(W,n):
    e=0
    close(W.conj().T@W,np.eye(len(W)))
    x=np.zeros((len(W),n+1),complex)
    x[e,0]=1.
    for t in range(1,n+1):
        x=combine((W if t%2 else W.conj().T)@x,t,e)
        check(x,t,e,abs(W[e,e])**2)

def wave(triangle,n=16):
    # Physical forward steps only. No inverse supplied to this simulation.
    U=make(triangle)
    x=np.zeros((10,n+1),complex)
    e=4
    x[e,0]=1.
    time=0
    p=Fr(729 if triangle else 81,1024)
    for t in range(1,n+1):
        waits=(2,3,2) if t%2 else (4,3,4)
        for h,bond in zip(waits,(5,6,None) if t%2 else (6,5,None)):
            for _ in range(h):
                x=U@x
                time+=1
            if bond is not None:x[bond]*=-1
        x=combine(x,t,e)
        check(x,t,e,float(p))
    assert time==144 and n==16
    pr=sum(binom(n,k,p) for k in range(6,17))
    close(np.sum(abs(x[:,:11])**2),float(pr),1.e-11)
    print('Triangle' if triangle else 'Star','conditional error %.9f, ready %.9f'%(float(1-pr if triangle else pr),sum(abs(x[e])**2)))

def dephased(p):
    c,s=sqrt(p),sqrt(1-p)
    W=np.array([[c,s],[s,-c]])
    z=np.zeros((2,3))
    z[0,0]=1
    x=combine(W@z,1,0)
    y=combine(W@x,2,0)
    check(y,2,0,p)
    after=0
    for i in range(3):
        part=x.copy()
        part[:,np.arange(3)!=i]=0
        after+=abs(combine(W@part,2,0))**2
    close(after.sum(),1)
    close(abs(after[1,0]),p*(1-p))
    return after[1,0]

def lower(n,eps):
    x=[min(Fr(49,50),max(Fr(1,50),Fr(j,n))) for j in range(n+1)]
    best=sum(binom(n,j,x[j]) for j in range(n+1))-(n+1)*eps
    for m in range(2,min(n+1,24)+1):
        grid=[Fr(1,50)+Fr(48*i,50*(m-1)) for i in range(m)]
        best=max(best,sum(max(binom(n,j,y) for y in grid) for j in range(n+1))-m*eps)
    return (best.numerator+best.denominator-1)//best.denominator

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    rng=np.random.default_rng(34917)
    for d in range(1,13):
        for _ in range(5):
            W=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            generic(W,32)
    for p in (0,.02,.5,.91,1.):
        generic(np.array([[sqrt(p),sqrt(1-p)],[sqrt(1-p),-sqrt(p)]]),32)
        dephased(p)
    print('65 unitaries. Counter probabilities and parity checked at all 32 stages.')
    print('One launch, 16 comparisons, 144 forward ticks on each wiring. Counter dimension 17.')
    wave(False)
    wave(True)
    print('Dephasing after step one, p = 1/2. Probability of inconsistent parity at two:',round(dephased(.5),6))
    for n in (16,64,144):
        print('n =',n,'TV error 0.01 on [0.02,0.98], necessary register dimension at least',lower(n,Fr(1,100)))
