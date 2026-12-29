"""No-leakage program. Verify positive effects and reversible flag in small models."""
from placement import check, np, dag, powers, RNG, unitary, scale, X
from itertools import combinations

def clock_shift(d):
    a=np.diag(np.exp(2j*np.pi*np.arange(d)/d))
    b=np.roll(np.eye(d),1,axis=0)
    return a,b

def joint(a,b):
    z=np.zeros_like(a)
    return np.block([[a,z],[z,b]])

def compare(a,b,J,K):
    # Effects of an alarm (wrong basis value or successful interference).
    d=len(a)
    u=powers(a,K)
    v=powers(b,J)
    reg=np.zeros((d,d),complex)
    pair=0*reg
    eye=np.eye(d)
    leak=0*reg
    for j in range(1,J):
        paths=u[::-1]@v[j]@u
        mass=2*(J-j)/(J*(J-1))
        m=np.mean(paths,axis=0)
        w=dag(m)@m
        norm=np.mean(paths.conj().swapaxes(1,2)@paths,axis=0)
        leak+=mass*(eye-norm)
        reg+=mass*(eye-norm+w)
        # Complementary event is an antisymmetric outcome with no flags.
        pair+=mass*(eye-K*(norm-w)/(2*(K-1)))
        if K<=10:
            vals=[eye-dag(paths[r]-paths[s])@(paths[r]-paths[s])/4
                  for r,s in combinations(range(K),2)]
            check(sum(vals)/len(vals),vals[0]*0+eye-K*(norm-w)/(2*(K-1)))
    check(pair,eye-K*(eye-reg)/(2*(K-1)))
    assert np.linalg.eigvalsh(leak)[0]>-1.e-9
    assert np.linalg.eigvalsh(reg)[-1]<1+1.e-9
    assert np.linalg.eigvalsh(reg)[0]>(J-d)/(d*(J-1))-1.e-9
    assert np.linalg.eigvalsh(pair)[0]>(1+float(scale(d,J,K)))/2-1.e-9
    return reg,pair,leak

def explicit(u,j,K,r):
    # Each branch initially has port zero, meter zero, arbitrary bath vector.
    # Meter adds one for a wrong port value, retaining the residual bit.
    n=K-1+j
    d=len(u)//2
    a=u[:d,:d]
    b=u[d:,d:]
    traj=np.zeros((2,d,n+1,d),complex)
    traj[0,:,0,:]=np.eye(d)
    for t in range(n):
        if r<=t<r+j:
            traj=traj[::-1]
        traj=(u@traj.reshape(2*d,-1)).reshape(2,d,n+1,d)
        if r<=t<r+j:
            traj=traj[::-1]
        traj[1]=np.roll(traj[1],1,axis=1)
    flat=traj.reshape(-1,d)
    check(dag(flat)@flat,np.eye(d))
    check(traj[1,:,0,:],0)
    check(traj[0,:,0,:],np.linalg.matrix_power(a,K-1-r)@
          np.linalg.matrix_power(b,j)@np.linalg.matrix_power(a,r))
    return traj[0,:,0,:]

def test():
    sectors=0
    cases=0
    for D in range(1,9):
        A,B=clock_shift(D)
        for m in [2,3,4]:
            J=K=D*m
            g,p,h=compare(A,B,J,K)
            check(g,(J-D)/(D*(J-1))*np.eye(D))
            check(p,(1+float(scale(D,J,K)))/2*np.eye(D))
            check(h,0)
        for _ in range(5):
            uu=unitary(2*D)
            a,b=uu[:D,:D],uu[D:,D:]
            for u in [joint(A,B),uu]:
                for r in range(5):
                    explicit(u,3,5,r)
                    sectors+=1
            for C,E in [(a,b), (unitary(D),unitary(D)),
                        (unitary(D)@np.diag(RNG.random(D)),unitary(D))]:
                for J,K in [(2*D,2*D),(4*D,4*D),(3*D+1,3*D+2)]:
                    compare(C,E,J,K)
                    cases+=1
        if D in (1,2,4,8):
            print("D=%d calls <=%d gap %s. Longer <=%d gap %s."%
                  (D,4*D-2,scale(D,2*D,2*D),8*D-2,scale(D,4*D,4*D)))
    # A full bit change always triggers the meter, including two changes.
    for K in (2,3,5):
        u=X.astype(complex)
        for r in range(K):
            check(explicit(u,2,K,r),0)
        check(compare(u[:1,:1],u[1:,1:],4,K)[2],1)
    print(cases,"effect checks, including nonunitary conditional blocks.")
    print(sectors,"direct counter histories and 10 full-flip histories passed.")
    print("All 24 clock-shift equality cases passed. Matrix tolerance 3e-9.")

if __name__=='__main__':
    assert __debug__
    test()
