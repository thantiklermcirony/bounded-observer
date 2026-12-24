"""R98 retrospective prediction. Offline, Python 3.9+, standard library only."""
from pathlib import Path
from math import sin,cos,log,exp,sqrt,pi,fsum
import hashlib
if not __debug__:
    raise RuntimeError("Run without -O")
F=['','Gx','Gy','GxGx','GxGxGx','GyGyGy']
D=[0,1,1,2,3,3]
data={}
times=list(range(500,2021,40))
src=Path(__file__).resolve().parent.parent / 'Hardware/PD192v1_QILGST_Q3_ZeroDrive_200515-final.txt'
assert hashlib.sha256(src.read_bytes()).hexdigest() == '2ce200cc68ab65f508429c5ae61ded7233ecf51b4cb2e87ce9a8b7ee110be972'
plain={}
for line in src.read_text().splitlines()[1:]:
    word,*v=line.split()
    if '(Iz)' not in word:
        label = word.replace('{}','').replace('(','').replace(')','')
        for k,t in enumerate(times):
            a,c=map(int,v[6*k:6*k+2])
            assert a+c==1024
            plain[t,label]=a/1024
        continue
    pre,post=map(F.index,word.split('(Iz)'))
    for k,t in enumerate(times):
        for b in range(2):
            a,c=map(int,v[6*k+2+2*b:6*k+4+2*b])
            data[t,pre,post,b]=(a,a+c)
            if b==1:
                assert a+c+data[t,pre,post,0][1]==1024
assert len(data)==39*6*6*2 and len(plain)==39*92
assert sorted({k[0] for k in data})==times
tau=242
def pred(phi,m,tau=242):
    """z component after m quarter turns with a fading z phase, initially +z."""
    r=(0.,0.,1.)
    for i in range(m):
        uz=2*phi*exp(-60*i/tau)
        a=(pi/2)**2+uz*uz
        x,y,z = r
        theta=sqrt(a)
        c,s=cos(theta),sin(theta)
        k,h=(pi/2)/theta,uz/theta
        a=(1-c)*(k*x+h*z)
        r=(c*x-s*h*y+a*k,c*y+s*(h*x-k*z),c*z+s*k*y+a*h)
    return r[2]
def pool(t,m,b):
    rows=[data[t,j,k,b] for j in range(6) for k in range(6) if D[k]==m]
    return tuple(map(sum,zip(*rows)))

# Each count is final zeroes followed by the number having mid-bit b.
keys=[(j,k,b) for j in range(6) for k in range(6) for b in range(2)]
train,early,late=times[:4],times[4:13],times[13:]
test=early+late
def conditional(t,key):
    return data[(t,)+key]

def pooled(records):
    a,n=map(sum,zip(*records))
    return a/n

def ll(row,p):
    a,n=row
    return (a*log(p) if a else 0.)+((n-a)*log(1-p) if a<n else 0.)

def fit(window):
    anchor=[round(pooled([pool(t,0,b) for t in window]),3) for b in range(2)]
    def probability(t,m,b,amp):
        return .5+(anchor[b]-.5)*pred(amp*exp(-(t-500)/tau),m)
    am=[]
    for b in range(2):
        rows=[(t,m,pool(t,m,b)) for t in window for m in (1,2,3)]
        def objective(a):
            return sum(ll(row,probability(t,m,b,a)) for t,m,row in rows)
        am.append(max((i/1000 for i in range(2001)),key=objective))
    return anchor,am

anchor,amps=fit(train)
print("Training delays (ns)",train,"anchors",anchor,"amplitudes",amps)

def prob(t,k,b,amp=amps,delay=tau,step=tau):
    return .5+(anchor[b]-.5)*pred(amp[b]*exp(-(t-500)/delay),D[k],step)

forecasts = {(t,key):prob(t,key[1],key[2]) for t in times for key in keys}
# Static competitors. An oracle estimates its parameters directly on each test block.
def means(window):
    return {key:pooled([conditional(t,key) for t in window]) for key in keys}
fixed=means(train)
def score(window,scope):
    oracle=means(window)
    baseline=decay=null=reverse=best=0.
    for t in window:
        for key in scope:
            row=conditional(t,key)
            _,k,b=key
            decay+=ll(row,forecasts[t,key])
            best+=ll(row,oracle[key])
            baseline+=ll(row,fixed[key])
            null+=ll(row,prob(t,k,b,[0.,0.]))
            reverse+=ll(row,prob(t,k,b,amps[::-1]))
    return decay-baseline,decay-null,decay-reverse,decay-best

print("Conditional test log-score gains (nats), rotation minus")
print("window     trained_static    no_shift   swapped_amp  oracle_static")
for window in (early,late,times[6:],test):
    print(f"{window[0]:4d}-{window[-1]:4d}",*(f"{y:12.2f}" for y in score(window,keys)))
    for b in (0,1):
        subset=[k for k in keys if k[-1]==b]
        print(f"   bit {b} ",*(f"{y:12.2f}" for y in score(window,subset)))
print("Full holdout by number of rotations, against its static oracle")
for m in range(4):
    print(m,*(f"{score(test,[k for k in keys if D[k[1]]==m and k[2]==b])[-1]:.2f}"
              for b in (0,1)))
# A finite family penalty for inspecting every window, every subset and grid.
penalty = 72*log(2)+log(39*40//2)+12*log(1001)+2*log(2001)+2*log(1000)
gain=score(test,keys)[-1]
assert abs(gain-2779.75)<.01
print(f"Family log penalty {penalty:.4f}, excess {gain-penalty:.4f}")
print("Post-gate length 2, empirical and forecasts conditional on b")
for t in times:
    if t<1100 or t==2020:
        print(t,*(f"{v:.5f}" for b in [0,1] for v in
                  (pooled([pool(t,2,b)]),prob(t,3,b))))

# Direct prediction of Hardware's signed w_{Iz,0,0} statistic.
def ctrl(t):
    return sum(plain[t,p]+plain[t,p+'GxGx'] for p in F)/6

def witness(t):
    return sum(data[t,0,k,b][0] for k in (0,3) for b in (0,1))/1024-ctrl(t)

# At empty prefix estimate the mid-bit fraction on all suffixes.
base0=sum(data[t,0,k,0][1] for t in train for k in range(6))/(len(train)*6*1024)
ctrl0=sum(ctrl(t) for t in train)/len(train)
def predict_w(t):
    return sum((base0 if b==0 else 1-base0)*prob(t,k,b)
               for k in (0,3) for b in (0,1))-ctrl0

def exp_fit(rate):
    f=lambda t:exp(-(t-500)/rate)
    a=sum(f(t)*witness(t) for t in train)/sum(f(t)**2 for t in train)
    return lambda t:a*f(t)

def rmse(fn,window):
    return sqrt(sum((fn(t)-witness(t))**2 for t in window)/len(window))

tc=min(range(20,1001),key=lambda r:rmse(exp_fit(r),train))
const=sum(witness(t) for t in train)/len(train)
print(f"W base control {ctrl0:.8f}, mid-zero fraction {base0:.8f}, free exp time {tc}")
print("w RMSE: frozen rotation, mean, zero, exp(242), free exp")
for window in (train,early,late,times[6:],test):
    print(f"{window[0]:4d}-{window[-1]:4d}",*(f"{rmse(f,window):.6f}" for f in
                                         (predict_w,lambda t:const,lambda t:0,
                                          exp_fit(tau),exp_fit(tc))))
print("signed w in Hardware, predicted, measured, residual, exp242, free exp")
for t in times:
    print(t, *(f"{v:+.5f}" for v in
               [predict_w(t),witness(t),witness(t)-predict_w(t),exp_fit(tau)(t),exp_fit(tc)(t)]))


# Independent-shot lower bounds for held-out contrasts of expected squared error.
from collections import Counter
cweights=Counter(w for p in F for w in (p,p+'GxGx'))
norm2=2+sum(v*v for v in cweights.values())/36
assert abs(norm2-22/9)<1e-12
for fn,label in ((lambda t:const,"Static"),(lambda t:0,"Zero"),(exp_fit(tau),"242ns"),(exp_fit(tc),"FitExp")):
    gain=rmse(fn,test)**2-rmse(predict_w,test)**2
    sq=sum((fn(t)-predict_w(t))**2 for t in test)
    margin=sqrt(2*norm2*log(4/.01)*sq/1024)/len(test)
    print(f"w MSE gain over {label} {gain:.8f}, simultaneous lower bound {gain-margin:+.8f}")

empty=[key for key in keys if key[1]==0]
oo=means(test)
pool0=[pooled([pool(t,0,b) for t in test]) for b in (0,1)]
alt=sum(ll(conditional(t,key),oo[key])-ll(conditional(t,key),pool0[key[2]]) for key in empty for t in test)
cost=sum(log(1+sum(conditional(t,key)[1] for t in test)) for key in empty)
print(f"No suffix: prefix oracle minus common anchors {alt:.5f}, "
      f"cost {cost:.5f}, log e at least {alt-cost:.5f}")
for key in empty:
    print(key,round(oo[key],4),sum(conditional(t,key)[0] for t in test),sum(conditional(t,key)[1] for t in test))

# Test allowing a separate probability for each intermediate outcome AND delay.
alt_flexible=sum(ll(conditional(t,key),oo[key])-
                 ll(conditional(t,key),pooled([pool(t,0,key[2])]))
                 for key in empty for t in test)
print(f"No suffix: prefix oracle minus per-delay anchors {alt_flexible:.5f}, "
      f"log e at least {alt_flexible-cost:.5f}")
gaps=[]
rad2=0.
for t in test:
    a,n=conditional(t,(0,0,1))
    b,m=conditional(t,(3,0,1))
    assert n and m
    gaps.append(a/n-b/m)
    rad2+=1/n+1/m
gap=sum(gaps)/len(test)
# 15 unordered prefix pairs, two middle bits, 780 windows, both tails.
rad=sqrt(log(15*2*780*2/.01)*rad2/2)/len(test)
print(f"No suffix, within-delay mean difference {gap:.6f}, "
      f"min {min(gaps):.6f}, max {max(gaps):.6f}, 99% simultaneous radius {rad:.6f}")

# A striking failure of the pooled state assumption. Can a train-only fix help?
def pre_anchor(t,k):
    j,m,b=k
    a=round(fixed[j,0,b],3)
    return .5+(a-.5)*pred(amps[b]*exp(-(t-500)/tau),D[m])
for window in (early,late,times[6:],test):
    improvement=sum(ll(conditional(t,key),pre_anchor(t,key))-
                    ll(conditional(t,key),forecasts[t,key]) for t in window for key in keys)
    ora=means(window)
    gains=[sum(ll(conditional(t,key),pre_anchor(t,key))-
               ll(conditional(t,key),ora[key]) for t in window for key in keys
               if key[2]==b) for b in (0,1)]
    assert abs(sum(gains)-improvement-score(window,keys)[3])<.001
    print(f"Prefix model {window[0]}-{window[-1]}, improves {improvement:.3f}, "
          f"vs oracle {sum(gains):.3f}, by bit {gains[0]:.3f} {gains[1]:.3f}")
assert abs(sum(gains)-7091.41)<.01
assert abs(witness(500)-.7332357)<1e-7
assert abs(rmse(predict_w,test)-.016581)<.000001
print("All checks passed.")

