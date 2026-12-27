"""Probability of output equal to label, optimized jointly over markers
and a POVM under a common angular budget. Uniform inputs. The two extrema
are different readings of the same scalar. All trials in this file synthetic.
"""
import numpy as np
from math import cos,sin,asin,acos,pi,sqrt,log2
from scipy.linalg import expm
from rates import check,adj

def limits(n,d,A):
    if d==1:return 1/n,1/n
    k=sqrt(min(n,d)-1)
    C,S=cos(A),sin(A)
    return max(0.,C-k*S)**2/n, ((C+k*S)**2 if S<=k*C else min(n,d))/n

def design(n,d,A,task):
    D=min(n,d)
    assert D>=2 and 0<=A<=pi/2
    k=sqrt(D-1)
    t=min(A,asin(1/sqrt(D)) if task==-1 else acos(1/sqrt(D)))
    j=np.arange(n)
    U=np.exp(2j*pi*np.arange(1,D)[:,None]*j/n)/k
    M=np.vstack([cos(t)*np.ones(n),sin(t)*U])
    F=np.vstack([np.ones(n),task*k*U])/sqrt(n)
    check(F@adj(F),np.eye(D))
    check(np.linalg.norm(M,axis=0),1.)
    probs=abs(adj(F)@M)**2
    check(np.sum(probs,axis=0),1.)
    check(np.diag(probs),limits(n,d,A)[int(task==1)])
    return M,F,t

def controlled():
    # One excitation in a degenerate rail and one in a degenerate marker.
    # Each product projector times a one-particle matrix lifts to a quartic.
    for d in [2,3]:
        M,F,t=design(3,d,pi/2,-1)
        H=np.zeros((3*d,3*d),complex)
        s=np.eye(d)[:,0]
        for i in range(3):
            u=(M[:,i]-cos(t)*s)/sin(t)
            G=1j*t*(np.outer(u,s)-np.outer(s,u.conj()))
            H[i*d:(i+1)*d,i*d:(i+1)*d]=G
        check(H,adj(H));check(np.linalg.norm(H,2),t)
        V=expm(-1j*H)@np.kron(np.eye(3),s[:,None])
        for i in range(3):check(V[:,i],np.kron(np.eye(3)[:,i],M[:,i]))
        G=M.T@M.conj()
        check(abs(G),.5*np.eye(3)+.5*np.ones((3,3)))
        print(d,'levels, action %.9f degrees, exclusion error %.9f, best ID %.9f'%(
              t*180/pi,limits(3,d,t)[0],limits(3,d,t)[1]))
        print('Triple product of overlaps %.6f'%(G[0,1]*G[1,2]*G[2,0]).real)

def arbitrary(n,d,A,rng):
    # A parity-independent Hilbert-space test, not a fermion simulation.
    cn=lambda shape:rng.normal(size=shape)+1j*rng.normal(size=shape)
    U=cn((d-1,n))
    U/=np.linalg.norm(U,axis=0)
    t=A*rng.random(n)
    M=np.vstack((np.cos(t),np.sin(t)*U))
    Q=np.linalg.qr(cn((n*d,d)))[0].reshape(n,d,d)
    diag=np.array([np.linalg.norm(Q[j]@M[:,j])**2 for j in range(n)])
    lo,hi=limits(n,d,A)
    assert lo-1e-10<=diag.mean()<=hi+1e-10
    # Project the common direction into the occupied span when d>n.
    B=np.linalg.svd(M,full_matrices=False)[0]
    a=adj(B)@np.eye(d)[:,0];a/=np.linalg.norm(a)
    K=Q@B
    p=np.linalg.norm(K@a,axis=1)**2
    q=np.linalg.norm(K,axis=(1,2))**2-p
    check(p.sum(),1.);check(q.sum(),min(n,d)-1)
    k=sqrt(min(n,d)-1);C,S=cos(A),sin(A)
    if C>=k*S:assert np.min(k*diag-(C-k*S)*(k*C*p-S*q))>=-1e-9
    if S<=k*C:assert np.min((C+k*S)*(C*p+S*q/k)-diag)>=-1e-9
def main():
    for a in np.linspace(0,pi/2,9):check(limits(3,1,a),[1/3,1/3])
    rng=np.random.default_rng(28203)
    for n in range(2,10):
        for d in range(2,9):
            for a in np.linspace(0,pi/2,19):
                for task in [-1,1]:design(n,d,a,task)
                arbitrary(n,d,a,rng)
    print('2128 optimal Fourier frames and 1064 random marker and POVM trials checked.')
    controlled()
    for angle in [0.,15.,30.,35.264389682754654,45.,54.735610317245346]:
        a=angle*pi/180
        print('Angle %9.6f, three levels, error and guess %.7f %.7f'%((angle,)+limits(3,3,a)))
if __name__=='__main__':main()
