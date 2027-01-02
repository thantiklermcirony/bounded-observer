"""Reconstruct the directed dictionary of a generic five-door fold with replay access.

All channel tests in infer() use identity return amplitudes squared. The simulator
uses exact matrices in place of many Bell measurements. No route labels are
passed to infer(), probes() or phase().
"""
import numpy as np
from itertools import permutations
if not __debug__:
    raise RuntimeError('Enable assertions')
q=3
I=np.eye(q,dtype=complex)
rng=np.random.default_rng(561)
def dag(x):return np.swapaxes(x.conj(),-2,-1)
def tr(x):return np.trace(x,axis1=-1,axis2=-2)/q
def lost(x):
    # Equivalent to 1-|tr x / q|^2 without subtractive cancellation near I.
    y=x-tr(x)[...,None,None]*I
    return np.sum(abs(y)**2,axis=(-2,-1))/q
def herm():
    z=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
    h=(z+dag(z))/2
    return h-tr(h)*I
def move(h,e):
    a,u=np.linalg.eigh(h)
    return (u*np.exp(1j*e*a)[...,None,:])@dag(u)

def infer(x,tol=1e-20):
    n=len(x)
    xx=x[:,None]@x[None,:]
    inverse=lost(xx)
    assert np.all((inverse<tol).sum(1)==1)
    k=inverse.argmin(1)
    rows=[]
    failures=[]
    for c in (x[k,None]@x[None,:],x[:,None]@x[k][None,:]):
        errors=lost(c[:,:,None]@x[k][None,None,:])
        best=errors.min(-1)
        ok=(best<tol)|np.eye(n,dtype=bool)
        assert np.array_equal(ok,ok.T)
        assert np.all(ok.sum(1)==4)
        assert np.array_equal(ok.astype(int)@ok.astype(int),4*ok)
        rows.append(ok)
        failures.append(best[~ok].min())
    h=rows[0]@lost(x)
    vals=np.unique(h)
    assert len(vals)==5
    source=np.searchsorted(vals,h)
    dest=source[k]
    assert np.array_equal(rows[1],dest[:,None]==dest[None,:])
    assert len(set(zip(source,dest)))==20
    assert np.all(source!=dest)
    probes=[int(np.flatnonzero((source==j)&(dest==4))[0]) for j in range(4)]
    return source,dest,probes,min(failures),np.diff(vals).min()

def probes(x,p,k):
    rho=[]
    for j in p:
        a=np.linalg.matrix_power(x[j],k)
        f=a+(1j-1)*tr(a)*I
        rho.append(f@dag(f)/q)
    rho.append(I/q)
    r=np.array(rho)
    assert np.allclose(q*tr(r),1)
    return r

def phase(x,r):
    # Pair a routed arm with the Bell reference after tracing fresh probes.
    return q*tr(x[:,None]@r[:-1][None,:])*np.conj(tr(x))[:,None]

def update(x,r,idx):
    return np.prod(phase(x,r)[idx],axis=0)

def check_bank(x,r):
    # Explicit five-register density calculation for the routing identity
    # evaluated by contracting the five local subsystem traces.
    for j in range(4):
        arms=[]
        for idx in (j,4):
            arms.append([x if i==idx else I for i in range(5)])
        overlap=1+0j
        for a,b,rho in zip(*arms,r):
            overlap*=q*tr(a@rho@dag(b))
        assert abs(overlap-phase(x[None],r)[0,j])<1e-12

def main():
    generators=np.array([herm() for _ in range(4)]+[np.zeros_like(I)])
    pairs=np.array(list(permutations(range(5),2)))[rng.permutation(20)]
    i,j=pairs.T
    # A second lab has its own readout basis and changes all unobservable phases.
    g=np.linalg.qr(herm())[0]
    turns=np.exp(1j*rng.uniform(-np.pi,np.pi,20))[:,None,None]
    print('q=3, 20 shuffled returns, common reference frame, exact-probability simulator.')
    print('eps      min false/eps^4   rank gap/eps^2   min singular slope   scaled position error   order error')
    errors=[]
    for m in (1,2,4,8,16,32):
        e=.015625/m
        v=move(generators,e)
        x=v[i]@dag(v[j])
        y=g@x@dag(g)*turns
        u,w,p,gap,rankgap=infer(x)
        up,wp,pp,gapp,rankgapp=infer(y)
        assert np.array_equal(u,up) and np.array_equal(w,wp)
        assert np.allclose([gap,rankgap],[gapp,rankgapp],atol=1e-22,rtol=1e-6)
        assignment=np.bincount(i,weights=u)/4
        assert len(set(assignment))==5
        assert np.all(assignment[i]==u) and np.all(assignment[j]==w)
        r=probes(x,p,4*m)
        r2=probes(y,pp,4*m)
        assert np.allclose(r2,g@r@dag(g))
        check_bank(x[3],r)
        c=phase(x,r)
        assert np.allclose(phase(y,r2),c)
        slope=np.angle(c[p]).T/e
        sigma=np.linalg.svd(slope,compute_uv=False)[-1]
        assert sigma>.001
        # Decoder uses the calibrated response matrix and one averaged phase vector.
        ids=np.repeat([3,4,7,12,18],m)
        reduced=update(x,r,ids)
        assert max(abs(np.angle(reduced)))<np.pi/2
        coord=np.linalg.solve(slope,np.angle(reduced))
        signed=(np.bincount(u[ids],minlength=5)-np.bincount(w[ids],minlength=5))[:4]
        err=np.linalg.norm(coord-e*signed)
        assert np.linalg.norm(e*signed)>.01
        order=np.max(abs(reduced-update(x,r,ids[::-1])))
        assert order<1e-12
        assert np.max(abs(reduced-update(y,r2,ids)))<1e-10
        print('%.6f  %13.6f   %14.6f    %16.6f   %20.8f    %.1e'%(e,gap/e**4,rankgap/e**2,sigma,err,order))
        errors.append(err)
    assert errors[-1]<errors[0]/20
    print('Directed incidence recovered up to one permutation. Gauge and token phase changes preserve response.')
    # Commutation destroys the distinction between two product orders.
    z=move(np.array([np.diag(np.diag(h)) for h in generators]),.02)
    a=z[i]@dag(z[j])
    try:
        infer(a)
    except AssertionError:
        print('Commuting control rejected as expected.')
    else:
        raise AssertionError('Invalid closure for a commuting dictionary')
if __name__=='__main__':main()
