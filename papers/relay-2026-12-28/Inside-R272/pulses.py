"""Forward interferometers. Only the generated counts and a size and bandwidth bound enter inference."""
import os
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[name]="1"
from filter import path,local,propagator,X,random_unitary,I
import numpy as np
from math import sqrt, comb

def infer_return(first,second,cap,tol=2e-10):
    # At most cap modes in the early-fixed signal.
    a=np.array(first)
    rows=np.arange(cap)
    H=a[np.add.outer(rows,rows)]
    r=np.linalg.matrix_rank(H,tol)
    c=np.linalg.solve(H[:r,:r],a[r:2*r])
    assert abs(c[0])>.999 and abs(c[0])<1.001
    seq=list(a)
    result=[1.]
    for b in second:
        new=(seq[r-1]-np.dot(c[1:],seq[:r-1]))/c[0]
        seq.insert(0,new)
        result.append((new+b)/2)
    return np.array(result),r

def invert(f,step,tol=1e-8):
    # f[0..N], real for a bipartite zero-onsite path.
    j=np.arange(len(f))
    T=f[np.abs(j[:,None]-j)]
    n=np.linalg.matrix_rank(T,tol)
    assert n<len(f)
    M=T[:n,:n]
    shift=T[:n,1:n+1]
    roots=np.linalg.eigvals(np.linalg.solve(M,shift))
    assert max(abs(abs(roots)-1))<1e-6
    frequencies=np.angle(roots)/step
    A=np.exp(1j*np.outer(j*step,frequencies))
    weights=np.linalg.lstsq(A,f,rcond=None)[0]
    assert weights.real.min()>0 and max(abs(weights.imag))<1e-6
    Q=np.zeros((n,n))
    Q[:,0]=np.sqrt(weights.real/weights.real.sum())
    hops=[]
    for k in range(n):
        v=frequencies*Q[:,k]
        assert abs(Q[:,k]@v)<1e-6
        v-=Q[:,:k+1]@(Q[:,:k+1].T@v)
        if k+1<n:
            hops.append(np.linalg.norm(v))
            Q[:,k+1]=v/hops[-1]
    return np.array(hops)

def read(z0,z1):
    u=np.vdot(z0,z1).real/np.vdot(z0,z0).real
    # The path control is separately read in two bases.
    plus=(np.abs((z0+z1)/2)**2).sum()
    minus=(np.abs((z0-z1)/2)**2).sum()
    blank=(np.abs(z0)**2).sum()/2
    occupied=(np.abs(z1)**2).sum()/2
    # Count proportions among survivors, including normalization in each basis.
    x=(plus-minus)/(plus+minus)
    z=blank/(blank+occupied)
    assert abs(x/(2*z)-u)<1e-10
    return x/(2*z)

def experiment(bonds,step,cap,seed,ground):
    n=len(bonds)+1
    one,all_modes=path(bonds)
    rng=np.random.default_rng(seed)
    dim=2**n
    if ground:
        psi=all_modes[1][:,0].astype(complex)
    else:
        psi=rng.normal(size=dim)+1j*rng.normal(size=dim)
        psi[[i for i in range(dim) if i.bit_count()%2]]=0
        psi/=np.linalg.norm(psi)
    # Project the last n-1 spins to a smaller body after a parity-preserving rotation.
    sub=dim//2
    rot=np.zeros((sub,sub),complex)
    for parity in (0,1):
        mask=np.array([i for i in range(sub) if i.bit_count()%2==parity])
        rot[np.ix_(mask,mask)]=random_unitary(rng,len(mask))
    V=np.kron(I,rot[:sub//2])
    x=local(n,0,X)
    u=lambda k:propagator(all_modes,step*k)
    T=3*cap
    J=cap
    base=V@u(T)@psi
    assert np.linalg.norm(base)>.04
    def c(s,t):
        assert 0<=s<=t<=T
        y=V@u(T-t)@x@u(t-s)@x@u(s)@psi
        return read(base,y)
    early=[c(J,J+j) for j in range(2*cap)]
    late=[c(J-j,J) for j in range(1,cap+1)]
    f,r=infer_return(early,late,cap)
    truth=np.array([propagator(one,step*j)[0,0].real for j in range(cap+1)])
    inferred=invert(f,step)
    assert len(inferred)==n-1
    err=max(abs(inferred-abs(np.array(bonds))))
    assert err<1e-6 and max(abs(f-truth))<1e-7
    if seed==1:print('Example. Single orientation at one step',f'{early[1]:.8f}','recovered',f'{f[1]:.8f}','target',f'{truth[1]:.8f}')
    return r,err

def main():
    cases=[([.7,-1.3,.9],1.33),([1.1,.95,-.65,1.06],1.25),([1.,.9,.8,1.1,1.],1.22)]
    for j,(bonds,step) in enumerate(cases):
        n=len(bonds)+1
        assert step*max(abs(path(bonds)[0][0]))<np.pi
        trials=[experiment(bonds,step,7,seed+10*j,seed%2==1) for seed in range(1,9)]
        print('sites',n,'cap 7, eight filtered inputs. Recurrence ranks',sorted(set(int(x) for x,y in trials)))
        print('Maximum bond error below 1e-8:',max(y for x,y in trials)<1e-8)
    # Test a visible return with two erased frequencies in the fixed-early signal.
    z=.8
    weights=np.array([.12,.38,.38,.12])
    theta=z*np.array([-2.,-.4,.4,2.])
    f=np.cos(np.outer(np.arange(8),theta))@weights
    a=np.cos(np.arange(14)*.32)
    b=2*f[1:]-a[1:8]
    output,r=infer_return(a,b,7)
    assert r==2 and max(abs(output-f))<1e-10
    print('Synthetic rank-two early sequence with a rank-four target recovered.')
if __name__=='__main__':main()
