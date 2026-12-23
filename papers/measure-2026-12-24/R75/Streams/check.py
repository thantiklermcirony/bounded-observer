"""Interacting clock with a pre-funded paired disturbance and a seven-bit pilot."""
from fractions import Fraction as F
from pathlib import Path
import sys, math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Geometry'))
import receiver as ref
B=F(1,1024)
nu=F(1,10**8)
s=F(1,400000000)
b=84000*s
O=B/2-5*nu/4
g=(O-b)/18
assert g>0 and F(22,7)/(2*g)<102000
limit=4*O*O/((4*b)**2+4*O*O)
assert limit<F(58,100)
assert (4*nu*102000)**2+F(2,10**18)<F(17,10**6)
print("Unfunded extra layer arrival <= %.9f. Funded T=%.7f, total error <17 per million."%(limit,math.pi/(2*float(g))))
# Exact integer displacement propagation. Additional uniform price b is
# already included in B. Positions index the links (i, i+1).
def stream(events,m,j,t):
    shift=800*j-50800
    val=m+shift+t
    a={i:0 for i in ref.EDGES}
    a[-17],a[16]=m,val
    a[-31],a[30]=-m,-val
    assert all(abs(q)<=84000 for q in a.values())
    pilot={i:i==16 for i in a}
    h={i:i%2 for i in a}
    u={-32:0}
    for i in a:
        u[i+1]=u[i]+a[i]*(h[ref.right(i)]-h[i])
    assert u.pop(32)==0 and sum(a.values())==0
    read=None
    for rank,n,i in events:
        assert (h[i-1],h[i],h[i+1])==(n,n-1,n)
        l,r=a[i-1],a[i]
        if (n,i)==(17,0):
            assert (l,r)==(m,val) and pilot[i]
            read=u[i+1]-u[i-1]
            assert read==shift+t
        a[i-1],a[i]=r,l
        pilot[i-1],pilot[i]=pilot[i],pilot[i-1]
        h[i]+=2
        u[i]=u[i-1]+r
        assert u[i]==u[i+1]+l and sum(a.values())==0
        assert all(u[ref.right(k)]-u[k]==(h[ref.right(k)]-h[k])*a[k] for k in a)
    assert read==u[1]-u[-1] and read-shift==t
    return a,u

events=[ref.schedule(i) for i in (1,-1)]
for m in (-32768,0,32768):
    for j in (0,63,127):
        for t in (-8,0,8):
            assert stream(events[0],m,j,t)==stream(events[1],m,j,t)
assert 32768+50800+8 < 84000 and 8*s==2*nu
print("54 integer stream paths. All 64 local prices and both meeting orders passed.")
count=0
for q in ref.BANDS:
    good=rawgood=missing=0
    for sign in [-1,1]:
        rec=ref.replay(q,6,1,events[0],sign)[0]
        G=rec[3]
        late=round(rec[2]*ref.J/ref.P)
        def label(y):
            k=round(2*math.tanh(y/2)*ref.J/ref.PG)
            return ref.classify(ref.ratio(k,late))
        for j in range(128):
            for t in range(-8,9):
                shift=800*j-50800
                raw=G+float((shift+t)*s)
                fixed=raw-float(shift*s)
                assert abs(fixed-(G+float(t*s)))<1e-16
                good+=label(fixed)==q
                rawgood+=label(raw)==q
                missing+=label(raw) is None
                count+=1
    assert good==2*128*17 and rawgood<good
    print("q=%2d, pilot nearest-bin correct %d/%d, without pilot %d correct, %d invalid"%(q,good,good,rawgood,missing))
assert count==17408
print("Nominal branch shift cases:",count,". Counts are unweighted, not sampled frequencies.")
