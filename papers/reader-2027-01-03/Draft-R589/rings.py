"""Single-excitation thermal slopes and record transport. NumPy, no input data."""
from itertools import combinations
import numpy as np
from math import factorial,pi,sin,cos,exp

def F(h,beta):
    return -np.log(np.exp(-beta*np.linalg.eigvalsh(h)).sum())/beta
def gibbs(h,beta):
    e,v=np.linalg.eigh(h)
    w=np.exp(-beta*e)
    return (v*(w/w.sum()))@v.conj().T
def current(h,beta):
    return -2*(h*gibbs(h,beta).T).imag
def twist(h,angle,i=0,j=1):
    g=h.copy()
    g[i,j]*=np.exp(1j*angle)
    g[j,i]=g[i,j].conjugate()
    return g
def u(h,t):
    e,v=np.linalg.eigh(h)
    return (v*np.exp(-1j*t*e))@v.conj().T
def circulation(h,t):
    p=abs(u(h,t))**2
    return abs(p-p.T).max()
def cycle(n,phi,rng):
    h=np.diag(rng.uniform(-.6,.6,n)).astype(complex)
    for i in range(n):
        j=(i+1)%n
        h[j,i]=h[i,j]=rng.uniform(.5,1.5)
    return twist(h,phi)

def main():
    rng=np.random.default_rng(90013)
    count=0
    for n in range(3,10):
        for phi in (0.,.51,-1.42,pi,2.03):
            for beta in (.85,1.4,1.9):
                h=cycle(n,phi,rng)
                jf=current(h,beta)[0,1]
                step=1.e-5
                finite=(F(twist(h,step),beta)-F(twist(h,-step),beta))/(2*step)
                assert abs(finite-jf)<2e-9
                e=np.linalg.eigvalsh(h)
                P=np.prod([h[i,(i+1)%n] for i in range(n)])
                factor=2*beta**(n-1)*P.imag/factorial(n)
                if abs(sin(phi))>1e-6:
                    rate=jf/((-1)**n*factor)
                    assert exp(-np.ptp(e))**beta<=rate<=exp(np.ptp(e))**beta
                else:
                    assert abs(jf)<1.e-12
                assert np.max(abs(np.array([current(h,beta)[j,(j+1)%n] for j in range(n)])-jf))<1e-12
                count+=1
    print(count,'rings checked at one temperature each, 3 to 9 sites, derivative and sign bounds')
    # Complex Hadamard amplitudes. H squared is I. A subring reveals the phase.
    j=np.arange(4)
    A=(1j)**np.outer(j,j)/2
    O=np.zeros_like(A)
    H=np.block([[O,A],[A.conj().T,O]])
    assert np.allclose(H@H,np.eye(8))
    ring=H[np.ix_([0,4,1,5],[0,4,1,5])]
    slopes=[np.max(abs(current(H,b))) for b in (.1,1.,2.,5.)]
    assert max(slopes)<1e-12
    print('Whole 8-level graph at four temperatures: all edge slopes below 1e-12')
    print('Induced square slope %.10f'%current(ring,1.)[0,1])
    assert abs(current(ring,1.)[0,1])>.001
    biased=H+np.diag(np.arange(8)**2*.1)
    assert circulation(H,1.2)<1e-12
    print('Bias restored slope magnitude %.8f and one-time probability asymmetry %.8f'%(
       abs(current(biased,1.)).max(),circulation(biased,1.2)))
    assert circulation(biased,1.2)>.001
    real=rng.normal(size=(10,10))
    real=real+real.T
    v=np.exp(1j*rng.random(10)*2*pi)
    H=v[:,None]*real*v.conj()
    tests=0
    for _ in range(100):
        products=[np.diag(rng.integers(0,2,10))]
        for j in range(5):
            products.extend([u(H,rng.uniform(.1,2)),np.diag(rng.integers(0,2,10))])
        f=np.linalg.multi_dot(products)
        r=np.linalg.multi_dot(products[::-1])
        assert np.max(abs(abs(f)-abs(r.T)))<1.e-11
        tests+=1
    print(tests,'coherent histories agree on reversal in the diagonal real gauge')
    h=np.array([[0,-1j,1j],[1j,0,-1],[-1j,-1,0]],complex)
    h=twist(h,pi/2)
    J=abs(current(h,1.)).max()
    print('Gibbs triangle with nonzero slope %.8f and direction gap %.8f'%(J,circulation(h,.7)))
    assert J>.01 and circulation(h,.7)>.01

if __name__=='__main__':main()
