"""R237 decision thresholds, finite mode bounds and compression regressions."""
import math as m
import numpy as np

def known(b):
    return (1+m.sqrt(-m.expm1(-b)))/2

def hidden(b):
    return 1-m.exp(-b)/2

def gram(b):
    # Columns are |+,0>, |-,0>, |0,+>, |0,->. b = twice the occupation.
    a,c=m.exp(-b),m.exp(-b/2)
    return np.array([[1,a,c,c],[a,1,c,c],[c,c,1,a],[c,c,a,1]])

def cols(g):
    vals,vecs=np.linalg.eigh(g)
    assert vals.min()>-2e-12
    return np.sqrt(np.maximum(0,vals))[:,None]*vecs.T

def score(x,weights):
    return .5+np.abs(np.linalg.eigvalsh((x*np.array(weights))@x.T)).sum()/4

for j in range(1,129):
    b=j/16
    z=cols(gram(b))
    assert abs(score(z,[1,0,-1,0])-known(b))<2e-12
    assert abs(score(z,[.5,.5,-.5,-.5])-hidden(b))<2e-12
    assert known(b)>hidden(b)
    x=cols(gram(b/3))
    y=cols(gram(2*b/3))
    xy=np.stack([np.kron(x[:,i],y[:,i]) for i in range(4)],axis=1)
    assert np.max(np.abs(xy.T@xy-z.T@z))<3e-12
    assert abs(score(xy,[.5,.5,-.5,-.5])-hidden(b))<2e-12
print("128 four-state Gram matrices, both decision curves and two-block mergers checked.")
for j in range(1,33):
    b=j/4
    r=m.sqrt(b/2)
    a=np.array([m.exp(-b/4)*r**n/m.sqrt(m.factorial(n)) for n in range(51)])
    a0=np.zeros(101)
    a0[0]=a[0]
    u=np.r_[0,a[1:],np.zeros(50)]
    v=np.r_[np.zeros(51),a[1:]]
    par=(-1.)**np.arange(101)
    x=np.stack([a0+u,a0+par*u,a0+v,a0+par*v],axis=1)
    assert np.max(abs(x.T@x-gram(b)))<5e-14
    assert abs(score(x,[.5,.5,-.5,-.5])-hidden(b))<2e-12
print("32 independent number-basis checks up to 50 excitations in the active species.")
c=2*m.pi**2
r0=m.sqrt(m.log(4/3)/c)
r1=m.sqrt(m.log(2)/c)
assert abs(known(c*r0*r0)-.75)<1e-14 and abs(hidden(c*r1*r1)-.75)<1e-14
print("A=hbar=1. Time divided by sqrt(N), 75 percent, known %.9f hidden %.9f ratio %.9f"%(r0,r1,r1/r0))
print("Single deadline T=1. Upper bounds only. A=m=hbar=1, transverse side > 2.")
print("N       known       hidden")
for n in [8,32,128,512,2048,8192,32768]:
    b=c/m.hypot(n,1)
    print("%-6d  %.8f  %.8f"%(n,known(b),hidden(b)))
print("Mode bounds at T=0.2 sqrt(N). Assume a routing margin 10(k+T/k+1) suffices.")
print("log2 N  known lower upper  hidden lower upper  loss")
for j in [24,32,40,48,56,64,72,80]:
    n=2**j
    T=.2*m.sqrt(n)
    k=2**m.floor(m.log2(T)/2)
    radius=max(0,T-10*(k+T/k+1)-m.sqrt(2)*k)
    M=m.pi*radius**2  # area bound below the full-cell count
    d=1/m.sqrt(n)
    a2=(1-d)**4/(1-4*d/3)**2
    D=4/(d*(1-4*d/3))
    loss=m.sqrt(m.pi*T*T*D/(4*(n*n+1)))
    bout=c*T*T/m.hypot(n,1)
    bin_=2*m.pi*M*a2/m.hypot(n,1)
    assert 0<=bin_<=bout
    print("%3d   %.6f %.6f    %.6f %.6f   %.7f"%(j,max(.5,known(bin_)-loss),known(bout),
          max(.5,hidden(bin_)-loss),hidden(bout),loss))
assert bout-bin_<.0002 and loss<.00001

# Dense real covariance tests, projecting onto nonorthogonal test spans.
rng=np.random.default_rng(237)
for n in range(2,15):
    u=rng.standard_normal((n,n-1))
    d=rng.standard_normal(n)
    w=np.linalg.lstsq(u,d,rcond=None)[0]
    v=u@w
    assert np.max(abs((v-d)@u))<2e-12
    assert abs((d@v)**2/(v@v)-v@v)<2e-12
    for a in rng.normal(size=(20,n-1)):
        x=u@a
        assert (x@d)**2 <= (x@x)*(v@v)+1e-10
print("13 minimum completions, 260 test directions, all checks passed.")
