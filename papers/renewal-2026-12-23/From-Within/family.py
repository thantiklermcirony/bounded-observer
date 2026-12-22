"""Arbitrary initial visible states, every two-reading history at fixed times,
the two-phase inference, and the size of the third-site effect."""
from trial import np,close,N,J,peak,adj,P,direct,motion,move,site_average,inner,outputs
from itertools import product

if not __debug__:raise RuntimeError('Enable assertions')
def family(phases):
    # One phase for each hidden label, independent of the ordered pair.
    # D gives |111> its phase. Both signs are kept, as separate blocks.
    parts=[]
    for p in phases:
        D=np.eye(N)+(p-1)*P
        a=D@direct@adj(D)
        parts.extend([a,-a])
    return np.concatenate(parts)
def histories(h):
    f,at=motion(h)
    u=at(.431);v=at(1.735)
    T=[np.diag(J.diagonal()==i) for i in range(4)]
    for a,b in product(T,repeat=2):
        B=b@v@a@u
        yield (adj(B)@B).mean(axis=0)
def compare(phases,reference):
    h=family(phases)
    z=np.mean(phases)
    c=z.real
    f,at=motion(h)
    for a,b in zip(histories(h),reference):close(a,b)
    for t in (.418,.77,1.37):
        close(outputs(at,t),outputs(motion(family([1]))[1],t))
    V=1j*(h@J-J@h)
    delta=1-3*inner(V,site_average(V))/inner(V,V)
    close(delta,4*(1-c)/9)
    observed=[]
    for theta in [0,np.pi/2,1.12]:
        gate=np.diag(np.exp(-.5j*theta*J.diagonal()))@np.kron(np.eye(3)[[1,0,2]],np.eye(9))
        end=np.diag(J.diagonal()==2)
        u=at(np.pi/4)
        fixed=np.mean(np.linalg.norm(end@u@gate@u@np.eye(N)[peak],axis=1)**2)
        state=f(move(f(P,2,-1),gate),2,-1)
        timed=np.trace(end@state,axis1=1,axis2=2).real.mean()
        inferred=4-6*fixed
        close(inferred,19-24*timed)
        close(inferred,(z*np.exp(-1j*theta)).real)
        observed.append(inferred)
    close(observed[0]+1j*observed[1],z)
    return max(delta,0),observed[:2]
def chord(z):
    k=np.sqrt(max(0,1-abs(z)**2))
    u=1j*z/abs(z) if z!=0 else 1.
    out=[z+k*u,z-k*u]
    close(np.abs(out),1)
    return out
if __name__=='__main__':
    base=list(histories(family([1])))
    print('Inferred phase coordinates and fraction of velocity weight on three sites')
    for z in [1,1j,-1,0,.48-.36j,-.8+.6j]:
        d,coord=compare(chord(z),base)
        print('%+.5f %+.5f   %.6f'%(z.real,z.imag,d))
        close(complex(*coord),z)
    print('Two phase labels per point, both signs per address.')
    print('All 16 two-reading history effects compared for each point, all initial visible states.')
    print('Independent rates, fixed times, phase shifts and erasure estimates agree.')
