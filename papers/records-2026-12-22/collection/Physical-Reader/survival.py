"""Reuses the mechanical checks in the 20 December link.py. Adds noisy challenge and supply constraints."""
from fractions import Fraction as R
from math import exp,fsum,erfc,comb,sqrt,pi
def arithmetic():
    c=R(37,16); T=R(1,4); m=R(1,10**6)
    def upper_exp(x):
        # Geometric majorant for tail after 10th term, 0 <= x <= 1.
        assert 0<=x<=1
        term=s=R(1)
        for i in range(1,11):
            term*=x/i
            s+=term
        return s+term*x/11/(1-x/12)
    p=2*c*c*R('.8')**2/2250
    q=2*c*c*R('.10')**2/2340
    assert 8*m*T+p*T**3<R('.00006')
    assert upper_exp(R('.00006'))<min(R(256,250),R(260,256))
    t=R('.03')
    assert 8*m*t-p*t**3>R('.15')*m
    assert R('.256')>R('.1')*upper_exp(R('.85'))
    # maximum of A t - q t^3 is (2A/3) sqrt(A/(3q)).
    assert (16*m/3)**2*8*m/(3*q)<(R('1.289')*m)**2
    assert 2*c*R('.8')/250==R('.0148')
    assert R('.0148')*upper_exp(T)/2<R('.01')
    r=c*c/3*(R('.00000048')*R('.64')*T**3/3+R('.004')*2*R('.8')*R('.01')*T**4/4)
    assert r<R('.115')*m
    v=[8,9,10,10,9,8]
    assert min(3*v[i]-sum(R(3,4)**abs(i-j)*w for j,w in enumerate(v) if j!=i) for i in range(6))==R('1.546875')
    p=R('.023');u=R('.025')
    for y in (u,10):assert 2*y*(1-p*p)>2*(1+y*y)*p
    assert 2*p*(1-u*p)/(1+p*p)>(3-R(21,16))*u
    assert R(2,3)*c*c*u*u-260*8*m>R('.000148')
    assert R('.32')/R('1.0256')+R('.04')*c/250<R('.313')
    t=R('.0475')
    assert 8*m*t-2*c*c*R('.8')*R('.313')*t**3/2250>R('.252')*m
    k=2*c*c*R('.8')*R('.312')/(780*upper_exp(R('.2505')))
    assert k*R('.06')**2>8*m and (16*m/3)**2*8*m/k<(R('.293')*m)**2
    return float(r/m)
def rate(state):
    # store gap increase in millionths to avoid subtracting almost-equal gaps
    p=state[:6];y=state[6:12];k=exp(-state[12]*1e-6)/256
    c=(1,.75,.5625)
    v=[sum(c[j]*y[i+j] for j in range(3)) for i in (0,3)]
    dp=[];dy=[]
    for i,(a,b) in enumerate(zip(p,y)):
        j=i%3;side=i//3
        z=sum(.75**abs(l-j)*y[3*side+l] for l in range(3) if j!=l)
        dp.append(2*b*(1-a*a)-2*(1+b*b)*a)
        dy.append((2*a-2*a*a*b)/(1+a*a)-3*b+z+k*c[j]*v[1-side])
    return dp+dy+[8-2e6/3*k*v[0]*v[1]]
def run(left=.2,right=.2,n=1000):
    v=[left]*3+[right]*3+[0.]*7
    step=.25/n;trace=[0.]
    assert n%250==0
    def add(w,f):return [a+step*f*b for a,b in zip(v,w)]
    for j in range(n):
        a=rate(v);b=rate(add(a,.5));d=rate(add(b,.5));e=rate(add(d,1.))
        v=add([i+2*j+2*k+l for i,j,k,l in zip(a,b,d,e)],1/6)
        if (j+1)%(n//250)==0:trace.append(v[12])
    return trace
def samples():
    out={}
    for name,left in [('matched',.2),('flipped',-.2),('blank',0.)]:
        x=run(left);xx=run(left,n=2000);ref=run(-left,-.2,500)
        assert max(abs(a-b) for y in (x,ref) for a,b in zip(y,xx))<1e-8
        out[name]=[round(v,8) for v in xx]
    out['clamped']=[i/125 for i in range(251)]
    assert .15<max(out['matched'])<1.30
    assert all(max(out[k])>1.88 for k in ['flipped','blank','clamped'])
    assert max(out['blank'])<=2
    return dict(unit='millionths of one model length',t_step=.001,initial_abs_p=.2,series=out)

print('Blind preparation average correction bound (millionths)',arithmetic())
for key,v in samples()['series'].items():
    print('max gap growth (millionths)',key,max(v))
def majority(n,p):
    # n independent pairs, two equivalent bit observations per pair.
    if n==0:return .5
    return fsum(comb(2*n,k)*p**k*(1-p)**(2*n-k)*(.5 if k==n else 1)
                for k in range(n,2*n+1))
p=.2382136704
def full(n):return erfc(sqrt(n))/2
def finish(n):return (1-majority(n,p))**100
need=next(i for i in range(100) if finish(i)>=.95)
analog=next(i for i in range(100) if (1-full(i))**100>=.95)
print("95 percent for 100 rounds: pairs for analog access",analog,"for two phase bits per pair",need)
print("n   bit error per task    all 100 via bits    all 100 via analog values")
for i in sorted(set([0,1,2,3,analog-1,analog,need-1,need])):
    print("%02d  %.11f         %.10g         %.10g"%(i,majority(i,p),finish(i),(1-full(i))**100))
for prob in (.2382136703,.2382136705):
    assert (1-majority(need-1,prob))**100<.95< (1-majority(need,prob))**100
S=.475*3.5714308e14
net=122308.614+2.94
def allowance(R,r):return S*(R*.001)**4*2*pi*r**3/3
for r,tag in [(3.475,'total'),(2.95,'isolated writes')]:
    w=net if tag=='total' else net-2.94
    limit=int(allowance(2.30,r)//w)
    print(tag,"max pairs at 2.30 mm",limit,"100-task success upper %.9f"%finish(limit),
          "radius at required pairs %.6f mm"%((w*need/allowance(1,r))**.25))
    assert limit<need
print("phase-write energy per task at threshold %.4f"%((net-2.94)*need))
