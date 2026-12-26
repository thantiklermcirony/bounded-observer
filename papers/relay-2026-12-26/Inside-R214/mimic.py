"""Fit an exactly different dynamical model at 32 sites and test the 33rd."""
from fractions import Fraction as F
from math import prod,log10
from jets import A,B,Random,np,forward,traces

def fit(data):
    x,y=zip(*data)
    assert len(set(x))==len(x)
    radius=1+max(map(abs,x))
    weights=[F(yy,prod(xx-a for a in x if a!=xx)) for xx,yy in data]
    def force(t):
        # Polynomial of degree 2N+1 with positive leading term.
        return (sum(w*prod(t-a for a in x if a!=xx) for xx,w in zip(x,weights))
               +F(t,radius)*prod(F(t-a,radius)**2 for a in x))
    assert all(force(xx)==yy for xx,yy in data)
    return force

def demo():
    # The variation in visible amplitude separates the interpolation labels.
    rng=Random(418)
    u,v=traces(33,rng),traces(33,rng)
    u[0][:]=np.arange(1,34)
    f,d,h,t,w=forward(A,B,2,u,v)
    # The rival gives BOTH fields the ordinary unit speed with no tilt.
    a=b=np.diag([1,-1,-1,-1])
    Pu=np.einsum('ij,nij->n',a,h)
    Qu=np.einsum('ij,nij->n',b,h)
    PQu=np.einsum('ij,kl,nijkl->n',a,b,w)
    k=1
    while len(set((-Pu-k*f)[:32]))<32:
        k+=1
    data=[(int(x),int(y)) for x,y in zip(-Pu-k*f,PQu+k*Qu-f)]
    assert len(set(-Pu-k*f))==33
    f32=fit(data[:32])
    x,y=data[-1]
    error=f32(x)-y
    assert error
    print('Different cones replaced with unit cones. a =',k)
    print('32 exact matches. Potential degree 66. Positive leading hidden term.')
    print('Held-out site, hidden coordinate',x,'required force',y)
    print('Nonzero absolute residual, log10 %.3f'%(log10(abs(error.numerator))-log10(error.denominator)))
    f33=fit(data)
    assert f33(x)==y
    print('Refitting raises potential degree to 68. 33 exact matches.')
    print('Values computed on integers and rational numbers. Log shown to three places.')
    return data,f32,f33

if __name__=='__main__':
    demo()
