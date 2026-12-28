"""A finite coherent switch that writes labels. NumPy, assertions on."""
import itertools
from math import pi,log,sqrt
import numpy as np

assert __debug__
def close(a,b,atol=2e-10):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b)))<atol
def unitary(H,t):
    e,V=np.linalg.eigh(H)
    return (V*np.exp(-1j*t*e))@V.conj().T

def emit(D,m,j):
    """Copy the current memory digit to an output, then Fourier rotate that digit."""
    c=D**m
    a=D**(j%m)
    V=np.zeros((D,c,c),complex)
    for x in range(c):
        r=(x//a)%D
        for s in range(D):
            V[r,x+(s-r)*a,x]=np.exp((2j*pi/D)*s*r)/sqrt(D)
    V=V.reshape(D*c,c)
    close(V.conj().T@V,np.eye(c))
    return V

def apparatus(N,D,m,g,delta):
    """Prefix sectors j=0,...,N, dimension c*D^j. No clock register."""
    c=D**m
    sizes=[c*D**j for j in range(N+1)]
    off=np.cumsum([0]+sizes)
    bounds=[slice(a,b) for a,b in zip(off,off[1:])]
    H=np.zeros((off[-1],off[-1]),complex)
    num=np.diag(np.repeat(np.arange(N+1),sizes))
    W=np.eye(c)
    for j in range(N):
        V=np.kron(np.eye(D**j),emit(D,m,j))
        W=V@W
        H[bounds[j+1],bounds[j]]=g*sqrt((j+1)*(N-j))*V
    return H+H.conj().T+delta*num,num,W

def test_switch(N,D,m,delta):
    c=D**m
    M=D**N
    g=0.73
    beta=1.17
    H,num,W=apparatus(N,D,m,g,delta)
    coupling=H-delta*num
    Omega=sqrt(g*g+delta**2/4)
    for t in (.72,pi/(2*g)):
        U=unitary(H,t)
        Y=U[:,:c]
        p=Y[-M*c:,:]
        r=U[:c,-M*c:]
        forward=np.linalg.norm(p)**2/c
        reverse=np.linalg.norm(r)**2/(c*M)
        one=(g*np.sin(Omega*t)/Omega)**2
        close(forward,one**N)
        close(forward,M*reverse)
        close(p,W*np.exp(-.5j*N*delta*t)*(-1j*g*np.sin(Omega*t)/Omega)**N)
        close(r,W.conj().T*np.exp(-.5j*N*delta*t)*(-1j*g*np.sin(Omega*t)/Omega)**N)
        def mean(A):
            return np.vdot(Y,A@Y).real/c
        close(mean(num),N*one)
        close(mean(H),0.)
        close(mean(H@H),N*g*g)
        detuning=-mean(coupling)/mean(num)
        close(detuning,delta)
        measured=N*detuning-log(forward/reverse)/beta
        close(measured,N*delta-N*log(D)/beta)
    return U,W

def digits(D,N):
    return np.array(list(itertools.product(range(D),repeat=N)))

def witnesses(N,D,m,U,W):
    c,M=D**m,D**N
    q=min(m,N)
    K=D**(N-q)
    B=W.reshape(M,c,c)
    rho=W@W.conj().T/c
    close(np.einsum('aiaj->ij',rho.reshape(M,c,M,c)),np.eye(c)/c)
    obs=np.einsum('aibi->ab',rho.reshape(M,c,M,c))
    close(np.diag(obs),np.ones(M)/M)
    rank=D**min(N,2*m)
    close(np.linalg.eigvalsh(obs),np.r_[np.zeros(M-rank),np.ones(rank)/rank])
    close(.5*sum(abs(np.linalg.eigvalsh(obs-np.eye(M)/M))),1-rank/M)
    xy=digits(D,N)
    if N>2*m:
        # Detect a three-site correlation invisible in the label basis.
        O=np.zeros((M,M),complex)
        for j,x in enumerate(xy):
            y=x.copy()
            y[m]=(x[m]+1)%D
            k=int(y@D**np.arange(N-1,-1,-1))
            O[k,j]=np.exp(2j*pi*(x[0]+x[2*m])/D)
        close(np.trace(O@obs),1.)
        close(np.trace(O),0.)
    # The second identical evolution does the inverse on the written subspace.
    R=U[:c,-M*c:]
    close(R,(-1j)**N*W.conj().T)
    close(R@U[-M*c:,:c],(-1)**N*np.eye(c))
    close(np.trace(R@np.kron(obs,np.eye(c)/c)@R.conj().T),1/rank)
    # Projective dephasing of every subset of labels.
    for bits in itertools.product([False,True],repeat=N):
        mask=xy[:,np.array(bits)]
        eq=np.all(mask[:,None,:]==mask[None,:,:],axis=2)
        copied=rho*np.kron(eq,np.ones((c,c)))
        f=np.trace(R@copied@R.conj().T)
        close(f,D**(-sum(bits[m:])))
    # Marker basis records the prefix exactly and the remaining suffix imperfectly.
    before=D**q
    count=0
    for f in np.linspace(1/K,1,17 if K>1 else 1):
        if K==1:
            eta=np.eye(M)
        else:
            a=np.ones((K,K))/sqrt(K)
            small=sqrt(f)*a+sqrt(K*(1-f)/(K-1))*(np.eye(K)-a/sqrt(K))
            eta=np.kron(np.eye(before),small)
        gram=eta.T@eta
        close(np.diag(gram),1.)
        marked=rho*np.kron(gram,np.ones((c,c)))
        reset=np.trace(R@marked@R.conj().T).real
        guess=np.mean(abs(np.diag(eta))**2)
        close(reset,f)
        close(guess,((sqrt(f)+sqrt((K-1)*(1-f)))**2)/K)
        count+=1
    return rank,1/K,count

def programmed_copy():
    """A three-stage coherent controller. Its conserved energy differs from the tape Hamiltonian."""
    N,D,m=2,2,1
    c=2
    M=4
    H,_,W=apparatus(N,D,m,1.,0.)
    U=unitary(H,pi/2)
    B=np.kron(U,np.eye(M))
    A=np.eye(B.shape[0],dtype=complex)
    for j in range(M):
        for k in range(c):
            p=(len(U)-M*c+j*c+k)*M
            A[p:p+M,p:p+M]=np.roll(np.eye(M),j,axis=0)
    K=np.zeros((4*len(A),4*len(A)),complex)
    for i,g in enumerate((B,A,B)):
        K[(i+1)*len(A):(i+2)*len(A),i*len(A):(i+1)*len(A)]=sqrt((i+1)*(3-i))*g
    K+=K.conj().T
    V=unitary(K,pi/2)
    y=V[:,np.arange(c)*M]
    close(y[:-len(A)],0.)
    Y=y[-len(A):]
    close(Y,(-1j)**3*(B@A@B)[:,np.arange(c)*M])
    close(np.linalg.norm(Y[:M*c])**2/c,.5)
    close(np.sum(abs(Y.reshape(len(U),M,c))**2,axis=(0,2))/c,np.ones(M)/M)
    close((V@y)[:len(A)],-np.eye(len(A))[:,np.arange(c)*M])
    print("Autonomous 224-state write, mark, return. Blank probability 1/2. Full clock cycle erases marker.")

def sharp_floor():
    # q whole directions plus one tight-frame direction per Kraus block.
    count=0
    for c in range(1,10):
        for M in range(2,13):
            q,r=divmod(c,M)
            mats=[]
            for x in range(M):
                A=np.zeros((c,c),complex)
                A[x*q:(x+1)*q,x*q:(x+1)*q]=np.eye(q)
                if r:
                    v=np.exp(2j*pi*x*np.arange(r)/M)/sqrt(r)
                    A[-r:,-r:]=sqrt(r/M)*np.outer(v,v.conj())
                mats.append(A)
            W=np.vstack(mats)
            close(W.conj().T@W,np.eye(c))
            close(sum(B@B.conj().T for B in mats),np.eye(c))
            E=[A.conj().T@A for A in mats]
            close(np.array([np.trace(x)/c for x in E]),1/M)
            close(sum(np.trace(B@B)/c for B in E),M/c*(q+(r/M)**2))
            count+=1
    print(count,"tight-frame examples saturate the nondivisible perfect-copy bound.")

def general_check():
    rng=np.random.default_rng(12325)
    count=0
    for c in range(1,6):
        for M in (2,3,5,7):
            for trial in range(12):
                sample=lambda n,m:rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
                W=np.linalg.qr(sample(c*M,c))[0]
                A=W.reshape(M,c,c)
                g=max(np.linalg.norm(X,2)**2 for X in A)
                bound=min(1.,max(np.linalg.norm(X)**2 for X in A))
                assert g<=bound+2e-12
                eta=sample(M,M)
                eta/=np.linalg.norm(eta,axis=0)[None,:]
                p=sum(abs(eta[j,j])**2*np.linalg.norm(A[j])**2 for j in range(M))/c
                full=(W@W.conj().T/c)*np.kron(eta.T@eta.conj(),np.ones((c,c)))
                f=np.trace(W.conj().T@full@W).real
                cert=max(0.,sqrt(p*f)-sqrt((1-p)*(1-f)))**2
                assert cert<=g+1e-11
                count+=1
    print(count,"arbitrary isometries and markers obey the overlap bound.")

def bias_retrieval():
    print("Recover both g and detuning from visible positions at two times and three biases")
    cases=0
    for D,m,N in ((2,1,3),(3,1,3),(2,2,4),(4,1,2)):
        c=D**m
        for g,d,t in ((.53,.61,.91),(.77,-.23,1.23),(1.19,0.,3.91),(.43,-.97,7.8)):
            lam=.42
            R=[]
            for b in (-lam,0.,lam):
                H,J,W=apparatus(N,D,m,g,d+b)
                U=unitary(H,t)
                Y=U[:,:c]
                def q(x):return np.vdot(x,J@x).real/(c*N)
                v,w=q(Y),q(U@Y)
                assert v>1e-6
                R.append((1-w/(4*v))/v)
            a,z,b=R
            scale=a+b-2*z
            assert scale>0
            estimate_g=lam/sqrt(2*scale)
            estimate_d=lam*(b-a)/(2*scale)
            close(estimate_g,g,2e-8)
            close(estimate_d,d,2e-8)
            cases+=1
    print(cases,"bias reconstructions passed, including opposite signs and late oscillations.")

def main():
    print("D labels, m memory digits, N sites. Thermal rank, observed rank, copied return.")
    total=0
    pairs=0
    for D,m,upto in [(2,1,6),(2,2,5),(3,1,3),(4,1,3)]:
        for N in range(1,upto+1):
            for delta in (.41,-.27,0.):
                U,W=test_switch(N,D,m,delta)
                pairs+=2
            rank,f,n=witnesses(N,D,m,U,W)
            total+=n
            print(f"{D} {m} {N}  {D**N:4d}  {rank:4d}   {f:.7f}")
    print(pairs,"forward/reverse experiments recover detuning, dimension ratio and free energy.")
    print(total,"markers saturate the guess and reset curve.")
    bias_retrieval()
    sharp_floor()
    general_check()
    programmed_copy()
    print("PASS")
if __name__=="__main__":
    main()
