"""Exact sparse powers of one static Hamiltonian. Python 3 standard library.
No compiled linear algebra, no downloaded spectra. H is stored as scale*H.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import factorial, comb

# The extra chain at each subset makes the root see s rest energies.
# X_i acts on the subset. D is parity times a tridiagonal matrix,
# plus a shift on the full subset at the far end of that chain.
def machine(d,s,defect=F(1,2),hop=F(1,2)):
    assert d>=2 and s>=1 and 0<=defect<1 and 0<hop<=F(1,2)
    scale=defect.denominator*hop.denominator
    size=(2**d)*s
    ports={}
    alarm=set()
    graph=defaultdict(dict)
    axes=list(range(d))
    def label(u,key):
        return ports.setdefault((u,key),len(ports))*size
    def edge(a,b,w):
        if not w:return
        assert b not in graph[a],(a,b)
        n=scale*w
        assert int(n)==n
        graph[a][b]=int(n)
        graph[b][a]=int(n)
    def wire(a,b,op,weight=1):
        for l in range(s):
            for x in range(2**d):
                i=x*s+l
                if op=='I':
                    edge(a+i,b+i,weight)
                elif op=='D':
                    sign=(-1)**x.bit_count()
                    val=2*sign+(defect if i==size-1 else 0)
                    edge(a+i,b+i,val)
                    if l+1<s:
                        edge(a+i,b+i+1,sign*hop)
                        if a!=b:edge(a+i+1,b+i,sign*hop)
                else:
                    y=x^(1<<op)
                    sign=(-1)**(x&((1<<op)-1)).bit_count()
                    edge(a+i,b+y*s+l,sign)
    for depth in range(d):
        for u in combinations(axes,depth):
            x=label(u,'source')
            if depth:wire(label(u[:-1],'source'),x,u[-1])
            else:wire(x,x,'D')
            for a in ['I','D']+axes:wire(x,label(u,a),a)
            for i in axes:
                y=label(u,('square',i))
                wire(label(u,i),y,i)
                wire(label(u,'I'),y,'I',-1)
                alarm.update(range(y,y+size))
                for j in ['D']+axes[:i]:
                    y=label(u,('pair',i,j))
                    wire(label(u,i),y,j)
                    wire(label(u,j),y,i)
                    alarm.update(range(y,y+size))
    assert len(ports)==(2**d-1)*comb(d+3,2)
    assert all(graph[b][a]==v for a,row in graph.items() for b,v in row.items())
    return graph,scale,alarm,ports,size

def advance(graph,v):
    out=defaultdict(int)
    for a,x in v.items():
        for b,t in graph[a].items():out[b]+=x*t
    return {b:x for b,x in out.items() if x}

def powers(model,depth):
    graph,scale,alarm,ports,size=model
    state={ports[((),'source')]*size:1}
    dark=[]
    for j in range(depth+1):
        dark.append({i:v for i,v in state.items() if i in alarm})
        if j<depth:state=advance(graph,state)
    return dark

def gamma(r,k):
    # Coefficient of y^k in (1-y-y^2)^(-1) (1-y^2)^(-r).
    a,b=1,1
    q=[a]
    for _ in range(k):a,b=b,a+b;q.append(a)
    for _ in range(r):
        for t in range(2,k+1):q[t]+=q[t-2]
    return q[k]

def verify(d,s,hop=F(1,2),delta=F(1,2)):
    m=d+s
    model=machine(d,s,delta,hop)
    graph,scale,alarm,ports,size=model
    p=powers(model,m+2)
    assert not any(p[:m])
    a=delta*hop**(s-1)*gamma(d-1,s-1)
    assert len(p[m])==d
    assert all(F(abs(x),scale**m)==a for x in p[m].values())
    print("d",d,"s",s,"ports",len(ports),"highest vanishing power",m-1,
          "first",m,"squared coefficient before factorial",d*a*a)
    base=machine(d,s,F(0),hop)
    assert not any(powers(base,m+8))

def readout(model,ts,N=116):
    """A time grid with rational amplitudes and a rigorous error bound."""
    graph,scale,alarm,ports,size=model
    B=F(max(sum(map(abs,row.values())) for row in graph.values()),scale)
    p=powers(model,N)
    # Convert Taylor coefficients to integers with a common denominator.
    results=[]
    nfact=factorial(N)
    coeff=[nfact//factorial(k)*(-1)**(k//2) for k in range(N+1)]
    for t in ts:
        t=F(t)
        a,b=t.numerator,t.denominator*scale
        den=nfact*b**N
        out=defaultdict(int)
        for k,vs in enumerate(p):
            num=coeff[k]*a**k*b**(N-k)
            for i,v in vs.items():out[(i,k%2)]+=num*v
        prob=F(sum(x*x for x in out.values()),den**2)
        err=(B*t)**(N+1)/factorial(N+1)
        # Duhamel integral for the vector Taylor remainder. Rounding
        # to 13 decimal places in the printed results is separate.
        assert (2+err)*err < F(1,10**17),(float(B),float(t),float(err))
        results.append(prob)
    return B,results

def main():
    print("Same apparatus for all s, one root input. Couplings in model units.")
    for d in (2,3,4):
        for s in (1,2,3,5,8):verify(d,s)
    print("Unshifted controls give exact zero at every sampled power.")
    times=[F(i,4) for i in range(1,9)]
    print("Time        s=1             s=2             s=4")
    rows=[]
    for s in [1,2,4]:
        B,q=readout(machine(3,s),times)
        rows.append(q)
    for t,vs in zip(times,zip(*rows)):
        print(f"{float(t):.2f}",*(f"{float(x):.13f}" for x in vs))
    print("Every displayed probability uses order 116, squared-norm truncation error < 1e-17.")
    print("PASS")
if __name__=='__main__':main()
