"""Small elastic comparisons, opposite-sign directions, and detector resource estimates."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import math
import numpy as np

rng=np.random.default_rng(1200)
I=np.eye(3)
def pair(p,d,t):
    l=p-t*d; h=p+t*d
    return l,h
def direction():
    x=rng.normal(size=3)
    return x/np.linalg.norm(x)
def unit(v):
    return np.r_[1.,v]/math.sqrt(1-v@v)
def contrast(a,b):
    # Stable cosh(chi)-1 using the squared chord on the unit hyperboloid.
    t=unit(a)-unit(b)
    w=(t[1:]@t[1:]-t[0]**2)/2
    s=math.sqrt(w*(2+w))/(1+w)
    return math.atanh(s)/s-1 if s>1e-3 else s*s*(1/3+s*s*(1/5+s*s/7))

def law(p,m,k):
    e=math.sqrt(m*m+p@p)
    return e+k*(p@p)/2, p/e+k*p, (I-np.outer(p,p)/e**2)/e+k*I

def match(p,d,x,m,k):
    left,right=0.,1.
    for _ in range(50):
        t=(left+right)/2
        a,b=pair(p,d,t)
        diff=law(a,m,k)[0]+law(b,m,k)[0]-2*law(p,m,k)[0]
        if diff<x:left=t
        else:right=t
    a,b=pair(p,d,t)
    assert np.linalg.norm(a+b-2*p)<1.e-13 and abs(diff-x)<1e-13
    return contrast(law(a,m,k)[1],law(b,m,k)[1])

def leading(p,d,m,k):
    _,v,H=law(p,m,k)
    g2=1/(1-v@v)
    u=H@d
    return (4/3)*g2*(u@u+g2*(v@u)**2)/(d@u)

# sqrt law has direction-independent coefficient, and exact finite contrasts agree.
for _ in range(250):
    p=direction()*rng.uniform(.01,.85); m=rng.uniform(.8,1.4)
    x=rng.uniform(.0001,.08)
    a,b=direction(),direction()
    l=match(p,a,x,m,0)
    r=match(p,b,x,m,0)
    assert abs(l-r)<1e-12
    v=law(p,m,0)[1]
    assert abs(leading(p,a,m,0)-4/(3*m*math.sqrt(1-v@v)))<1.e-12
print("250 matched elastic pairs gave the same normalized contrast for the square-root law.")
# Equality of the two total generators is insufficient in the alternative.
for _ in range(150):
    p=direction()*rng.uniform(.02,.75); d=direction()
    m=rng.uniform(.9,1.5); k=rng.uniform(.02,.25)
    y=match(p,d,1e-6,m,k)/1.e-6
    assert abs(y/leading(p,d,m,k)-1)<3e-6
print("150 perturbed laws matched the leading formula at small excess.")
p=np.array([.65,0,0])
print("Perturbation 0.20. Excess, axial contrast, transverse contrast, ratio.")
errors=[]
for z in (.01,.001,.0001,.00001,.000001):
    a=match(p,I[0],z,1,.2); b=match(p,I[1],z,1,.2)
    errors.append(abs(a/b-leading(p,I[0],1,.2)/leading(p,I[1],1,.2)))
    print(f'{z:.6f}  {a:.9f}  {b:.9f}  {a/b:.6f}')
assert errors[-1]<1e-5 and all(.08 < b/a <.12 for a,b in zip(errors,errors[1:]))
# Six tests of a common directional ratio select the whole form.
for _ in range(240):
    A=rng.normal(size=(3,3))
    H=A@A.T+.3*I
    B=rng.normal(size=(3,3))
    G=B@B.T+.1*I
    R=H@G@H
    lam=R[0,0]/H[0,0]
    D=R-lam*H
    tol=max(abs(d@D@d)/(d@H@d) for d in [*I,I[0]+I[1],I[0]+I[2],I[1]+I[2]])
    # Coarse factor: each off-diagonal <= 2*tol*||H||, each diagonal <= tol*||H||.
    assert np.linalg.norm(D,ord=2)<=5*tol*np.linalg.norm(H,ord=2)+1e-12
print("240 tests of the six-direction polarization bound passed.")
# A fixed hidden record must pass through a single channel. A unitary on a
# pair of tagged modes need not be a channel on one randomly selected member.
for _ in range(200):
    a,b=rng.uniform(.05,1.5,size=2)
    v=np.array([math.cos(a), math.sin(a)])
    w=np.array([math.cos(b), math.sin(b)])
    c=math.atan2(w[1],w[0])-math.atan2(v[1],v[0])
    U=np.array([[math.cos(c),-math.sin(c)],[math.sin(c),math.cos(c)]])
    assert np.linalg.norm(U@v-w)<1e-12
    assert abs(abs(v[0])**2-abs(w[0])**2)>1e-10
print("200 controlled rotations preserved full reversibility but changed the two-record overlap.")
gap=(.42910-.35862)/2
N=math.floor(2*math.log(4/.05)/gap**2)+1
print('Independent swaps per setting for two-sided 95% sign guarantee in the ideal example:',N)
