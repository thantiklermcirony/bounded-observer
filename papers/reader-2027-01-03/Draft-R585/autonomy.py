"""R585 autonomous controller. Direct propagation with all clock returns retained."""
from math import pi,sin,sqrt,exp,ceil,comb
import numpy as np

def bound(L,D=5,T=1.,beta=pi,M=pi*pi):
    o=pi/((D+2)*T)
    ang=[o*T*(j+1)/2 for j in range(D+1)]
    phi=o*T/4
    width=exp(-L*phi**2)
    A=2*(D+1)*beta/o*sqrt(2*pi/L)
    B=2*beta/o*sum((3/sin(2*u)+width/(2*phi))/L for u in ang)
    B+=4*M*(D+1)/(o*o*L)
    return min(1,A+width,B+(A+sqrt(width))**2)

def crossing():
    count=0
    for L in (12,37,66,257):
        for a in [pi*j/14 for j in range(1,7)]:
            p=sin(a)**2
            k=ceil(L*p)
            for j in range(65):
                x=j*pi/128
                v=sin(x)**2
                # Probability of crossing the incorrect side at x.
                ix=range(k,L+1) if x<a else range(k)
                prob=sum(comb(L,i)*v**i*(1-v)**(L-i) for i in ix)
                assert prob<=exp(-L*(x-a)**2)+1.e-12
                count+=1
    print("Direct binomial tail comparisons",count)

def link(data,j,D,back=False):
    # p, hidden level, stock bit mask, pointer. No gate touches the hidden level.
    if j is None:return data
    p,h,b,u=data
    if back and j and (b>>j)&1:
        if u==D:u=j-1
        elif u==j-1:u=D
    if not j or u==D:
        v=(b>>j)&1
        b^=(p^v)<<j
        p=v
    if not back and j and (b>>j)&1:
        if u==D:u=j-1
        elif u==j-1:u=D
    return (p,h,b,u)

def check_gate():
    checks=0
    for D in range(1,7):
        for b in range(2**(D+1)):
            for j in range(D+1):
                for u in range(D+1):
                    for p in (0,1):
                        inp=(p,0,b,u)
                        out=link(inp,j,D)
                        assert link(out,j,D,True)==inp
                        assert p+b.bit_count()==out[0]+out[2].bit_count()
                        checks+=1
    print("All reset and stop gates, inverse maps and charge",checks)

def sector(L,p,h,D=5):
    # Exact reachable component. All entries are real after removing a scalar.
    # Cursors 0..L. Remove L*omega/2 from clock and 2*pi*count-pi/2 from data.
    o=pi/(D+2)
    gates={ceil(L*sin(o*(j+1)/2)**2):j for j in range(D+1)}
    assert len(gates)==D+1
    hops=[o/2*sqrt(j*(L+1-j)) for j in range(L+1)]
    basis=[(0,p,h,(1<<D)-1,D)]
    idx={basis[0]:0}
    edges=[]
    total=p+h+D
    for x,p,h,b,u in basis:
        assert p+h+b.bit_count()==total
        row=[]
        data=p,h,b,u
        if x>0:row.append(((x-1,*link(data,gates.get(x),D,True)),hops[x]))
        if x<L:row.append(((x+1,*link(data,gates.get(x+1),D)),hops[x+1]))
        if 0<p+h<D:
            row.append(((x,1-p,h+2*p-1,b,u),pi/2))
        else:
            row.append(((x,p,h,b,u),pi/2 if p+h==0 else -pi/2))
        for w,z in row:
            if w not in idx:
                idx[w]=len(basis)
                basis.append(w)
        edges.append({idx[w]:z for w,z in row})
    n=len(basis)
    cols=np.zeros((3,n),int)
    vals=np.zeros((3,n))
    for i,row in enumerate(edges):
        for j,(w,z) in enumerate(row.items()):
            assert edges[w][i]==z
            cols[j,i]=w
            vals[j,i]=z
    return cols,vals,np.array(basis)[:,-1],L*o/2+pi/2

def run(L,p,h,times,D=5,dense=False):
    cols,vals,pointer,R=sector(L,p,h,D)
    n=len(pointer)
    # Chebyshev expansion via cosine coefficients from a long FFT grid.
    # Check against full diagonalization on small components.
    def apply(v):return (v[cols]*vals).sum(axis=0)/R
    r=int(1.4*R*max(times)+65)
    N=4*r
    cs=np.cos(2*pi*np.arange(N)/N)
    C=np.fft.fft(np.exp(-1j*R*np.outer(times,cs)),axis=1)[:,:r]/N
    C[:,1:]*=2
    assert abs(C[:,-3:]).max()<5e-13
    x=np.zeros(n)
    x[0]=1.
    y=apply(x)
    result=C[:,0,None]*x+C[:,1,None]*y
    for j in range(2,r):
        x,y=y,2*apply(y)-x
        result+=C[:,j,None]*y
    assert abs((abs(result)**2).sum(axis=1)-1).max()<1.e-10
    if dense:
        H=np.zeros((n,n))
        for j in range(3):H[np.arange(n),cols[j]]+=vals[j]
        assert np.max(abs(H-H.T))<1.e-13
        E,U=np.linalg.eigh(H)
        actual=(np.exp(-1j*np.outer(times,E))*U[0])@U.T
        assert np.max(abs(result-actual))<1.e-11
    prob=np.array([np.bincount(pointer,weights=abs(v)**2,minlength=D+1) for v in result])
    return prob,n

def study():
    times=np.linspace(6.5,7,5)
    inputs=np.array([[32,16,8,4,2,1],[32,16,1,11,2,1]])/93
    ideal=np.array([[3,6,12,24,48,0],[3,13,12,17,48,0]])/93
    print("Direct five-reload simulation at 5 inspection times between 6.5 and 7")
    print("L, largest reachable component, max TV error per input, record TV at 7")
    for L in [14,56,112,224]:
        laws=np.zeros((2,len(times),6))
        maxsize=0
        for p in (0,1):
            for h in range(5):
                prob,n=run(L,p,h,times,dense=(L==14 and p+h>=2))
                laws+=inputs[:,p+h,None,None]*prob[None,:,:]
                maxsize=max(maxsize,n)
        dev=(abs(laws-ideal[:,None,:]).sum(axis=2)/2).max(axis=1)
        observed=abs(laws[0,-1]-laws[1,-1]).sum()/2
        print(L,maxsize,f"{dev[0]:.8f} {dev[1]:.8f} {observed:.8f}")
    assert max(dev)<.007 and abs(observed-7/93)<.0003
    print("Ideal contrast",f"{7/93:.8f}")

if __name__=="__main__":
    check_gate()
    crossing()
    study()
    print("Conservative analytic upper bounds over the entire interval")
    for L in (100000,1000000,2500000,5000000,10000000):
        print(L,f"{bound(L):.10f}")
    assert bound(5000000)<.01
