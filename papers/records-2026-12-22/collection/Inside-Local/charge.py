"""Instantaneous variance for centered and forward charging.
Qubits at sites 0 to d, full pure-state arrays and disjoint pair layers.
"""
import numpy as np
from math import acos,cos,sin,sqrt,pi
if not __debug__:raise RuntimeError('Enable assertions.')
TOL=2e-11

def apply(g,k,u):
    a=u.reshape(1<<k,4,-1)
    return np.einsum('ab,ibj->iaj',g,a,optimize=False).reshape(u.shape)

def layer(state,gens,amount):
    out=state.copy()
    for i,H in gens:
        e,v=np.linalg.eigh(H)
        g=(v*np.exp(-1j*amount*e))@v.conj().T
        out=apply(g,i,out)
    return out

def pulse(u,program,rev=False):
    for g in (program[::-1] if rev else program):
        u=layer(u,g,-1 if rev else 1)
    return u

def stats(u,gens):
    h=sum(apply(H,i,u) for i,H in gens)
    mean=np.sum(u.conj()*h,axis=0).real
    var=np.sum(abs(h)**2,axis=0)-mean**2
    return var[0]+var[3]-var[1]-var[2]

def clean(d):
    return np.eye(2**(d+1),dtype=complex)[:,[0,1,1<<d,(1<<d)+1]]

def tests(d,program,amount):
    start=clean(d)
    one=pulse(start,program)
    back=pulse(start,program,True)
    assert np.max(abs(one[:,0]-start[:,0]))<TOL
    assert np.max(abs(pulse(back,program)-start))<TOL
    err=[]
    for w in (back,start,one):
        ds=[]
        for g in program:
            ds.append(abs(stats(layer(w,g,amount),g)))
            w=layer(w,g,1)
        err.append(max(ds))
    return err

def swap_angle(t):
    h=np.zeros((4,4),complex)
    h[1,2]=-1j*t
    h[2,1]=1j*t
    return h

def explicit():
    # d=5, n=2. Second forward use can act when both packets arrive.
    a=299047/3125000
    u=acos(a)
    g=np.diag([0.,0.,0.,1.])
    program=[[(0,swap_angle(u)),(2,g),(4,swap_angle(u))],
             [(1,swap_angle(pi/2)),(3,swap_angle(pi/2))]]
    z=clean(5)
    assert np.max(abs(z.conj().T@pulse(z,program)-np.diag([1,a,a,a*a])))<TOL
    e=tests(5,program,.41)
    h=(1-a*a)**2
    delta=stats(pulse(z,program),program[0])
    assert max(e[:2])<TOL and abs(delta-h*(1-h))<TOL and e[2]>=abs(delta)-TOL
    print('At d=5 n=2, forward second-use first-layer mixed variance defect %.9f.'%delta)
    print('Centered defects below 2e-11. Independent minimum %.9f.'%u)

def random_tests():
    rng=np.random.default_rng(334)
    def random_gens(d,k,vac):
        start=1 if vac else 0
        group=[]
        for i in range(k%2,d,2):
            A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            g=(A+A.conj().T)/4
            g[:start,:]=0
            g[:,:start]=0
            group.append((i,g))
        return group
    count=0
    for d,n in [(5,2),(7,3),(9,4),(9,2)]:
        for k in range(18):
            W=[random_gens(d,j,True) for j in range(n)]
            # The last pair can create and undo entangled backgrounds while
            # preserving the vacuum only at complete pulse boundaries.
            if k%2==1:
                a=random_gens(d,k,False)
                W[-2:]=[a,[(i,-g) for i,g in a]]
            e=tests(d,W,rng.random())
            assert d>2*n and max(e[:2])<TOL
            if d>4*n: assert e[2]<TOL
            count+=1
    print(count,'layer programs passed centered variance checks at 2e-11.')
    print('Forward second use also checked for all d>4n cases.')
if __name__=='__main__':
    explicit()
    random_tests()

def boundary():
    # d=4n. Interior supports can approach to distance 2 in the final
    # layer but belong to disjoint gates of that layer.
    rng=np.random.default_rng(2401)
    for n in [1,2]:
        d=4*n
        for rep in range(16):
            pg=[]
            for ell in range(n):
                gates=[]
                for i in range(ell%2,d,2):
                    a=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
                    H=(a+a.conj().T)/4
                    H[0,:]=0
                    H[:,0]=0
                    gates.append((i,H))
                pg.append(gates)
            assert max(tests(d,pg,.37))<TOL
    print('32 programs passed at d=4n.')
    # Parity phase only during this subinterval. First use is blank there.
    g=np.diag([0.,1.,1.,0.])
    pg=[[(0,swap_angle(pi/4)),(2,g),(4,swap_angle(pi/4))],
        [(1,swap_angle(pi/2)),(3,swap_angle(pi/2))]]
    z=clean(5)
    u=pulse(z,pg)
    h=apply(g,2,np.column_stack([z,u]))
    mu=np.sum(np.column_stack([z,u]).conj()*h,axis=0).real
    R=np.sum(abs(h)**2,axis=0)-mu**2
    gap=sum(stats(w,[(2,g)]) for w in (z,u))
    gap+=sum((mu[idx]-mu.mean())**2 for idx in (0,3,4,7))
    assert np.max(abs(mu-[0,0,0,0,0,.5,.5,.5]))<TOL
    assert np.max(abs(R-[0,0,0,0,0,.25,.25,.25]))<TOL
    assert abs(gap+3/64)<TOL
    print('Parity phase at d=5, n=2. Defect including mean deviations %.6f.'%gap)
if __name__=='__main__':
    boundary()
