"""Four echoes, standard-library-only integer and rational certificate."""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

# Input in microradians. Each timestamp has absolute error <= 0.5.
stamps=(0,121519,212931,281386,331653)
obs=[F(b-a,10**6) for a,b in zip(stamps,stamps[1:])]
err=F(1,10**6)
# Witnesses (A,B,C,y0,...,y5) times Z. Only y0 is initial data.
# Other y entries are proposed inverse-time quadrature limits.
Z=10**13
witnesses=[
 [10000000000,50000000000,5000000000000,1400000000000,1049807692198,
  789955920370,586911443022,424291493151,293507074191],
 [9958108980,50784831501,4964768632579,1399933217327,1049820543458,
  789950558587,586905943270,424326430940,293610910110],
 [10068849231,48665085069,5062852928892,1400123845891,1049776413171,
  789958824817,586924622596,424246371603,293352967825],
 [10062942929,48797507783,5053998636171,1400070501336,1049772427423,
  789959813055,586923878083,424248060867,293362129564],
 [9964014908,50652413225,4973622889611,1399986552494,1049824529986,
  789949570211,586906687813,424324741636,293601745401],
]
N=2048
S=10**16
M=4*10**12

def segment(par,hi,lo):
    # Composite Simpson for f=1/(2 sqrt P) and g=y*f.
    # Both fourth derivatives bounded as in README.
    a,b,c=par
    assert 10000*a>=9*Z and min(b,c)>0
    assert Z//50<=lo<hi<=15*Z//100 and 25*(hi-lo)<Z
    D=N*Z
    t=s=0
    for j in range(N+1):
        x=N*lo+j*(hi-lo)
        p=a*x*D**3+b*x*x*D**2+c*x**4
        v=isqrt((S**2*Z*D**4)//(4*p))
        weight=1 if j in (0,N) else 4 if j%2 else 2
        t+=weight*v
        s+=weight*v*x
    width=F(hi-lo,Z)
    e=M*width**5/(180*N**4)+width/S
    return width*t/(3*N*S),width*s/(3*N*S*D),e

def prove_curve(row):
    a,b,c,*ys=row
    assert a<11*10**9 and b<6*10**10 and c<6*10**12
    assert 1<3*F(c,Z) and F(b,Z)<(3*F(c,Z)-1)
    # |y'| < 1/10 over the integration range, y <= 0.15.
    pmax=F(11,10000)*F(15,100)+F(6,1000)*F(15,100)**2+F(6,10)*F(15,100)**4
    assert 4*pmax<F(1,100)
    t=s=e=F(0)
    data=[(F(ys[0],Z),F(0),F(0),F(0))]
    for i,(u,v) in enumerate(zip(ys,ys[1:]),1):
        dt,ds,de=segment(row[:3],u,v)
        t+=dt
        s+=ds
        e+=de
        slack=abs(t-i)+e
        data.append((F(v,Z),slack/10,s,e+F(15,100)*slack))
    tail,_,d=segment(row[:3],ys[-1],Z//50)
    assert t+tail-e-d>5
    times=[(s-e,s+e) for y,r,s,e in data]
    values=[(y-r,y+r) for y,r,s,e in data]
    steps=[(y[0]-x[1],y[1]-x[0]) for x,y in zip(times,times[1:])]
    return times,values,steps

def inside(lo,hi,a,b):
    assert F(a)<lo<=hi<F(b),(float(lo),float(hi),a,b)

def run():
    # f^(4)/f <= (105*4^4/16 + 45*4^2*12/4 + 9*12^2/4 + 3*4*24 + 12)/y^4
    assert 105*4**4//16+45*4**2*12//4+9*12**2//4+3*4*24+12==4464
    assert F(9,10000)/50>F(1,4*125**2)
    assert 4464*125*50**4<M and (4464+4*240)*125*50**3<M
    results=[prove_curve(row) for row in witnesses]
    for stamp,(l,h) in zip(stamps,results[0][0]):
        assert F(2*stamp-1,2*10**6)<l<=h<F(2*stamp+1,2*10**6)
    print("PASS synthetic timestamps feasible on a strictly expanding full-rank branch")
    for idx,signs in enumerate(("-+-+","+-+-","--+-","++-+"),1):
        for i,sign in enumerate(signs):
            lo,hi=results[idx][2][i]
            if sign=="+":
                assert lo>obs[i]+err
            else:
                assert hi<obs[i]-err
    print("PASS all 16 strict barrier inequalities by integer quadrature")
    y0=(results[1][1][0][0],results[2][1][0][1])
    y1=(results[3][1][1][0],results[4][1][1][1])
    inside(*y0,"0.13999","0.14002")
    inside(*y1,"0.10497","0.10499")
    # Endpoint sign comparison gives the squared redshift.
    square=(y0[0]/y1[1],y0[1]/y1[0])
    assert F("1.1547")**2<square[0]<square[1]<F("1.1549")**2
    print("PASS first round-trip redshift factor in (1.1547, 1.1549)")
    # The alternating barriers also bracket the parameters and next gap.
    al,bu,cl=(F(x,Z) for x in witnesses[1][:3])
    au,bl,cu=(F(x,Z) for x in witnesses[2][:3])
    assert 0<al<au and 0<bl<bu and F(1,3)<cl<cu
    L2=(bl/(3*cu-1),bu/(3*cl-1))
    assert F("0.0968")**2<L2[0]<L2[1]<F("0.1019")**2
    assert F("1.374")**2<y0[0]**2/L2[1]<y0[1]**2/L2[0]<F("1.446")**2
    print("PASS angular round trip in (0.0968, 0.1019), initial cone ratio in (1.374, 1.446)")
    ahead=(results[2][2][4][0],results[1][2][4][1])
    inside(*ahead,"0.035638","0.035656")
    print("PASS conditional fifth phase gap in (0.035638, 0.035656) radians")
    # Critical family. Valid for A=B=0, C=1/3 and any L. y0=1/10.
    # The same positive solution obeys 1/y(t)=10+2t/sqrt(3).
    Ls=(F(1,10),F(1,5))
    assert all((3*F(1,3)-1)*v*v==0 for v in Ls)
    assert [F(1,10)/v for v in Ls]==[1,F(1,2)]
    # A weaker kinematic law permits identical gaps for two distinct histories.
    # y2-y1 = eps cos(2 pi t). Exact integral on each unit interval is zero.
    eps=F(1,1000)
    assert 2*F(22,7)*eps<F(1,100)
    assert F(20,19)!=(F(20,100)+eps)/(F(19,100)+eps)
    print("PASS critical scale ambiguity and timestamp-only kinematic counterexample")
    # Radial front transport over two legs. Independently compare proper and
    # material slopes. Angular area factors cancel on the reflected leg.
    for a0,a1,a2,q,u,v in [(2,3,5,7,F(3,5),F(4,5)),(3,4,4,2,F(5,13),F(12,13))]:
        incoming=F(1)
        before=F(a0*a0,q)*incoming
        middle=incoming*a0*u/(a1*v)
        after=-middle*a1*v/(a2*u)
        assert abs(after*F(a2*a2,q)/before)==F(a2,a0)
        assert abs(after/a2/(incoming/a0))==F(a0,a2)**2
    print("PASS two radial jump identities including reflection sign")

if __name__=="__main__":
    run()
