"""Uniform environment. A closed mode of a dissipative channel.
Python with NumPy. Distances/angles supplied. No measured data."""
from math import sqrt,exp,log,ceil
import numpy as np
from reader import transition,near

def matrices(z,i):
    n=len(z)
    w=np.sqrt(z[i:i+2])
    block=2*np.outer(w,w)/np.dot(w,w)-np.eye(2)
    R=np.eye(n)
    R[i:i+2,i:i+2]=block
    gate=np.diag([1.,0.,0.,-1.])
    gate[np.ix_([2,1],[2,1])]=block
    near(gate@gate,np.eye(4))
    return R,np.kron(np.eye(2**i),np.kron(gate,np.eye(2**(n-i-2))))

def explicit():
    rng=np.random.default_rng(1683)
    cnt=0
    for d in (2,3,4,5):
        z=np.array([1.]+[.25/(d-1)]*(d-1)+[1.])
        ops=[matrices(z,i) for i in range(d)]
        first=np.diag(np.repeat([1.,-1.],2**d))
        last=np.diag(np.tile([1.,-1.],2**d))
        for _ in range(30):
            H=np.eye(d+1)
            G=np.eye(2**(d+1))
            for i in rng.integers(d,size=5*d):
                R,Q=ops[i]
                H=R@H
                G=Q@G
            near(np.trace(last@G@first@G.T)/len(G),H[-1,0]**2)
            cnt+=1
    print(cnt,'full many-body comparisons with one prepared site and one local reading.')
def first_moment():
    print('Distance, guaranteed ticks, mean transfer amplitude, guaranteed bit success from that amplitude')
    for d in (4,8,16,32,64,128,256):
        z=np.array([1.]+[.25/(d-1)]*(d-1)+[1.])
        P=transition(d,z)
        H=np.sqrt(z[:,None]/z[None,:])*P
        near(H,H.T)
        V=sum(z)
        near(V,2.25)
        near(H@np.sqrt(z),np.sqrt(z))
        ticks=ceil(72*d*(d-1)*log(45/2))
        lower=1/V-exp(-ticks/(72*d*(d-1)))
        val=np.linalg.matrix_power(H,ticks)[-1,0]
        assert val>=lower>.399999 and val**2<exp(-d*d/(2*ticks))
        print('%3d %8d %.8f %.8f'%(d,ticks,val,(1+val**2)/2))

def second_moment():
    # Exact finite sums over all disjoint matchings on a short wire, then
    # matrix powers for both moments. No sampling or truncation in time.
    from itertools import product
    print('Distance, ticks, squared mean, second moment, one-bit success')
    for d in (2,3,5,7,9):
        n=d+1
        z=np.array([1.]+[.25/(d-1)]*(d-1)+[1.])
        P=transition(d,z)
        H=np.sqrt(z[:,None]/z[None,:])*P
        channels=[]
        for i in range(d):
            R=np.eye(n)
            w=np.sqrt(z[i:i+2])
            R[i:i+2,i:i+2]=2*np.outer(w,w)/np.dot(w,w)-np.eye(2)
            channels.append(((np.eye(n)+R)/2,(np.eye(n*n)+np.kron(R,R))/2))
        counts={}
        for mask in product((0,1),repeat=d):
            m=(0,)+mask+(0,)
            hits=tuple(i for i in range(d) if m[i:i+3]==(0,1,0))
            counts[hits]=counts.get(hits,0)+1
        K=np.zeros_like(P)
        G=np.zeros((n*n,n*n))
        for hits,count in counts.items():
            A,B=np.eye(n),np.eye(n*n)
            for i in hits:
                A=A@channels[i][0]
                B=B@channels[i][1]
            K+=count*A/2**d
            G+=count*B/2**d
        near(K,H)
        near(G,G.T)
        assert np.linalg.eigvalsh(G).min()>-1e-10
        ticks=ceil(72*d*(d-1)*log(45/2))
        val=np.linalg.matrix_power(H,ticks)[-1,0]
        var2=np.linalg.matrix_power(G,ticks)[-1,0]
        assert var2>=val**2-1e-10 and var2<=.5+1e-10
        print(d,ticks,'%.7f %.7f %.7f'%(val**2,var2,(1+var2)/2))
if __name__=='__main__':
    explicit()
    first_moment()
    second_moment()
    print('PASS. A comparison with ordinary random swaps at the same geometry uses different dynamics.')
