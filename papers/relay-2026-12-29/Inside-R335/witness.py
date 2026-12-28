"""R335 finite witnesses. Standard library only. Asserted comparisons use rationals."""
from fractions import Fraction as F
from itertools import product
from angles import angle, sqrt_bounds, cumulative

def tangent(t):
    t = F(t)
    return angle(F(1),t,t,F(1)),angle(t,F(1),F(1),F(1))

def value(q):
    # monotone increasing on [0,1/4]
    a,b = sqrt_bounds(3*q*(1-q))
    return F(1,2)-q+a,F(1,2)-q+b

def bracket(t):
    z,v=tangent(t)
    assert 0<v[0]<=v[1]<=F(1,4)
    return 2*z[0]-1-value(v[1])[1],2*z[1]-1-value(v[0])[0]

def interval(ab):
    k=10**12
    return '['+str(ab[0]*k//1)+','+str(-((-ab[1]*k)//1))+']/10^12'

def ties():
    n=0
    for r in product(range(6),repeat=6):
        L,S=r[:3],r[3:]
        signs={(i,j):(S[i]>L[j])-(S[i]<L[j]) for i in range(3) for j in range(3) if i!=j}
        x=[signs[i,(i+1)%3] for i in range(3)]
        y=[signs[(i+2)%3,(i+1)%3] for i in range(3)]
        zeros=sum(v==0 for v in signs.values())
        for k in (0,1):
            piv,other=(S,L) if k else (L,S)
            hit=union=dot=0
            for i in range(3):
                p=i if k else (i+1)%3
                a,b=[other[j] for j in range(3) if j!=p]
                mid=min(a,b)<piv[p]<max(a,b)
                tie=piv[p] in (a,b)
                assert x[i]*y[(i+k)%3]==1-2*mid-tie
                hit+=mid
                union+=tie
                dot+=x[i]*y[(i+k)%3]
            assert zeros<=2*union<=2*zeros
            assert dot==3-2*hit-union
        n+=1
    print(n,'assignments including every weak order passed the two adjacency and tie checks.')

def main():
    ties()
    for t,sign in ((F('36.732260'),-1),(F('36.732261'),1)):
        lo,hi=bracket(t)
        assert hi<0 if sign<0 else lo>0
        print('optimized cycle residual at',t,interval((lo,hi)))
    z,v=tangent(37)
    gap=11*(1-2*v[1])+4*(2*z[0]-1)-sqrt_bounds(F(181))[1]
    assert gap>F(67,10000)
    print('t=37 strict-rank cycle violation with weights 11,4 exceeds 0.0067.')
    z,v=tangent(512)
    w=((1+z[0]-v[1])/2,(1+z[1]-v[0])/2)
    p,q=F(933013,10**6),F(9795,10000)
    assert (2+sqrt_bounds(F(3))[1])/4 < p < q < w[0]
    assert (q-p)/(1-p)>F(69,100)
    print('I=1 t=512 Z',interval(z),'V',interval(v),'W',interval(w))
    print('weight outside isolated model > 69% in the stated convex mixture.')
    fp=cumulative(1000,p,range(961,1001))
    fn=cumulative(1000,q,range(961))
    assert fp<F(97,10**6) and fn<F(74,10**6)
    print('fixed 961/1000. Conservative tails under ceiling and target',interval((fp,fp)),interval((fn,fn)))
    print('No experimental data.')

if __name__=='__main__':
    main()
