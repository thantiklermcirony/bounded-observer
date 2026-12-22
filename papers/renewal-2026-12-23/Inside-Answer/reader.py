"""Independent physical matrices for a conserved three-contact reader.
All digits are in site order. e=(i,j,s) gives the 0, 2 and spectator positions.
Python 3.12, NumPy. Calculations only.
"""
import itertools as it
import numpy as np

if not __debug__:raise RuntimeError('Keep assertions enabled.')
def check(x,y=0):np.testing.assert_allclose(x,y,atol=2e-10,rtol=2e-10)
words=list(it.product(range(3),repeat=3))
addresses=list(it.permutations(range(3)))
states=list(it.product(words,range(2),range(2)))
n=len(states)
N=6*n
I=np.eye(n)
index={k:i for i,k in enumerate(states)}
charge=np.array([sum(w)+b for w,b,t in states])
number=np.array([sum(w) for w,b,t in states])
def basis(x):return I[index[x]]
def a(b=0,t=0):return ((1,1,1),b,t)
def word(e,d,r):
    i,j,s=e
    w=[1]*3;w[s]=r
    if d:w[i],w[j]=0,2
    return tuple(w)
def defect(e,b,t):return (word(e,1,1),b,t)
def generator(e,neg,rev):
    i,j,s=e
    H=np.zeros_like(I)
    for k,(w,b,t) in enumerate(states):
        if (w[i],w[j])!=(1,1):continue
        z=list(w);z[i]=0;z[j]=2
        l=index[(tuple(z),b,t)]
        H[k,l]=H[l,k]=(-1)**(neg+rev*(w[s]==1))
    check(H*charge[:,None],H*charge[None,:])
    check(H@H@H,H)
    return H

def controls():
    enc=np.zeros_like(I)
    dec=np.zeros_like(I)
    for e,b in it.product(addresses,range(2)):
        i,j,s=e
        # Two orientations of an address.
        h=int(i==(s+2)%3)
        tag=h if s==2 else s
        sign=(-1)**(h and s!=2)
        def path(post,outer):
            d=int((s==2)!=post)
            return basis((word(e,d,2*b if outer else 1),b^outer,tag))
        enc[:,index[defect(e,b,0)]]=(path(False,0)+sign*path(False,1))/np.sqrt(2)
        for t in (0,1):
            dec[index[defect(e,b,t)],:]=(path(True,0)+sign*(-1)**t*path(True,1))/np.sqrt(2)
    for x,rank in [(enc,12),(dec,24)]:
        check(x*charge[:,None],x*charge[None,:])
        check(x@x.T@x,x)
        check(np.linalg.matrix_rank(x),rank)
    return enc,dec
S,J=controls()
start=np.stack([basis(a(b,0)) for b in range(2)],axis=1)
ready=start@start.T

def links(e,neg,rev):
    H=generator(e,neg,rev)
    return [H,S,H,J,H]
def complete(F):
    # Orthogonal completion separately in each total charge.
    U=np.zeros_like(I)
    for q in np.unique(charge):
        idx=np.where(charge==q)[0]
        sub=np.ix_(idx,idx)
        M=F[sub]
        x,s,y=np.linalg.svd(M)
        U[sub]=x@y
    check(U.T@U,I)
    check(U@F.T@F,F)
    return U

def history(B):
    path=[start]
    for gate in B:
        path.append(gate@path[-1])
        check(path[-1].T@path[-1],np.eye(2))
        check(gate.T@path[-1],path[-2])
    return np.concatenate(path)/np.sqrt(6)
def static(B,linear=False):
    # Hamiltonian as a real matrix on the history amplitudes.
    K=np.zeros((N,N))
    K[:n,:n]=I-ready
    for l,F in enumerate(B):
        i=slice(n*l,n*(l+1));j=slice(n*(l+1),n*(l+2))
        K[i,i]+=I if linear else F.T@F
        K[j,j]+=I
        K[i,j]=-F.T
        K[j,i]=-F
    return K

def simulate():
    rng=np.random.default_rng(101)
    enc,dec=complete(S),complete(J)
    records=[]
    signTests=0
    for e,neg,rev in it.product(addresses,(0,1),(0,1)):
        B=links(e,neg,rev)
        f=history(B)
        answer=np.stack([basis(a(b,rev)) for b in range(2)],axis=1)
        check(f[-n:,:]*np.sqrt(6),(-1)**(neg+rev)*answer)
        H=B[0]
        # Direct physical evolution for three full contacts of duration pi/2.
        U=I-H@H-1j*H
        check(U.conj().T@U,I)
        back=U@dec@U@enc@U@start
        check(back,1j*(-1)**(neg+rev)*answer)
        # Let the global sign at either end change independently.
        for s1,s3 in it.product((0,1),repeat=2):
            h1=generator(e,s1,rev);h3=generator(e,s3,rev)
            u1=I-h1@h1-1j*h1;u3=I-h3@h3-1j*h3
            check(u3@dec@U@enc@u1@start,1j*(-1)**(s1+neg+s3+rev)*answer)
            signTests+=1
        # Check a complex state of the returned battery and a reference qubit.
        R=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        R/=np.linalg.norm(R)
        check((back@R)@(back@R).conj().T,(answer@R)@(answer@R).conj().T)
        check(back@R,1j*(-1)**(neg+rev)*(answer@R))
        K=static(B);linear=static(B,True)
        check(K@f);check(linear@f)
        check(f.T@f,np.eye(2))
        # Energy and conditional exit statistics, summed over all charge sectors.
        evals,V=np.linalg.eigh(K)
        assert abs(evals[0])<1e-10 and abs(evals[1])<1e-10 and evals[2]>=1/21-1.e-10
        check(V[:,:2]@V[:,:2].T,f@f.T)
        wrong=np.array([t!=rev for w,b,t in states])
        exit_weight=(V[-n:,:]**2).sum(axis=0)
        bad_weight=(V[-n:,:][wrong]**2).sum(axis=0)
        stats=[]
        for beta in (0,10,25,50,100,210):
            gibbs=np.exp(-beta*evals)
            exit_p=exit_weight@gibbs/gibbs.sum()
            bad=bad_weight@gibbs/(exit_weight@gibbs)
            assert bad<=162*np.exp(-beta/21)+1.e-11
            stats.extend([exit_p,bad])
        records.append([evals[2],*stats])
    print('27 visible words x 4 meter states x 6 hand positions = 648 per hidden block')
    print('12 hidden blocks per hypothesis. 24/24 signed histories and pulsed returns passed.')
    print(signTests,'independent sign schedules passed.')
    print('Two exact ground vectors per block. Both constructions annihilate them.')
    rows=np.array(records)
    print('Forward squared-difference Hamiltonian. Gap range %.8f %.8f'%(
          rows[:,0].min(),rows[:,0].max()))
    print('beta   min P(exit)   max P(exit)   min P(wrong|exit)   max P(wrong|exit)')
    for k,b in enumerate((0,10,25,50,100,210)):
        p,r=rows[:,1+2*k:3+2*k].T
        print('%4d    %.8f    %.8f      %.8f        %.8f'%(b,p.min(),p.max(),r.min(),r.max()))
    print('Finite temperature entries are rounded. A printed zero can be positive.')
    print('Uniform upper bound at beta=210: %.8f'%(162*np.exp(-10)))
if __name__=='__main__':simulate()
