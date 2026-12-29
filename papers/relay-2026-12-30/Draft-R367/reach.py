"""R367. Use an identified duration ratio to flip a hidden qubit through the visible one."""
from math import pi,sqrt,cos,sin
import numpy as np
from readback import X,Y,Z,I,PAULI,dagger,size,synthetic,learn,generator,contacts,isolate

def build(table):
    (t,u,x,y,z),ranks,_=learn(table)
    h,r=generator(t,u)
    near=[q.T for q in (x,y,z)]
    a=contacts([near],h)
    assert len(isolate(a))==1
    j=[size(p) for p in a]
    axes=[p/k for p,k in zip(a,j)]
    assert all(size(p@p-np.eye(len(h)))<1e-7 for p in axes)
    assert size(axes[0]@axes[1]-1j*axes[2])<1e-7
    active=sum(p@q for p,q in zip(near,a))
    assert all(size(h@p-p@h-active@p+p@active)<1e-6 for p in near+axes)
    error,_,m,n=min((abs(cos(2*j[0]*(i+k*r))),i+k,i,k)
                      for i in range(61) for k in range(61-i))
    print('From history tables: rank',ranks[-1],', duration ratio %.8f'%r)
    print('Learned three coupling norms:',*(round(v,7) for v in j))
    print('Selected block:',m,'first waits and',n,'second waits.')
    print('Predicted absolute hidden miss amplitude %.9f'%error)
    return m,n,error

def certify(m,n):
    # Squared residual upper bound by integer arithmetic on radicals.
    # Phase / pi = (m sqrt(2) + n sqrt(14))/4.
    from math import isqrt
    d=10**24
    lo=m*isqrt(2*d*d)+n*isqrt(14*d*d)
    hi=lo+m+n
    odd=2*(lo//(4*d))+1
    assert odd==95
    err=max(abs(lo-2*d*odd),abs(hi-2*d*odd))
    assert err*22*10**8 < 2578*7*4*d
    assert 2578**2*10**10<7*10**16
    print('Exact bound: phase error < 0.00002578 rad, basis flip failure < 7e-10.')

def test():
    rng=np.random.default_rng(3167)
    q,_=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
    r=sqrt(7)
    h=sum(pi*sqrt(k)/8*np.kron(p,q@p@dagger(q)) for k,p in zip([2,3,5],PAULI))
    m,n,error=build(synthetic(h,rng,r))
    assert (m,n)==(10,47)
    certify(m,n)
    # Independent physical run with the chosen positive waits, no inverse.
    w,v=np.linalg.eigh(h)
    def wait(t):return (v*np.exp(-1j*w*t))@dagger(v)
    block=np.linalg.matrix_power(wait(1),m)@np.linalg.matrix_power(wait(r),n)
    gate=block@np.kron(X,I)@block
    perfect=np.kron(I,q@X@dagger(q))
    err=min(np.linalg.norm(gate-phase*perfect,ord=2) for phase in [1j,-1j])
    assert err<.00002578 and abs(err-error)<1e-9
    print('Direct worst-case vector error up to common phase %.9f'%err)
    false=wait(m+n)@np.kron(X,I)@wait(m+n)
    assert abs(np.trace(dagger(perfect)@false)/4)<.9
    print('If the two waits are counted as equal, target overlap %.5f'%
          abs(np.trace(dagger(perfect)@false)/4))
if __name__=='__main__':test()
