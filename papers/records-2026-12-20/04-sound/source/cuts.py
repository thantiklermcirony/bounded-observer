"""Exact finite checks of the tilt test and the splice bound."""
from fractions import Fraction as F
from itertools import product
from random import Random


def boost(h,v,g,u,e,j,p):
    return (h*(g+v*u),h*(u+v*g),h*h*(e-2*v*j+v*v*p),
            h*h*((1+v*v)*j-v*(e+p)),h*h*(p-2*v*j+v*v*e))


def frames():
    rand=Random(412)
    hits=0
    for _ in range(800):
        v=rand.choice([F(3,5),F(-5,13),F(8,17)])
        h={F(3,5):F(5,4),F(-5,13):F(13,12),F(8,17):F(17,15)}[v]
        q=[F(rand.randrange(-6,9),10) for i in range(5)]
        g,u,e,j,p=q
        gp,up,ep,jp,pp=boost(h,v,*q)
        assert boost(h,-v,gp,up,ep,jp,pp)==tuple(q)
        z=F(1,100)
        R=g*e+u*j
        T=-u*p-g*j
        assert gp*ep+up*jp==h*(R+v*T)
        assert h*(R+v*(T+z))-(gp*ep+up*jp)==h*v*z
        # Transverse pressure can preserve the rest density as a scalar.
        gp,up,ep,jp,pp=boost(h,v,g,u,e,0,p)
        assert ep-pp+p==e
        if u*(e+p): hits+=1
    print('800 rational frame checks. Transverse alternative disagrees on work in',hits)


def splices(r):
    # For all 2^(2r) input words. The residual is scaled by hD.
    best=0
    for x in product([0,1],repeat=2*r):
        own=[-z for z in x[:r]]+list(x[r:])
        Y=list(x[r:])+[-z for z in x[:r]]
        Fv=[v-u for v,u in zip(Y,own)]
        assert sum(Fv)==0
        peak=max(abs(sum(Fv[:k])) for k in range(len(x)+1))
        assert peak<=2*r
        best=max(best,peak)
    assert best==2*r
    print("radius",r,"words",4**r,"max prefix in hD units",best)


def delay():
    # y_i = (s_i(previous) - s_{i-1}(previous))/h, zero ghost transfers.
    # With a shared delay, the fresh cross moment vanishes and the lagged
    # response scales as 1/h. Every cut before the last reads its delayed s.
    for J in (16,64,256,1024):
        h=F(1,J)
        peak=F(0)
        current=F(0)
        lagged=F(0)
        for old,fresh in product((-1,1),repeat=2):
            s=[0,old,0,0]
            y=[(s[i+1]-s[i])/h for i in range(3)]
            assert sum(y)==0
            peak=max(peak,abs(h*y[0]))
            current+=fresh*y[1]/4
            lagged+=old*y[1]/4
        print('J',J,'instant and lagged moments',current,lagged,'peak prefix',peak)
        assert current==0 and lagged==-J and peak==1


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    frames()
    for r in range(1,8): splices(r)
    delay()
    print('PASS  Scope and sharpness of two separate closure conditions.')
