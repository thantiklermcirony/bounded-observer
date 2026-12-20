"""Two independent ways a mixed edge signal can survive.
Finite probability tables at a sequence of ball radii. All runs synthetic.
K=1 and G=1 in the units of the local contrast example.
"""
import math,csv
from itertools import product

def loss(t):
    # log(2) minus entropy of one bit with bias t, or information of two uniform correlated bits
    assert abs(t)<1
    return ((1+t)*math.log1p(t)+(1-t)*math.log1p(-t))/2

def mix(table):
    return table[1,1]-table[0,1]-table[1,0]+table[0,0]

def check(ell):
    # Critical shared correlation amplitude. y=M/R^3. epsilon=1.
    K=1.
    a=math.sqrt(6*K)
    b=-8*math.pi*K/a
    Y=[.04,.12]
    P=[.01,.03]
    target={}
    actual={}
    weak={}
    mutual={}
    for i,j in product((0,1),repeat=2):
        p,y=P[i],Y[j]
        target[i,j]=3*y*y+8*math.pi*(1-y)*p
        t=ell**2*(a*y+b*p)
        u=ell**2*math.sqrt(16*math.pi*K*p-b*b*p*p)
        prob={(x,z,h):(1+t*x*z)*(1+u*h)/8 for x,z,h in product((-1,1),repeat=3)}
        assert min(prob.values())>0 and abs(math.fsum(prob.values())-1)<1.e-14
        for x in (-1,1):
            for h in (-1,1):
                assert abs(prob[x,1,h]+prob[x,-1,h]-(1+u*h)/4)<1.e-15
            assert abs(sum(prob[w,x,h] for w,h in product((-1,1),repeat=2))-.5)<1.e-15
        actual[i,j]=(loss(t)+loss(u))/(K*ell**4)
        weak[i,j]=(loss(t*ell)+loss(u))/(K*ell**4)
        mutual[i,j]=loss(t)/(K*ell**4)
    assert abs(mix(actual)-mix(mutual))<1.e-12
    goal=-8*math.pi*(Y[1]-Y[0])*(P[1]-P[0])
    assert abs(mix(target)-goal)<1.e-14
    return dict(radius=ell,mixed_J_target=goal,mixed_J_actual=mix(actual),weaker_coupling=mix(weak),
            max_debit_error=max(abs(actual[k]-target[k]) for k in target))


def tilted(r,m,mode):
    # Direct static spherical curvature formulas, independent of the entropy calculation.
    q=m*m if mode=="quadratic" else 0
    a=1-2*m/r+q/r**2
    x=2*m/r**2-2*q/r**3
    xx=-4*m/r**3+6*q/r**4
    c,y=(a,x) if mode!="clock_only" else (1.,0.)
    g0=(1-c-r*y)/r**2
    g1=(c-1)/r**2+c*x/(r*a)
    g2=c*xx/(2*a)-c*x*x/(4*a*a)+x*y/(4*a)+c*x/(2*r*a)+y/(2*r)
    Qr=g0+g1
    Qt=g0+g2
    assert abs(Qr-c/r*(x/a-y/c))<1.e-14
    if mode!="clock_only":assert abs(Qt-2*q/r**4)<1.e-14
    # Hidden event probabilities with a finite nonuniform reference.
    # Encode each fixed-room signal by a different small bias.
    out=[]
    for tag,p in [("rest",-g0),("radial",g1),("transverse",g2)]:
        J=(g0+.36*p)/.64
        base=.25
        ell=.01
        dp=-ell**4*J/math.log(3)
        new=base+dp
        assert 0<new<1
        def entropy(t):return -t*math.log(t)-(1-t)*math.log1p(-t)
        Jread=(entropy(base)-entropy(new))/ell**4
        assert abs(Jread-J)<4.e-8
        out.append(dict(r=r,m=m,metric=mode,tilt=tag,J=J,Qr=Qr,Qt=Qt,bias=new,readout=Jread))
    return out

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    tests=[check(2**(-k)) for k in range(1,9)]
    for p in tests:print(*[f'{v:.9g}' for v in p.values()])
    assert abs(tests[-1]['weaker_coupling'])<1.e-6
    assert tests[-1]['max_debit_error']<1.e-8
    cases=[]
    for r in (3.,4.,8.,20.,100.):
        for mode in ("standard","clock_only","quadratic"):cases+=tilted(r,1.,mode)
    for filename,data in [('edge',tests),('tilts',cases)]:
        with open(filename+'.csv','w',newline='') as f:
            w=csv.DictWriter(f,list(data[0]))
            w.writeheader()
            w.writerows(data)
    print("PASS  Critical and weaker correlations, 45 independent geometry and biased-bit comparisons.")
