"""One fixed-seed rehearsal of the proposed experiment, never hardware data."""
from fractions import Fraction as F
from math import comb
from random import Random
from supply import direct6
from hidden import parameters, mixture, response, decimal

N=256
threshold=27

def tail(n,k,p):
    a,c=p.numerator,p.denominator
    z=c-a
    assert 0<a<c and 0<k<=n
    # Exact upper tail, starting at the top.
    term=a**n
    s=term
    for i in range(n,k,-1):
        term,r=divmod(term*i*z,(n-i+1)*a)
        assert r==0
        s+=term
    return F(s,c**n)

def design():
    v,rho=parameters(4)
    p=(1+response(16,v,rho,mixture([0,1,4,8])))/2
    assert F(58233,100000)<p<F(58234,100000)
    size=tail(2*N,N+threshold,F(1,2))
    assert size<F(1,100)<tail(2*N,N+threshold-1,F(1,2))
    lower=tail(2*N,N+threshold,F(58233,100000))
    upper=tail(2*N,N+threshold,F(58234,100000))
    assert lower>F(919,1000)
    a,b=(1+v)/2,(1-v)/2
    ready=(a*a+b*b)*(a**3+b**3)
    risk=2*N*16*(1-ready)**8
    print('Independent runs per arm',N,'excess plus threshold',threshold)
    print('Null maximum',decimal(size),'power lower/upper',decimal(lower),decimal(upper))
    print('Acceptance',decimal(ready),'timeout union bound',decimal(risk))
    print('Mean biased bits if uncapped',decimal(2*N*16*6/ready,3))
    print('Exact model plus probabilities',decimal(p),decimal(1-p))

def prepare(rng,h):
    # The integer thresholds give probabilities 21,32,14,3 out of 70.
    j=rng.randrange(70)
    theta,sign=(0,1) if j<21 else (1,-1) if j<53 else (4,1) if j<67 else (8,-1)
    x=[rng.randrange(2) for _ in range(17)]+[int(h*sign>0)]
    y=[x[i]^int(rng.randrange(8)>=theta) for i in range(16)]
    return x,y

def read(rng,x,y):
    attempts=0
    for i in range(16,0,-1):
        for _ in range(8):
            attempts+=1
            bits=tuple(int(rng.randrange(82)==0) for _ in range(6))
            x[i],_,accepted=direct6(x[i],(x[i-1],y[i-1],x[i+1]),bits,0)
            if accepted:break
        else:raise RuntimeError('timeout, report incomplete run')
    return x[1],attempts

def rehearsal(seed):
    controls,source,bath=map(Random,[seed,seed+1,seed+2])
    labels=[-1,1]*N
    controls.shuffle(labels)
    counts={-1:0,1:0}
    total=0
    for h in labels:
        x,y=prepare(source,h)
        result,num=read(bath,x,y)
        counts[h]+=result
        total+=num
    print('SIMULATION seed',seed,'A',counts[1],'B',counts[-1],
          'excess',counts[1]-counts[-1],'biased bits',total*6)
if __name__=='__main__':
    design()
    rehearsal(20261222)
