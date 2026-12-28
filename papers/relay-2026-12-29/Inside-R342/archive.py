"""A fixed reversible shift that writes a coherent binary history.
Run python -B archive.py PATH_TO_R341 with assertions enabled.
"""
from small import np, near, schedules, Path, sys

def construct(n, k, axes, protected):
    # One two-dimensional block for each stage at each unfinished prefix.
    # Completed leaves occupy one direction each. The launch is |0>.
    internal=(1<<k)-1
    leaves=1<<k
    width=2*n
    extra=leaves if protected else 1
    size=internal*width+extra
    def start(s):
        if s<internal:return s*width
        leaf=s-internal
        if protected:return internal*width+leaf
        # Each unused partner at stage zero doubles as one final record.
        return width*leaf+1 if leaf<internal else size-1
    perm=np.full(size,-1,int)
    for s in range(internal):
        i=start(s)
        perm[i:i+width-2]=np.arange(i+2,i+width)
        perm[i+width-2:i+width]=[start(2*s+1),start(2*s+2)]
    # Any unitary completion on the unused inputs is sufficient.
    taken=np.sort(perm[:internal*width])
    assert len(set(taken))==len(taken)
    perm[internal*width:]=np.setdiff1d(np.arange(size),taken)
    assert np.array_equal(np.sort(perm),np.arange(size))
    inv=np.argsort(perm)
    def tick(state,z):
        tmp=state.copy()
        p=tmp[:internal*width].reshape(internal,n,2)
        p+=(z-1)*np.sum(p*axes.conj(),axis=2)[:,:,None]*axes
        return tmp[inv]
    return size,start,tick

def check(seq,k,angles,protected):
    n=len(seq)-1
    # Move the initial state to coordinate zero. Apply the original basis
    # change on the first input pair before advancing to the next pair.
    x=seq[0]
    R=np.column_stack((x,[-x[1].conjugate(),x[0].conjugate()]))
    near(R.conj().T@R,np.eye(2))
    internal=(1<<k)-1
    width=2*n
    # Fixed basis change R, followed by the phase D and shift S.
    # S D R = (S R) (R* D R), so the step has the required form.
    # R acts only within the first pair of each internal prefix.
    size,start,basic=construct(n,k,seq[1:],protected)
    # Interrupt between the physical substeps D_Q(-1) and U, at the
    # first tick of any launch. R is absorbed into U and Q.
    unit=R.conj().T@seq[1]
    moved=np.array([1.,0.],complex)-2*unit*unit[0].conjugate()
    interrupted=abs(moved[1])**2
    a=b=x
    for axis in seq[1:]:
        a=a-axis*np.vdot(axis,a)
        b=axis*np.vdot(axis,b)
    top=abs(a[0]*b[0])
    assert interrupted+1e-12>=16*top**2
    # All node input blocks use the same axis, with partner direction
    # assigned to its own prefix or to a leaf, respectively.
    jump=np.zeros(size,complex)
    launch_indices=[start(s) for s in range(internal)]
    partner_indices=np.add(launch_indices,1)
    jump[launch_indices]=moved[0]/np.sqrt(internal)
    jump[partner_indices]=moved[1]/np.sqrt(internal)
    final=[start(s) for s in range(internal,2*internal+1)]
    near(np.linalg.norm(jump[final])**2,0 if protected else interrupted)
    def tick(state,z):
        q=state.copy()
        first=q[:internal*width].reshape(internal,width)[:,:2]
        first[:]=first@R.T
        return basic(q,z)
    state=np.zeros(size,complex)
    state[0]=1
    amplitudes=np.ones(1,complex)
    for j,phi in enumerate(angles):
        z=np.exp(1j*phi)
        offset=(1<<j)-1
        target=x.copy()
        for t,v in enumerate(seq[1:]):
            blocks=state[:internal*width].reshape(internal,n,2)
            expected=np.zeros((internal,n))
            expected[offset:offset+2**j,t]=abs(amplitudes)**2
            near(np.sum(abs(blocks)**2,axis=2),expected)
            near(state[internal*width:],0)
            if not protected:near(blocks[:,0,1],0)
            target+=(z-1)*np.vdot(v,target)*v
            state=tick(state,z)
        amplitudes=np.kron(amplitudes,target)
        expected=np.zeros_like(state)
        idx=[start(s) for s in range(2**(j+1)-1,2**(j+2)-1)]
        expected[idx]=amplitudes
        near(state,expected)
        near(np.linalg.norm(state),1)
    assert size==2*n*((1<<k)-1)+((1<<k) if protected else 1)
    return size

if __name__=="__main__":
    if not __debug__ or len(sys.argv)!=2:raise RuntimeError("Supply R341 path with assertions enabled.")
    rng=np.random.default_rng(3842)
    for name,seq in schedules(Path(sys.argv[1])):
        angles=[rng.uniform(-np.pi,np.pi,k) for k in range(1,6)]
        dims=[check(seq,k,a,True) for k,a in enumerate(angles,1)]
        small=[check(seq,k,a,False) for k,a in enumerate(angles,1)]
        assert np.array_equal(np.subtract(dims,small),[1,3,7,15,31])
        p=abs(np.vdot(seq[1],seq[0]))**2
        if name=="Bao60":assert 4*p*(1-p)>=0.06847621305616
        print(f"{name:14}  "+" ".join(f"{d:5}" for d in dims)+f"   unprotected substep {4*p*(1-p):.7f}")
    print("Above are protected sizes. Tick-only sizes are smaller by 1, 3, 7, 15 and 31 respectively.")
    print("80 fixed machines. Histories of 1 to 5 answers. All prefix amplitudes and stage masses checked.")
