"""One response crossing, explicit limits and finite-time sign checks."""
from tail import bounds, witness, check, F
from math import sin,cos,sqrt,exp,log
from random import Random

def diff(row,s):
    return sum(p*t/(t*t+s) for t,p in row)-1/(1+s)

def cross(row):
    a,b=0.,1.
    assert diff(row,a)>0 and diff(row,b)<0
    for _ in range(70):
        c=(a+b)/2
        if diff(row,c)>0:a=c
        else:b=c
    return (a+b)/2

def sample(row,s,L):
    # Exact integral of the signal over [0,L]. Time is in inverse bare gaps.
    z=sqrt(s)
    obs=sum(p*(t-exp(-z*L)*(t*cos(t*L)+z*sin(t*L)))/(t*t+s) for t,p in row)
    return obs-1/(1+s),exp(-z*L)/z

def run():
    u,v=F(2),F(4,5)
    low=(1-v)/(u-1)
    s0=(1+low)*v-low
    print(f'Same static readings. Predicted strict interval {float(low):.6f} < crossing < {float(v):.6f}.')
    print('High pole       lower sequence     upper sequence')
    for h in map(F,[10,100,1000,10000]):
        vals=[]
        for p in [(1-s0)/(h*h),(1-v*v-1/h)/(h*h)]:
            row=witness(u,v,h,p)
            check(row,u,v,h)
            val=cross(row)
            assert float(low)<val<float(v)
            vals.append(val)
        print(f'{int(h):7d}',*(f'{x:18.9f}' for x in vals))
    for p in [F(0),F(19,100)]:
        row=witness(u,v,F(2),p)
        print(f'{len(row)} spins. Crossing {cross(row):.9f}.')
        for s in [.1,.9]:
            value,err=sample(row,s,35)
            assert abs(diff(row,s)-value)<err+1.e-14 and abs(value)>err
            print(f'  s={s:.1f}, 35 time units, difference {value:+.9f}, truncation bound {err:.4e}')
    rng=Random(256)
    for trial in range(2000):
        n=rng.randrange(2,13)
        t=[rng.uniform(.01,8.) for _ in range(n)]
        w=[rng.uniform(.01,1.) for _ in range(n)]
        f=sqrt(sum(a*b*b for a,b in zip(w,t))/sum(w))
        row=[(b/f,a/sum(w)) for a,b in zip(w,t)]
        u=sum(a/b for b,a in row);v=sum(a*b for b,a in row)
        x=cross(row)
        assert (1-v)/(u-1)-1.e-9<x<v+1.e-9
        a,b=sorted([rng.random(),rng.random()])
        assert diff(row,b)*(1+b)**2-diff(row,a)*(1+a)**2<=(v-1)*(b-a)+1.e-12
    print('2000 generated pole sets satisfied the crossing and slope inequalities.')

if __name__=='__main__':run()
