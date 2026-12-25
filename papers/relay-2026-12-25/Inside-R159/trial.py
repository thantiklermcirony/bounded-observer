"""A finite pair with a mobile spectator and contact. Synthetic only.
Integer propagation, rational enclosures. Python standard library."""
from math import factorial,cos,sqrt
from fractions import Fraction as F
from collections import defaultdict

N,L,start,order=30,18,5,44
Z=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)] # powers exp(i pi/3)

def edges(m):
    # Integer representation of eight times H.
    rows=[{} for _ in range(2*N*N)]
    def link(i,j,w):
        assert j not in rows[i]
        rows[i][j]=w
        rows[j][i]=w
    def idx(x,y,s):return ((x%N)*N+(y%N))*2+s
    for x in range(N):
        for y in range(N):
            a,b=[idx(x,y,s) for s in (0,1)]
            onsite=8*(m+(4+m if x==y else 0))
            link(a,a,onsite)
            link(b,b,-onsite)
            link(a,b,8)
            link(a,idx(x+1,y,1),-8)
            link(a,idx(x,y+1,0),1)
            link(b,idx(x,y+1,1),1)
    assert max(sum(map(abs,row.values())) for row in rows)<=8*11
    assert all(rows[i][j]==rows[j][i] for i in range(len(rows)) for j in rows[i])
    return [list(row.items()) for row in rows]

def propagate(rows,n,sign):
    # Input spin and a static two-level tag in a maximally entangled pair.
    # Before division by sqrt(2L), each amplitude is a + b*z, z=exp(i*pi/3).
    # Trace the diagonal spin/tag amplitudes into a,b,c,d representing
    # a+b*z+i*(c+d*z). The factor of two enters the denominator below.
    trace=[[0]*4 for _ in range(N*N)]
    den=16**order*factorial(order)
    for tag in [0,1]:
        v={}
        for j in range(L):
            a,b=Z[(j*n)%6]
            s=sign if j>=L//2 else 1
            v[((start+j)*N)*2+tag]=(s*a,s*b)
        scale=den
        for k in range(order+1):
            t=scale*(1,-1,-1,1)[k%4]
            lane=2*(k%2)
            for i,(a,b) in v.items():
                if i%2==tag:
                    u=trace[i//2]
                    u[lane]+=t*a
                    u[lane+1]+=t*b
            if k==order:break
            w=defaultdict(lambda:[0,0])
            for i,(a,b) in v.items():
                for j,c in rows[i]:
                    row=w[j]
                    row[0]+=a*c
                    row[1]+=b*c
            v=w
            scale//=16*(k+1)
    # 4*abs(a+b*z+i*(c+d*z))^2 = P + Q*sqrt(3).
    P=Q=0
    for a,b,c,d in trace:
        P+=(2*a+b)**2+3*d*d+(2*c+d)**2+3*b*b
        Q+=2*((2*c+d)*b-(2*a+b)*d)
    divisor=16*L*den**2
    z0=F('1.732050807568877293527446341505')
    z1=z0+F(1,10**30)
    assert z0*z0<3<z1*z1
    l,h=sorted((P+Q*z)/divisor for z in [z0,z1])
    e=F(11,2)**(order+1)/factorial(order+1)
    return l-(2+e)*e,h+(2+e)*e

def cos_bounds(t):
    # cos(sqrt(t)), alternating series through index 16.
    assert 0<=t<=9
    s=sum((-t)**k/factorial(2*k) for k in range(17))
    return s-t**17/factorial(34),s

def phase2(p):
    # Bounds on arccos(2*p-1)^2 using [0,9], strictly inside pi^2.
    assert 0<p<1 and cos_bounds(F(9))[1]<2*p-1
    a,b=F(0),F(9)
    for _ in range(30):
        t=(a+b)/2
        l,h=cos_bounds(t)
        if l>2*p-1:a=t
        elif h<2*p-1:b=t
        else:raise ArithmeticError('Unresolved cosine, increase exact series order')
    return a,b

def qbox(p,q,eps):
    a,b=phase2(p+eps)[0],phase2(p-eps)[1]
    c,d=phase2(q+eps)[0],phase2(q-eps)[1]
    assert b<c
    return a/(d-a),b/(c-b)

def main():
    data={}
    err=(2*F(5,4)**10+1)/factorial(10)
    print('Maximum local approximation allowance %.10f'%float(err))
    print('Mass  Step   positive     sign flip   combined     target')
    for m in (1,2):
        rows=edges(m)
        for n,r in enumerate((0,1,3)):
            a,b=propagate(rows,n,1)
            c,d=propagate(rows,n,-1)
            lo,hi=(3*a-d)/2,(3*b-c)/2
            target=cos(sqrt(m*m+r)*.5)**2
            z,w=cos_bounds(F(m*m+r))
            assert hi-lo<F(1,10**18)
            assert hi-(1+z)/2<err and (1+w)/2-lo<err
            raw=F('%.8f'%float((lo+hi)/2))
            assert max(abs(raw-hi),abs(raw-lo))<F(1,10**8)
            data[m,n]=raw
            print('%2d     %2d    %.8f   %.8f   %.8f   %.8f'%(m,n,float(a),float(c),float(raw),target))
    print('All six combined values within 1e-8 of printed values before model allowance.')
    for tol in ('0.005','0.006','0.007'):
        eps=F(tol)
        assert eps>err+F(1,10**8)
        boxes=[qbox(data[1,k],data[2,k],eps) for k in range(3)]
        upper=boxes[2][1]-4*boxes[1][0]+3*boxes[0][1]
        print('Absolute allowance',tol,'on each combined probability, phase branch (0,pi).')
        for n,(a,b) in enumerate(boxes):
            assert a<=F(1+(0,1,3)[n],3)<=b
            print('  step',n,' T in [%d, %d]/1000000'%(a*10**6//1,-((-b*10**6)//1)))
        print('  T2 - 4*T1 + 3*T0 upper rounded up',-((-upper*10**6)//1),'/1000000')
        assert (upper<0)==(eps<=F('0.006'))
    # Conservative sampling design. exp(5.5)>240 by lower partial sum.
    assert sum(F(11,2)**j/factorial(j) for j in range(20))>240
    assert 500000*F('0.0047')**2/2>F('5.5')
    assert F('0.0047')+F('0.001')+err+F(1,10**8)<F('0.006')
    print('PASS. No laboratory measurements.')
if __name__=='__main__':main()
