"""Interactive model tables for Cycle.md and Robust.md."""
from math import sqrt, acos, cos, sin, pi


def combine(p,q):
    return p*q/((1-p)*(1-q)+p*q)


def samples():
    half=[0.225,0.3375,0.05625]
    pred=[combine(a,a) for a in half]
    a,b,c=pred
    L=4*(b-a)+a+c
    d=(L-sqrt(L*L-12*((b-a)**2-a*c)))/6
    assert 0.032589503321<d<0.032589503322
    rows=[]
    for i in range(151):
        v=d*i/100
        p,q=a+v,b-v
        theta=acos(q/(2*p)-1)
        h=p/(1-q/(4*p))
        assert 0 <= h <= .25
        probs=[h*sin(theta*k/2)**2 for k in (1,2,3)]
        assert abs(probs[2]-(p-q)**2/p)<1e-12
        gaps=[abs(x-y) for x,y in zip(probs,pred)]
        assert max(gaps)>=d-1.e-13
        rows.append([v,theta,h,*probs,*gaps,max(gaps)])
    assert abs(rows[100][-1]-d)<1.e-13
    angles=[]
    for i in range(121):
        # t spaced in twentieths from zero to six contacts.
        mult=sin(i*pi/60)**2/.75
        outer,inner,large=mult/8,mult/4,mult/22
        pred2=combine(outer,inner)
        if i%20==0:
            assert abs(pred2-large)<1.e-14
            large=pred2=0. if i%60==0 else 1/22
        angles.append([large,pred2])
    return dict(pred=pred,rows=rows,angles=angles)
