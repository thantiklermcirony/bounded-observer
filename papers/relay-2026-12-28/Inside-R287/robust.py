"""R287. Exact support loss from a Gram matrix, direct trace distance,
and a lower and upper bound based on holding statistics. No randomness.
"""
from math import cos, sin, sqrt, expm1, log1p, pi, comb
import numpy as np
from breaks import shifts,gram
from gap import dark_budget

def length(s):
    return s+1+(s==2)

def joint(s,n,theta):
    (_,a,b),eta,h=shifts(s)
    d=s+1
    t=((1+np.exp(1j*theta))*np.eye(d*d)+np.kron(a,a)+np.kron(b,b))/eta
    return np.linalg.matrix_power(t,n).reshape(d,d,d,d).transpose(0,2,1,3).reshape(d*d,d*d)

def loss(s,theta):
    # C = Gamma^* U Gamma. L is an injectivity length.
    n=length(s)
    g=gram(s,n)
    c=joint(s,n,theta)
    v=shifts(s)[2]
    return float(1-np.kron(v,v)@np.diag(c.conj().T@np.linalg.solve(g,c)).real)

def exact(s,n,theta):
    # Signed Gram reduction. The spectra off zero coincide.
    g=gram(s,n)
    c=joint(s,n,theta)
    u=np.block([[g,c],[c.conj().T,g]])
    d,V=np.linalg.eigh(u)
    assert min(d)>-1.e-10
    a=V*np.sqrt(np.maximum(0,d))
    w=np.kron(shifts(s)[2],shifts(s)[2])
    return np.abs(np.linalg.eigvalsh(a.conj().T@(np.r_[w,-w][:,None]*a))).sum()/2

def envelope(s,n,t):
    # Count a crossed holding port at least once. The upper bound
    # uses the overlap of the two particular purifications.
    p=1/(2+2*cos(pi/(s+2)))
    x=sin(t/2)**2
    return -expm1(n*log1p(-2*p*x)),sqrt(-expm1(n*log1p(-4*p*(1-p)*x)))

def conditional(s,n,t):
    # Keep the hold/no-hold record and compare the surviving hold qubits.
    p=2/(2+2*cos(pi/(s+2)))
    return sum(comb(n,k)*p**k*(1-p)**(n-k)*sqrt(-expm1(k*log1p(-sin(t/2)**2)))
               for k in range(n+1))

def literal(s,n,t):
    from itertools import product
    (_,a,b),eta,v=shifts(s)
    ops=[np.eye(s+1)]*2+[a,b]
    data=[];ph=[]
    for word in product(range(4),repeat=n):
        m=np.eye(s+1)
        for i in word:m=ops[i]@m
        data.append(m.flatten()/eta**(n/2))
        ph.append(np.exp(1j*t*word.count(0)))
    g=np.array(data)
    f=np.array(ph)[:,None]*g
    w=np.kron(v,v)
    r=(g*w)@g.T
    q=(f*w)@f.conj().T
    np.testing.assert_allclose(r.diagonal(),q.diagonal(),atol=2.e-15)
    np.testing.assert_allclose(g.T@f,joint(s,n,t),atol=2.e-15)
    if n==length(s):
        np.testing.assert_allclose(loss(s,t),1-np.trace(g@np.linalg.pinv(g)@q),atol=2.e-13)
    assert abs(exact(s,n,t)-np.abs(np.linalg.eigvalsh(q-r)).sum()/2)<2.e-7

def budgets(s):
    m=dark_budget(s)
    v=shifts(s)[2]
    w=1/np.sqrt(np.kron(v,v))
    f=w[:,None]*gram(s,m)*w
    u=np.linalg.eigvalsh(f)
    assert min(u)>=31/32 and max(u)<=33/32
    assert 2*(min(u)/max(u))**3-1>3/5

if __name__=='__main__':
    for s in range(1,9):budgets(s)
    for s in (1,2,3):
        for n in (1,2,3,4):literal(s,n,.17)
    print('12 literal block comparisons and 8 coarse Gram checks passed.')
    tests=0
    for s in range(1,7):
        for t in (.01,.07,.24):
            e=loss(s,t)
            # One h/k minus outcome already supplies this lower bound.
            assert 2*sin(t/2)**2/shifts(s)[1] <= e+1.e-12 <= (length(s)*t)**2
            for n in (1,2,5,16,64,256,512):
                a,b=envelope(s,n,t)
                u=conditional(s,n,t)
                d=exact(s,n,t)
                assert a<=u+1.e-10 and u<=d+2.e-7 and d<=b+2.e-7
                tests+=1
    print(tests,'trace-distance comparisons passed.')
    s,t=4,.01
    print('Width 4, phase 0.01 radians on h, support loss %.9f'%loss(s,t))
    print('cells    hold flag     trace distance   purification bound')
    for n in (1,5,100,1000,10000,100000,1000000):
        a,b=envelope(s,n,t)
        d=exact(s,n,t)
        assert a<=d+2.e-7 and d<=b+2.e-7
        print('%7d %13.8f %18.8f %19.8f'%(n,a,d,b))
