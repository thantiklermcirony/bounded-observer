"""Supply the phase average, launches, comparison and answer with one fixed step.
Run python -B counter.py PATH_TO_R341 PATH_TO_R342. All operations on amplitudes.
"""
import sys,os
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[2]).resolve()))
from archive import construct
from small import np,near,schedules

def system(seq,protected):
    n=len(seq)-1
    D,start,_=construct(n,1,seq[1:],protected)
    # Reconstruct the same two permutation and projector blocks explicitly.
    targets=list(range(2,2*n))+[start(1),start(2)]
    targets+=sorted(set(range(D))-set(targets))
    S=np.eye(D,dtype=complex)[:,targets]
    R=np.eye(D,dtype=complex)
    a,b=seq[0]
    R[:2,:2]=[[a,-b.conjugate()],[b,a.conjugate()]]
    Q=np.zeros_like(S)
    for j,v in enumerate(seq[1:]):
        Q[2*j:2*j+2,2*j:2*j+2]=np.outer(v,v.conj())
    U=S@R
    A=S@(np.eye(D)-Q)@R
    B=S@Q@R
    near(U.conj().T@U,np.eye(D))
    near(A.conj().T@B,0)
    near(A+B,U)
    return A,B,start

def clock(seq,protected,m,twist=1,check_swap=True):
    n=len(seq)-1
    A,B,start=system(seq,protected)
    D=len(A)
    x=np.eye(D,dtype=complex)[:,0]
    # First device, columns labelled by the counter. The second waits at x.
    v=np.zeros((D,m),complex)
    v[:,0]=x
    for _ in range(n):
        s=np.roll(v,1,axis=1)
        s[:,0]*=twist
        v=A@v+B@s
        near(np.linalg.norm(v),1)
    yes=np.sum(abs(v[start(1)])**2)
    near(yes+np.sum(abs(v[start(2)])**2),1)
    if not check_swap:return yes
    # One edge advances the first device with phase +1 and the second with -1.
    w=(A+B)@v
    u=(A-B)@x
    # The two pointer arms implement symmetric / antisymmetric exchange.
    joint=w[:,None,:]*u[None,:,None]
    minus=(joint-joint.swapaxes(0,1))/2
    plus=(joint+joint.swapaxes(0,1))/2
    p=np.linalg.norm(minus)**2
    near(p+np.linalg.norm(plus)**2,1)
    near(p,(1-np.linalg.norm(u.conj()@w)**2)/2)
    # The launch space can be revisited by running the known inverses.
    near((plus+minus).transpose(0,2,1)@u.conj(),w)
    r=(A+B).conj().T@w
    for _ in range(n):
        t=B.conj().T@r
        t[:,0]*=np.conj(twist)
        r=A.conj().T@r+np.roll(t,-1,axis=1)
    ref=np.zeros_like(v)
    ref[0,0]=1
    near(r,ref)
    return p,yes

def test(name,seq):
    n=len(seq)-1
    values=[]
    for protected in [False,True]:
        p,y=clock(seq,protected,n+1)
        a,b=clock(seq,protected,n+1,-1)
        near(a,p)
        near(y,b)
        c0,c1,c2,c3=[clock(seq,protected,n,q,False) for q in (1,1j,-1,-1j)]
        near(c0+c2,2*y)
        near(c1+c3,2*y)
        lo=hi=seq[0]
        for axis in seq[1:]:
            lo=lo-axis*np.vdot(axis,lo)
            hi=axis*np.vdot(axis,hi)
        harmonic=lo[0].conjugate()*hi[0]
        near(c0-c2,4*harmonic.real)
        near(c3-c1,4*harmonic.imag)
        values.append((p,y,c0,c1,c2,c3))
    near(np.array(values[0][1:]),values[1][1:])
    p,y,c0,c1,c2,c3=values[0]
    near(values[1][0],.5)
    if name=='Bao60':
        assert abs(p-.484441216)<1e-9
        assert np.hypot(c0-c2,c1-c3)>.261679
    print(f"{name:14} {n+1:3}    {p:.8f}  {values[1][0]:.8f}  {y:.8f}   {c0:.8f}  {c1:.8f}  {c2:.8f}  {c3:.8f}")

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Keep assertions enabled")
    print("Trace            m    small swap  protected   mean       shorter counter twist 1, i, -1, -i")
    for name,seq in schedules(Path(sys.argv[1])):test(name,seq)
    print("Eight schedules. Both archives, direct exchange arms, inverse checks and four twists matched.")
    print("Only the pre-reset answer is available. No sampled noise.")
