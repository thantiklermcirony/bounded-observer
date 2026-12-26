"""R207. Fixed comparison detectors on folded, exchange-symmetric angles.
The finite quadratures test the response formula, not the locality limit.
"""
from math import comb, sqrt
import numpy as np
from numpy.polynomial.legendre import leggauss, legvander

top=128
indices=np.arange(0,top+1,2)
nodes,weights=leggauss(160)

def rule(a=0.):
    x=a+(1-a)*(nodes+1)/2
    w=(1-a)*weights/2
    F=legvander(x,top)[:,indices]*np.sqrt(2*indices+1)
    return x,w,F

def near(x,y,tol=2.e-10):
    assert np.max(abs(np.asarray(x)-y))<tol

def F0(n):
    return (-1)**(n//2)*sqrt(2*n+1)*comb(n,n//2)/2**n

def gain(l,j):
    L,J=l*(l+1),j*(j+1)
    return -F0(l)*F0(j)*(L+J)/(((l-j)**2-1)*(l+j)*(l+j+2))

def hard(a):
    p=legvander(np.array([a]),top)[0]
    f=p[indices]*np.sqrt(2*indices+1)
    g=indices*np.sqrt(2*indices+1)*(p[indices-1]-a*p[indices])
    # g_n=(1-a^2)F'_n(a), including g_0=0.
    D=(indices*(indices+1))
    gap=D[:,None]-D[None,:]
    numerator=2*(np.outer(g,f)-np.outer(f,g))
    return np.divide(numerator,gap,out=np.zeros_like(numerator),where=(gap!=0))

x,w,F=rule()
near(F.T@(w[:,None]*F),np.eye(len(indices)))
linear=F.T@((w*x)[:,None]*F)
adjacent=F.T@((w*(2*x*x-1))[:,None]*F)
rows,cols=np.tril_indices(len(indices),-1)
for r,c in zip(rows,cols):
    l,j=int(indices[r]),int(indices[c])
    v=gain(l,j)
    near(linear[r,c],v)
    assert abs(v)>1/(2*((l-j)**2-1))
    if l>j+2:near(adjacent[r,c],0.)
    else:assert adjacent[r,c]>.5
print(len(rows),"even pairs through l=128 passed exact linear response, lower bound and adjacent control.")

cuts=[.1,.5,1/sqrt(3),sqrt(3/7),.87]
checks=0
for a in cuts:
    y,u,G=rule(a)
    h=hard(a)
    near((2*G.T@(u[:,None]*G))[rows,cols],h[rows,cols])
    # Wronskian bound for each pair of consecutive even references.
    p=legvander(np.array([a]),top)[0]
    v=p[indices]*np.sqrt(2*indices+1)
    dv=indices*np.sqrt(2*indices+1)*(p[indices-1]-a*p[indices])/(1-a*a)
    for r in range(1,len(indices)-1):
        l=int(indices[r])
        b=(l+1)*(l+2)/((2*l+3)*sqrt((2*l+1)*(2*l+5)))
        near(b*(dv[r+1]*v[r]-v[r+1]*dv[r]),2*a*(v[:r+1]@v[:r+1]))
        A=(l+2)*(l+3)
        D=indices[:r]*(indices[:r]+1)
        t=a*np.maximum(abs(v[:r]),2*abs(dv[:r])/A)/sqrt(2*l+5)
        bound=2*(1-a*a)*t/(A-D)
        assert np.all(np.maximum(abs(h[r,:r]),abs(h[r+1,:r]))>=bound)
        checks+=r
near(hard(sqrt(3/7))[2,0],0.,1.e-13)
print(len(rows)*len(cuts),"hard-bin gains checked including the j=0, l=4 blind bin at sqrt(3/7).")
print(checks,"two-reference lower bounds passed, including thresholds at roots.")
print(" j=0    l    linear gain    hard gain at 1/2")
for l in (2,4,8,16,32,64,128):
    print("     %4d   % .9f     % .9f" % (l,gain(l,0),hard(.5)[l//2,0]))

# D=(1+x)/2 folded to [0,1], or D=1 on the outer bin.
# Lost events score zero acceptance, with no renormalization.
rng=np.random.default_rng(20791)
count=0
for a in [None]+cuts:
    y,u,G=rule() if a is None else rule(a)
    d=(1+y)/2 if a is None else np.ones_like(y)
    C=linear if a is None else hard(a)
    for _ in range(160):
        r,c=sorted(rng.choice(len(indices),size=2,replace=False),reverse=True)
        z=rng.uniform(.05,.98)*np.exp(2j*np.pi*rng.uniform())
        p=[]
        for lam in (1.,-1.,-1j,1j):
            amp=(G[:,r]+lam*z*G[:,c])/sqrt(2)
            prob=float(u@(d*abs(amp)**2))
            assert -.00000001<=prob<=(1+abs(z)**2)/2+1.e-9
            p.append(prob)
        R=p[0]-p[1]+1j*(p[2]-p[3])
        near(R,C[r,c]*z)
        if abs(C[r,c])>1.e-5:
            near(R/C[r,c],z,2.e-7)
            count+=1
print("960 four-setting tests with leakage checked.")
print(count,"complex inversions tested above a 1e-5 absolute gain cutoff.")

# Empirical tails for two fixed thresholds. A zero of F_2 at 1/sqrt(3)
# removes the jump, but the derivative still has a jump.
for a,j in [(.5,0),(1/sqrt(3),2)]:
    c=hard(a)[:,j//2]
    assert all(np.max(abs(c[indices>=n]))>n**(-5) for n in [16,32,64,96])
print("Two high-mode tails retained detectable coefficients in these finite examples.")
