"""Local correction of the cyclic circuit. Exact integer checks before Fourier tests."""
import numpy as np
from cochain import boundary, torus, triangulation, shear, direct_charge, shift, gate
from packet import LAYERS

def proj(u):
    return (u[0],u[0],u[0],u[3])

def term(word,cell,n):
    i,j,k,l=cell
    def R(a,b):return (2*(word[b]-word[a])+n)//(2*n)
    return R(i,j)*(R(k,l)-R(j,l)+R(j,k))

def increments(space,x,y,n):
    # Replace x by y successively in vertex order inside each tetrahedron.
    # Only the star of j contributes to slot j.
    ans=[0]*len(x)
    for cell,sign in space[0]:
        current={j:x[j] for j in cell}
        ref=term(current,cell,n)
        for j in cell:
            current[j]=y[j]
            val=term(current,cell,n)
            ans[j]+=sign*(val-ref)
            ref=val
    return tuple(ans)

def F(space,u,theta,n):return gate(space,u,theta,LAYERS,n)[1]

def G(space,s,n):
    q=increments(space,s[0],s[3],n)
    return sum(x*d for x,d in zip(s[0],q))%n

def corrected(space,u,theta,n):
    s=shear(u,theta,LAYERS,n)
    return (F(space,u,theta,n)-F(space,proj(u),theta,n)+G(space,proj(s),n))%n

def alt(space,s,n):
    # Full-space matter-only variant when 3 is invertible modulo n.
    w=pow(3,-1,n)
    delta=[increments(space,s[0],layer,n) for layer in s]
    return w*sum(x*sum(a*di[j] for (a,_),di in zip(LAYERS,delta))
                 for j,x in enumerate(s[0]))%n

def exact(space,n,rng):
    m=space[2]
    draw=lambda:tuple(map(int,rng.integers(0,n,m)))
    u=tuple(draw() for _ in range(4))
    theta=draw()
    b=int(rng.integers(1,n))
    s=shear(u,theta,LAYERS,n)
    tb=shift(theta,b,n)
    sb=shear(u,tb,LAYERS,n)
    charge=direct_charge(space,s,LAYERS,n)
    assert (corrected(space,u,tb,n)-corrected(space,u,theta,n)-b*charge)%n==0
    if n%3:assert (alt(space,sb,n)-alt(space,s,n)-b*charge)%n==0
    for j in range(1,4):
        d=increments(space,s[0],s[j],n)
        assert d==increments(space,sb[0],sb[j],n)
    d=increments(space,s[0],s[3],n)
    assert direct_charge(space,proj(s),LAYERS,n)==3*sum(d)
    # A simultaneous arbitrary pattern of logical occupations.
    occup=tuple(map(int,rng.integers(0,5,m)))
    y=u[0]
    offsets=[(v*(n//5))%n for v in occup]
    lock=(y,y,y,tuple((a+d)%n for a,d in zip(y,offsets)))
    ls=shear(lock,theta,LAYERS,n)
    dot=lambda a,b:sum(z*w for z,w in zip(a,b))
    phase=G(space,ls,n)-dot(occup,ls[0])-corrected(space,lock,theta,n)
    assert (phase+dot(occup,y)+3*dot(occup,theta))%n==0
    return int(any(d)),int(charge%n!=0)

def one_axis(space,n,rng):
    # Retain the same four-occupation cutoff r=12 in every run.
    m=space[2]
    test=rng.integers(0,5,m)
    test[0]=4
    y=tuple(map(int,rng.integers(0,n,m)))
    u=(y,y,y,tuple((v+int(t)*(n//5))%n for t,v in zip(test,y)))
    data=[]
    base=list(map(int,rng.integers(0,n,m)))
    for a in range(n):
        theta=tuple([a]+base[1:])
        s=shear(u,theta,LAYERS,n)
        old=G(space,s,n)-sum(int(t)*x for t,x in zip(test,s[0]))
        data.append([(old-f)%n for f in [F(space,u,theta,n),corrected(space,u,theta,n)]])
    amps=np.fft.ifft(np.exp(2j*np.pi*np.array(data)/n),axis=0)
    w=abs(amps)**2
    assert np.allclose(w.sum(axis=0),1)
    assert abs(w[12,1]-1)<1.e-12 and w[13:n-12,1].sum()<1.e-24
    return w[13:n-12,0].sum()

if __name__=='__main__':
    rng=np.random.default_rng(258)
    for name,space in [('S3',triangulation(boundary())),('T3',triangulation(torus(3)))]:
        counts=[exact(space,n,rng) for n in (27,29,33,64) for _ in range(40)]
        print(name,'160 full-space shifts, simultaneous occupation patterns and star increments passed.')
        print('  nonzero increments and nonzero charge mod N',*map(sum,zip(*counts)))
        assert min(map(sum,zip(*counts)))>0
        for n in (27,29,64):
            loss=one_axis(space,n,rng)
            print(f'  N={n:2d} one frozen-axis loss before {loss:.7f}, after below 1e-24. Corrected p=12.')
