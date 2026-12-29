"""Independent checks of the no-error rehearsal bound. Python 3.11+, no packages."""
from fractions import Fraction as F
from itertools import product


def rank_tables():
    cases = 0
    for m in product(range(1,6),repeat=4):
        if sum(m)>8:
            continue
        split = m[0]*m[3]==m[1]*m[2]
        if split:
            assert min(m[1],m[2])==1 or m==(2,2,2,2)
        else:
            assert min(m)==1
        cases += 1
    assert cases==70
    print(cases,"positive rank tables of total at most eight checked.")


def local_frame():
    """Reject F = u p t sqrt(s v) > 6/25. Closed real boxes, endpoints scaled by N."""
    N=2**18
    num,den=6,25
    # Coordinates u,t,v,p,s. The symmetric product bound gives u,p > 4/5.
    stack=[((4*N//5,0,0,4*N//5,0),(N,N,N,N,N))]
    step=0
    while stack:
        step+=1
        lo,hi=stack.pop()
        a,b,c,d,e=lo
        x,y,z,m,n=hi
        if a+b+c>2*N or b+d+e>2*N:
            continue
        z=min(z,2*N-a-b)
        n=min(n,2*N-d-b)
        x=min(x,2*N-b-c)
        y=min(y,2*N-a-c,2*N-d-e)
        m=min(m,2*N-b-e)
        # Three upper bounds for F^2. Each rejection can cover a continuum.
        if (x*y*m*den)**2*z*n <= num**2*N**8:
            continue
        if (x*(2*N-x)*den)**2*min(m*m*y*n,N**4//4) <= 4*num**2*N**8:
            continue
        if (m*(2*N-m)*den)**2*min(x*x*y*z,N**4//4) <= 4*num**2*N**8:
            continue
        # T/N lower bounds the outgoing sum. g/(h*N) upper bounds D_x.
        T=max(195*N//100,b+d+e)
        if b and c:
            h=b*c
            g=y*h+(N-a)*max(n*c,m*b)
            w=T*h-2*g
            if w>0 and w*w*N*N>T**3*(2*N-T)*h*h:
                continue
        hi=(x,y,z,m,n)
        j=max(range(5),key=lambda i:hi[i]-lo[i])
        if hi[j]-lo[j]<2:
            raise RuntimeError(("box unresolved",lo,hi))
        mid=(lo[j]+hi[j])//2
        stack.append((lo,hi[:j]+(mid,)+hi[j+1:]))
        stack.append((lo[:j]+(mid,)+lo[j+1:],hi))
    print(step,"closed boxes visited. No local product greater than 6/25.")


def opposite_B():
    """An exact six-state walk with two extra spectators. Signed rational amplitudes."""
    den=169275
    U=[
        [45285,73800,129720,-39720,43200,29760],
        [152008,-54885,-2064,6144,-23320,-44152],
        [4552,118960,-14491,43136,-60280,-93688],
        [-39720,-43200,29760,-45285,73800,-129720],
        [-6144,-23320,44152,152008,54885,-2064],
        [43136,60280,-93688,-4552,118960,14491]]
    for i,j in product(range(6),repeat=2):
        assert sum(U[i][k]*U[j][k] for k in range(6))==(i==j)*den**2
    labels=[0,1,1,3,2,2]
    v=[1,0,0,0,0,0]
    for b in (1,1,2,3,2,2,1,0):
        v=[sum(x*y for x,y in zip(row,v)) if a==b else 0
           for row,a in zip(U,labels)]
    q=F(v[0]**2,den**16)
    assert F(3588,100000)<q<F(3589,100000)
    print("Compatible eight-dimensional rival for B. One lap:",float(q))
    print("Twelve confirmation laps, given the closing training hit:",float(q**12))


def opposite_A():
    # |0>, |1a>, |1b>, |2a>, |2b>, |3a>, |3b>, and spectator |1c>.
    # On columns 0 and 3b, rows 0 and 1a, amplitudes [[1,2^.5],[2^.5,-1]]/sqrt(3).
    # Other five active columns shift forward. Spectator fixed.
    indices=[0,1,1,2,2,3,3,1]
    ranks=[indices.count(i) for i in range(4)]
    assert ranks==[1,3,2,2] and ranks[0]*ranks[3]!=ranks[1]*ranks[2]
    p=F(1,3)*(1-F(1,3))**2
    assert p==F(4,27)
    print("Incompatible eight-dimensional rival for A. One lap:",p)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Require assertions.")
    rank_tables()
    opposite_A()
    opposite_B()
    local_frame()
    A=F(4,27)**12
    B=F(6,25)**23/4
    assert F(16,3125)**12 < B < F(1,16)**12 < A
    print("Upper bounds on exact confirmation given training, A and B:",float(A),float(B))
