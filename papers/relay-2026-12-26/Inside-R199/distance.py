"""Angular integral, shell overlap calibration and a test with no known spatial axes."""
import numpy as np
from math import cosh,sinh,tanh,acosh,exp,log,atanh
rng=np.random.default_rng(199)
def f(x):
    if x<1e-3:return x*x*(1/3-x*x*(1/45-2*x*x/945))
    return x/tanh(x)-1

def recover(y):
    assert 2<y<4
    l,r=.00001,50
    for _ in range(65):
        x=(l+r)/2
        if f(2*x)/f(x)>y:l=x
        else:r=x
    return (l+r)/2
def inv(y):
    l,r=0.,1+y
    for _ in range(65):
        x=(l+r)/2
        if f(x)<y:l=x
        else:r=x
    return (l+r)/2

def dist(v,w):
    return acosh(max(1,(1-v@w)/np.sqrt((1-v@v)*(1-w@w))))
def points(n):
    z,w=np.polynomial.legendre.leggauss(n)
    rad=np.sqrt(1-z*z)
    phi=np.pi*np.arange(2*n)/n
    x=np.outer(rad,np.cos(phi))
    y=np.outer(rad,np.sin(phi))
    return np.stack([x,y,np.broadcast_to(z[:,None],x.shape)],-1).reshape(-1,3),np.repeat(w,2*n)/(8*n)
def randv(maximum=.85):
    a=rng.standard_normal(3)
    return a/np.linalg.norm(a)*rng.uniform(.04,maximum)
def integrate(v,w,u,t):
    y=v/(1-u@v)[:,None]-w/(1-u@w)[:,None]
    return t@(np.sum(y*y,axis=1)-np.sum(u*y,axis=1)**2)

nodes,weights=points(60)
for _ in range(120):
    v,w=randv(),randv()
    x=dist(v,w)
    assert abs(integrate(v,w,nodes,weights)-f(x))<1.e-10
    # A common boost changes both velocity triples, but keeps their relative distance.
    boost=randv(.6)
    h=1/np.sqrt(1-boost@boost)
    def transform(v):
        return (v+((h-1)*(v@boost)/(boost@boost)-h)*boost)/(h*(1-boost@v))
    assert abs(dist(transform(v),transform(w))-x)<1.e-11
print('120 non-collinear angular integrals matched the relative rapidity. Common boosts checked.')

tested=0
for _ in range(180):
    x=rng.uniform(.15,1.6)
    strength=rng.uniform(.15,3)
    offset=rng.uniform(-.7,.7)
    V=[np.array([tanh(offset+j*x),0.,0.]) for j in [-1,0,1]]
    A,H,T=[-log(exp(-strength*f(dist(V[i],V[j])))) for i,j in [(0,1),(1,2),(0,2)]]
    assert abs(A-H)<1e-12
    xx=recover(T/A)
    k=A/f(xx)
    assert abs(xx-x)<1e-10 and abs(k-strength)<1e-9
    P=[randv(.6) for _ in range(6)]
    gram=np.eye(6)
    for i in range(6):
        for j in range(i):
            y=-log(exp(-strength*f(dist(P[i],P[j]))))
            gram[i,j]=gram[j,i]=cosh(inv(y/k))
    eig=np.linalg.eigvalsh(gram)
    assert abs(eig[3])<1e-7 and abs(eig[4])<1e-7 and eig[5]>0 and eig[2]<0
    # Four independent anchors predict the withheld comparison.
    U=np.array([np.r_[1.,p]/np.sqrt(1-p@p) for p in P[:4]])
    if np.linalg.cond(U)<100:
        tested+=1
        g=gram[:4,:4]
        assert abs(gram[4,:4]@np.linalg.solve(g,gram[:4,5])-gram[4,5])<1e-7
assert tested>100
print(f'{tested} well-conditioned sets of anchors predicted the withheld comparison.')
print('180 unknown couplings and collinear spacings recovered. Six-record Gram checks passed.')
for x in (.05,.5,1.,2.):
    y=f(2*x)/f(x)
    dy=(f(2*(x+1e-5))/f(x+1e-5)-f(2*(x-1e-5))/f(x-1e-5))/2e-5
    assert dy<0
    print(f'Spacing {x:.2f}. Ratio {y:.7f}. Absolute spacing sensitivity to ratio error {1/abs(dy):.3f}.')
# Same two triples of velocities, same leading field record, different ordinary differences.
print('Equal increments 0.5 in rapidity. Ordinary differences %.6f and %.6f.'%(tanh(.5),tanh(1.)-tanh(.5)))
