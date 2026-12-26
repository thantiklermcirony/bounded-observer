"""Deadline, normalization and bandwidth. Dimensionless tests, no fitted data."""
import mpmath as mp
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.special import hyp1f1

def response(n,z):
    """Leading factor A_n from an independent confluent hypergeometric integral."""
    k=2*n
    def amp(x):
        return x**(k+1)*z/(k+1)*hyp1f1(1,k+2,-z*x)
    return (2*k+1)*quad(lambda x:amp(x)**2,0.,1.,epsabs=1e-22)[0]

def test():
    mp.mp.dps=85
    kappa=mp.mpf('1.4')
    def inner(a,b):
        return mp.fsum(aa*mp.fsum(bb/(i+j+1) for j,bb in enumerate(b) if bb)
                       for i,aa in enumerate(a) if aa)
    def run(n,T,z=None):
        # Real phase-rotated coefficients on x in [0,1]. Include sqrt(T).
        length=55 if z is None or z<=1 else 150
        g=[mp.mpf(7+i)/10 for i in range(1,n+1)]
        B=None if z is None else z/T
        def evolve(b):
            links=g[:-1]+[b*g[-1]]
            if B is not None:links=[mp.sqrt(kappa*B/2)]+links
            damping=kappa/2 if B is None else B
            l=len(links)+1
            v=[mp.mpf(int(i==int(B is not None))) for i in range(l)]
            state=v.copy()
            amp=[v[0]]
            for j in range(1,length):
                dv=[-damping*v[0]]+[mp.mpf(0)]*(l-1)
                for i,w in enumerate(links):
                    dv[i]-=w*v[i+1]
                    dv[i+1]+=w*v[i]
                v=[q*T/j for q in dv]
                state=[a+c for a,c in zip(state,v)]
                amp.append(v[0])
            a=[q*mp.sqrt(2*damping*T) for q in amp]
            assert abs(inner(a,a)+mp.fsum(q*q for q in state)-1)<mp.mpf('1e-45')
            return a
        f0,f1=evolve(0),evolve(1)
        df=[a-b for a,b in zip(f1,f0)]
        assert next(i for i,x in enumerate(df) if x)==2*n+int(B is not None)
        d=inner(df,df)
        p0,p1=inner(f0,f0),inner(f1,f1)
        eta=(p1-p0)**2/(2*(p0+p1)*d)
        C=kappa*mp.fprod(g)**4/mp.factorial(2*n)**2/(4*n+1)
        assert 0<d<C*T**(4*n+1)
        if z is None:
            def slot(b):
                H=mp.zeros(n+2)
                for i,q in enumerate([1]+g):
                    H[i,i+1]=H[i+1,i]=q*(b if i==n else 1)
                return (mp.expm(-mp.j*T*H))[0,1]
            stored=abs(slot(1)-slot(0))**2
            ratio=stored*mp.factorial(2*n+1)**2/mp.fprod(g)**4/T**(4*n+2)
            assert abs(ratio-1)<2*T**2
        return float(d),float(d/(C*T**(4*n+1))),float(eta)
    print('Direct port, columns n, d^2/leading, eta, half-time ratio')
    T=mp.mpf('0.0001')
    for n in range(1,5):
        d,r,e=run(n,T)
        half=run(n,T/2)[0]
        assert abs(1-r)<2*T and abs(e-(4*n+1)/(2*n+1)**2)<2*T
        assert abs(d/half/2**(4*n+1)-1)<2*T
        print(n,'%.8f %.8f %.4f'%(r,e,d/half))
    for z in (mp.mpf('0.01'),mp.mpf(1),mp.mpf(12)):
        _,q,_=run(2,T,z)
        a=response(2,float(z))
        print('Filter n=2, BT=%g, ratio %.8g, limit %.8g'%(float(z),q,a))
        assert abs(q/a-1)<2*T
    for n in (1,2,3):
        t=.65
        def f(b,x):
            w=np.arange(8,8+n)/10
            w[-1]*=b
            A=-1j*(np.diag(w,1)+np.diag(w,-1))
            A[0,0]=-.7
            return expm(x*A)[0,0].real
        direct=1.4*quad(lambda x:(f(1,x)-f(0,x))**2,0,t,epsabs=1e-22)[0]
        assert abs(direct/run(n,mp.mpf(str(t)))[0]-1)<2e-8
    print('Direct and stored echoes, contraction, finite rate and independent quadrature passed.')

if __name__=='__main__':test()
