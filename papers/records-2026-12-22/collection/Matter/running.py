"""One-loop stress test, with specified input window and sharp splitting bound.
No two-loop terms or implicit scale fits. Thresholds only for extra conjugate pairs.
"""
from itertools import product
from fractions import Fraction as Q
from math import pi,exp,log
A,S,ALPHA=127.930,.23122,.1187
def couplings(a,s,x):
    return .6*a*(1-s),a*s,1/x
def slopes(g):
    return Q(4*g,3)+Q(1,10),Q(4*g-22,3)+Q(1,6),Q(4*g-33,3)
def delta(q):return q[0]-q[1],q[1]-q[2]
B,C=delta(slopes(3))
def skew(v):
    x,y=delta(v)
    return B*y-C*x
def multiplet(d3,d2,y):
    return [Q(4,5)*d3*d2*y*y,Q(2,3)*d3*(d2==2),Q(2,3)*d2*(d3==3)]
c={'D':multiplet(3,1,Q(-1,3)),'L':multiplet(1,2,Q(1,2)),
   'Q':multiplet(3,2,Q(1,6)),'U':multiplet(3,1,Q(-2,3)),'E':multiplet(1,1,Q(1))}
def main():
    a=couplings(A,S,ALPHA)
    R=skew(a)
    print('inverse at Z',*[f'{v:.8f}' for v in a])
    print('slopes and differences',*slopes(3),B,C)
    assert all(delta(slopes(g))==(B,C) for g in range(3,6))
    print('log_crossings',*[f'{2*pi*v/w:.8f}' for v,w in zip(delta(a),[B,C])])
    print('no-threshold predicted alpha3 from 1,2',f'{1/(a[1]-C/B*(a[0]-a[1])):.8f}')
    print('R and 2piR',f'{R:.9f}',f'{2*pi*R:.9f}')
    ks={i:skew(d) for i,d in c.items()}
    for n,t in c.items():print(n,*t,ks[n])
    for fam in ['DL','QUE']:
        assert sum(ks[i] for i in fam)==0
        assert len(set(map(sum,zip(*(c[i] for i in fam)))))==1
    def spread(p,q,R):
        return 2*pi*R/(ks['L']*p+ks['Q']*q)
    print('g p q minimum_log_span mass_ratio log_common_scale_over_Z at_equal_span_extremum')
    for g in [3,4,5]:
        for p,q in product(range(5),range(2)):
            if 4*g+2*p+6*q+.5>=22 or p+q==0:continue
            r=spread(p,q,R)
            dv=[p*l+q*u for l,u in zip(c['L'],c['Q'])]
            logMu=(2*pi*(a[0]-a[1])-delta(dv)[0]*r)/B
            inv=[a[i]-(slopes(g)[i]*logMu+dv[i]*r)/(2*pi) for i in range(3)]
            assert max(inv)-min(inv)<1.e-11
            print(g,p,q,f'{r:.7f}',f'{exp(r):.3f}',f'{logMu:.7f}', 'inside' if r<=logMu else 'outside')
    # Construct an interior matching example for g=3,p=4,q=0.
    r=spread(4,0,R)
    logMu=(2*pi*(a[0]-a[1])-4*delta(c['L'])[0]*r)/B
    high=logMu-3.
    low=high-r
    assert low>0 and high<logMu
    values=[a[i]-(slopes(3)[i]*logMu+4*c['D'][i]*(logMu-high)+
                 4*c['L'][i]*(logMu-low))/(2*pi) for i in range(3)]
    assert min(values)>0 and max(values)-min(values)<1.e-10
    print('witness ln(L/Z) ln(D/Z) ln(mu/Z) common_alpha_inverse',*[f'{x:.8f}' for x in [low,high,logMu,values[0]]])
    # Local input box deliberately wider than reported errors. No joint confidence inference.
    v=[skew(couplings(a,s,x)) for a,s,x in product([127.85,128.01],[.23092,.23152],[.1137,.1237])]
    for x in (min(v),max(v)):
        print('box_R spread_factor',f'{x:.7f}',f'{exp(spread(4,0,x)):.2f}')
if __name__=='__main__':main()
