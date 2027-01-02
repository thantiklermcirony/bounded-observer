"""Distinguishable blank plus six codes. Verified without an LP solver."""
from spectrum import freq,phases,trig,trig_mid,mag,inverse,I,Q,U
RADII=[3551, 2151684, 2154749, 2155062, 2159473, 4820071, 4835504, 4849553, 5969847, 7394744, 7451872, 7455333, 9161191, 9172967, 9177160, 9186091, 11631378, 11637474, 14425742, 14428233, 14433243, 17564060]

def longcos(z):
    # Reduce midpoint 14 more times for the blank-to-output differences.
    s,c=trig(I(z.mid()/2**14))
    for _ in range(14):s,c=2*s*c,c*c-s*s
    r=(z.b-z.a+1)//2
    return c+I(-r,r)

def solve():
    r=[Q(x,10**6) for x in RADII]
    assert len(set(r))==len(r)==22 and r[0]>0 and max(r)==Q(1756406,100000)
    C=[[I(1)]*22]+[[trig_mid(d*x)[1] for x in r] for d in freq()]
    C+=[[longcos(t*x) for x in RADII] for t in phases()]
    M=[[z.mid() for z in row] for row in C]
    assert len(M)==22
    P=inverse(M);w=[row[0] for row in P]
    assert sum(w)==1 and min(w)>0
    err=[[Q(z.b-z.a,2*U) for z in row] for row in C]
    a=[sum(row) for row in err]
    b=[sum(v*t for v,t in zip(row,w)) for row in err]
    def bound(x):return max(sum(abs(k)*v for k,v in zip(row,x)) for row in P)
    r0=bound(a)
    assert r0<1
    move=bound(b)/(1-r0)
    assert move<min(w) and max(b)<Q(4,10**13)
    print('States 7   levels 44   verified upper radius',max(RADII))
    print('Minimum nominal probability %.10f, contraction factor %.10f'%(min(w),r0))
    print('Maximum weight adjustment %.10f, minimum adjusted weight > %.10f'%(move,min(w)-move-Q(1,10**10)))
    print('Maximum nominal overlap < %.4g'%(max(b)+Q(1,10**16)))
    v=sum(x*x*t for x,t in zip(r,w))
    c=[sum(x*x*h for x,h in zip(r,col)) for col in zip(*P)]
    rad=sum(abs(z)*(y+x*move) for x,y,z in zip(a,b,c))
    print('Variance in squared millions %.10f with correction below %.5g'%(v,rad*Q(10001,10000)))
    assert v-rad>60 and v+rad<64
    return r,w

if __name__=='__main__':solve()
