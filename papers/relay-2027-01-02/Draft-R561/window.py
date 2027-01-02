"""Finite window predictions for a saved set of five unitaries. No Monte Carlo."""
from carried import np, wave, five
from coherent import walk
def dag(x):return x.conj().swapaxes(-1,-2)
from pathlib import Path
import argparse

def widths(U):
    if U.ndim!=3 or U.shape[0]!=5 or U.shape[1]!=U.shape[2] or U.shape[1]<2:
        raise ValueError("Expected an array of shape (5,q,q), q >= 2")
    q=U.shape[1]
    if not np.allclose(dag(U)@U,np.eye(q),atol=1e-10,rtol=1e-10):
        raise ValueError("Nonunitary links at requested tolerance")
    Q=np.stack([np.kron(x,x.conj()) for x in U])
    # Avoid subtracting two nearly equal matrices in I - XX*.
    X=Q.mean(0)
    W=((Q-X)@dag(Q-X)).mean(0)
    # A basis for the orthogonal complement of the identity.
    B=np.linalg.qr(np.eye(q).reshape(-1,1),mode='complete')[0][:,1:]
    return np.linalg.eigvalsh(dag(B)@W@B),Q

def average(w,N,phase):
    if N<1:raise ValueError("N must be positive")
    w=np.clip(w,0,1)
    a=np.sin(phase/2)**2
    # gamma folded into [0,pi/2], avoiding arccos near an endpoint
    gamma=np.arcsin(np.clip(2*np.sqrt(a*(1-w)*(np.cos(phase/2)**2+a*w)),0,1))
    h=np.cos(phase/2)**2+a*w
    mix=np.divide(w,h,out=np.zeros_like(w),where=(h>0))
    return mix*(1-np.cos((N+1)*gamma)*np.sinc(N*gamma/np.pi)/np.sinc(gamma/np.pi))/2

def summary(U,N):
    w,Q=widths(U)
    distance=np.minimum(w,1-w)
    if distance.min()<1e-12:
        raise ValueError("Near endpoint or additional invariant mode. Inspect widths at higher precision.")
    bound=1/(4*N*np.sqrt(w*(1-w)).min())
    out=average(w,N,np.pi)
    assert max(abs(out-.5))<=bound+1e-10
    return w.min(),w.max(),out.mean(),bound,average(w,N,np.pi/2).mean()
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--links',type=Path,help='complex NPY, shape 5 by q by q')
    parser.add_argument('--N',type=int,default=1000)
    args=parser.parse_args()
    print('Minimum and maximum traceless width, reflection mean, worst absolute error bound, i-phase mean')
    if args.links is not None:
        print(*summary(np.load(args.links,allow_pickle=False),args.N))
        return
    V=five()
    for inverse in (10,100,1000,10000):
        U=np.stack([wave(a,1/inverse) for a in V])
        N=inverse**2
        print('1/e',inverse,'N',N,*['%.8g'%v for v in summary(U,N)])
        if inverse==10:
            w,Q=widths(U)
            W,E=walk(Q)
            x=E
            raw=0
            for n in range(N):
                x=W@x
                raw+=(9-np.linalg.norm(dag(E)@x)**2)/8/N
            assert abs(raw-summary(U,N)[2])<1e-10
    try: summary(np.array([np.eye(3)]*5),10)
    except ValueError:print('Additional invariant modes rejected as required.')
    else:raise AssertionError("Scalar control passed.")
if __name__=='__main__':main()
