"""R158. Outward boxes for four independent uncertain normalized readings.
Rational endpoints only. Includes a finite two-body shift illustration."""
from fractions import Fraction as F
from math import pi,acos
from cmath import exp
from check import radius

def cover(reports,eps,step=F(1,10000)):
    z,*x=map(F,reports)
    zl,zh=z-eps,z+eps
    assert zl>1 and min(x)>zh+eps
    cap=zh*(zh-1)/(max(x)-eps-zh)
    stack=[(F(1),cap)]
    possible=[]
    steps=0
    while stack:
        a,b=stack.pop()
        if b<=a:continue
        steps+=1
        low=F(0)
        high=None
        for i,obs in enumerate(x,1):
            lo,hi=obs-eps-zh,obs+eps-zl
            if a*lo>=zh*(zh-1):break
            low=max(low,radius(zh,a,lo)/(i*i))
            if b*hi<zl*(zl-1):
                val=radius(zl,b,hi)/(i*i)
                high=val if high is None else min(high,val)
            if high is not None and low>high:break
        else:
            if b-a>step:
                mid=(a+b)/2
                stack.extend([(a,mid),(mid,b)])
            else:possible.append((a,b))
    print(steps,'boxes visited,',len(possible),'survive')
    if possible:return min(a for a,b in possible),max(b for a,b in possible)
    return None

def test_pair():
    # A joint finite translation: a +1 step on each body. The wavefunction
    # depends on their difference. The phase kick acts diagonally.
    N=7
    def amp(k,x,y):
        return exp(2j*pi*k*(x-y)/N)/N
    for k in range(-3,4):
        for x in range(N):
            for y in range(N):
                a=amp(k,x,y)
                assert abs(a-amp(k,(x+1)%N,(y+1)%N))<1e-14
                assert abs(a*exp(2j*pi*(x-y)/N)-amp(k+1,x,y))<1e-14
                assert abs(a-amp(k+N,x,y))<1e-14
    for i in range(-3,4):
        for j in range(-3,4):
            overlap=sum(amp(i,x,y).conjugate()*amp(j,x,y) for x in range(N) for y in range(N))
            assert abs(overlap-int(i==j))<1e-14
    # A single common duration per setting, changed between settings.
    for a,r in [(.1481314248178,.0219329164248),(1.5325953894958,.7767179036594)]:
        for n in (0,1,2,3):
            E=[((a+j)**2+n*n*r)**.5 for j in range(3)]
            g=[x-E[0] for x in E[1:]]
            for recoil in (-8,.7*n*n,20):
                t=.65+.15*n
                y=[]
                for j in (1,2):
                    f=lambda k:exp(-1j*t*(E[k]+recoil))
                    prob=abs((f(j)+f(0))/2)**2
                    assert 0<t*g[j-1]<pi
                    y.append(acos(2*prob-1))
                assert abs(y[1]/y[0]-g[1]/g[0])<1e-12
    print('Seven shifts, joint translation, phase alias and common spectator tests passed.')

def main():
    test_pair()
    for last,lower,upper in [('2.261865',1,2),('2.241325',4,5),('2.25',0,0)]:
        data=['2','2.05','2.15',last]
        print(data,'absolute half-width 0.00001 on all four ratios')
        region=cover(data,F(1,100000))
        if lower:
            assert region
            a,b=region
            assert lower<a<=b<upper
            print('Necessary u range contained in [%s, %s]/10000'%(a*10000//1,-((-b*10000)//1)))
        else:
            assert region is None
            print('Excluded.')
    print('PASS. Ratio box exclusions exact, wave and probability checks numerical.')
if __name__=='__main__':main()
