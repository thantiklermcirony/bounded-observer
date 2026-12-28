"""R329. Finite-error variance and fractional readings. NumPy only."""
from math import pi,sqrt
import numpy as np
def nodes(p):
    return 2*pi*(np.arange(p)-(p-1)/2)/p
def fourier(p):
    z=nodes(p)
    k=np.arange(1,p)
    E=np.exp(-1j*np.outer(k,z))
    C=E@(z*z)/p
    S=E@(2*z)/p
    a=2*((p-k)*C-1j*S)/p
    assert abs(a.imag).max()<1e-11
    coeff=np.r_[np.mean(z*z),a.real]
    assert np.max(abs(np.cos(np.outer(z,np.arange(p)))@coeff-z*z))<1e-9
    assert np.max(abs(-np.sin(np.outer(z,np.arange(p)))@(np.arange(p)*coeff)-2*z))<1e-9
    return coeff
def polynomial_check(p):
    z=nodes(p)
    s=np.linspace(-3*pi,3*pi,8001)
    coeff=fourier(p)
    gap=s**2-np.cos(s[:,None]*np.arange(p))@coeff
    expr=1-(-1)**(p-1)*np.cos(p*s)
    d2=np.min((s[:,None]-z)**2,axis=1)
    assert min(gap-2*expr/p**3)>-1e-8
    assert min(pi*pi*p/4*gap-d2)>-1e-7
    coeff0=-sum(coeff)/2 if p%2==0 else (2+np.dot(np.arange(p)**2,coeff))/p**2
    q,w=np.polynomial.legendre.leggauss(96)
    x=(q+1)*13
    integ=52/p**2*np.dot(w,x*np.tanh(x/p)/np.cosh(x)**2)
    assert abs(coeff0-integ)<1e-10,(p,coeff0,integ)
    assert coeff0*p**3>=2-1e-6
    return coeff0*p**3
def coef(p,s):
    return np.exp(-1j*np.outer(s-np.arange(p),nodes(p))).mean(axis=1)
def certify(word,errors,V,s,symbol):
    """Here len(word) equals its least period. All errors are joint upper bounds."""
    p=len(word)
    d=np.array([0.]+[min(sqrt(errors[i])+sqrt(errors[i+h])
             for i in range(p-h) if word[i]!=word[i+h]) for h in range(1,p)])
    d=np.minimum(d,1.0)
    a=fourier(p)
    gap=V-a[0]+np.dot(abs(a),d)
    assert gap>=-2e-10,(word,errors,V,d,a,gap)
    c=abs(coef(p,s))
    chosen=[i for i in range(p) if word[i]==symbol]
    ideal=sum(c[i]**2 for i in chosen)
    cross=2*sum(c[i]*c[j]*d[j-i] for i in chosen for j in chosen if j>i)
    lip=c@abs(np.arange(p)-s)
    allowance=lip*sqrt(pi*pi*p/4*max(0.,gap))+c@np.sqrt(errors)+sqrt(cross)
    return ideal,max(0.,sqrt(ideal)-allowance)**2,min(1.,sqrt(ideal)+allowance)**2
def matrix_test(w,noise,s,rng):
    p=len(w)
    F=np.exp(1j*np.outer(np.arange(p),nodes(p)))/sqrt(p)
    X=rng.normal(size=(p,p))+1j*rng.normal(size=(p,p))
    G=F@np.diag(nodes(p))@F.conj().T + noise*(X+X.conj().T)/sqrt(p)
    E,V=np.linalg.eigh(G)
    psi=V[0,:].conj()
    mu=abs(psi)**2@E
    var=abs(psi)**2@(E-mu)**2
    def read(t,a):
        v=V@(np.exp(-1j*t*E)*psi)
        return sum(abs(v[j])**2 for j in range(p) if w[j]==a)
    errs=[sum(read(j,b) for b in sorted(set(w)) if b!=a) for j,a in enumerate(w)]
    count=0
    for a in sorted(set(w)):
        ideal,lo,hi=certify(w,errs,var,s,a)
        assert lo-1e-6<=read(s,a)<=hi+1e-6
        if hi-lo<.9:count+=1
    return count
if __name__=='__main__':
    ratio=[polynomial_check(p) for p in range(2,41)]
    print("39 grids of 8001 frequencies and integral comparisons passed.")
    print("Range of p^3 times divided-difference constant %.6f to %.6f"%(min(ratio),max(ratio)))
    rng=np.random.default_rng(329)
    informative=total=0
    for w in ("01","001","012","01112","00000111","012232"):
        for scale in (1e-7,1e-5,.001,.01,.1,1,10):
            for _ in range(50):
                total+=len(set(w))
                informative+=matrix_test(w,scale,rng.uniform(0,len(w)),rng)
    print(total,"probability checks passed;",informative,"intervals narrower than 0.9.")
    print("001, half tick: per-label allowance, variance excess, ideal, low, high.")
    for e,v in [(0,0),(0,.001),(1e-8,.001),(1e-6,.001),(1e-5,.001),(1e-4,.001)]:
        print(e,v,*("%.6f"%b for b in certify('001',[e]*3,8*pi*pi/27+v,.5,'1')))
