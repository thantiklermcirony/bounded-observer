"""Unknown geometric scales. Explicit probabilities with the target still attached."""
import numpy as np
from functools import reduce
from scipy.linalg import expm
def kron(*ops):return reduce(np.kron,ops)
o,i,f=np.eye(3)
P=np.eye(3)-np.outer(o,o)
Q=np.outer(f,f)
L=np.outer(f,i)
Y=np.outer(f,o)+np.outer(o,f)
def plus(u):return (o+u)/np.sqrt(2.)
def dark(u):return (o-u)/np.sqrt(2.)
def effect(u):return np.outer(dark(u),dark(u))
B=np.array([[.3+.4j,.7j],[.2+.35j,-.1j]])
assert np.linalg.norm(B,2)<1
T=np.array([0.,.65,1.7,2.3])
law=np.array([.07,.37,.43,.13])
sigma=np.sqrt(law@(T*T))
a,b,r,q=.64,.89,.5,2/3
def settings(k):return a*r**k,b*q**k
def readings(K,starts,questions,scale=1.,flip=1.,project=False):
    n=len(K)
    def slot(M,j):return kron(*(M if j==k else np.eye(3) for k in range(n)))
    h=kron(np.eye(3**n),np.diag([0.,1.76]))+0j
    for j,k in enumerate(K):
        g,w=settings(k)
        hop=flip*g*kron(slot(L,j),B/flip)
        h+=hop+hop.T.conj()+kron(slot(2*g*P+w*Q,j),np.eye(2))
    u=kron(*(plus(v) for v in starts),[1.,0.])
    mats=[kron(*row,np.eye(2)) for row in questions]
    state=[expm(-1j*(t/scale)*(scale*h))@u for t in T]
    if project: # squared amplitudes for very rare joint projectors
        return np.array([[np.linalg.norm(m@x)**2 for x in state] for m in mats])
    return np.array([[np.vdot(x,m@x).real for x in state] for m in mats])
def amplitude(k,u):
    z=readings([k],[u],[[effect(u)]])[0]
    return np.sqrt(law@z)
def infer(k):
    x=amplitude(k,i)
    y=amplitude(k,f)
    g,w=settings(k)
    for p,m in [(x,g),(y,g+w/2)]:
        assert abs(p-sigma*m)<=1.25*m*m*np.sqrt(law@T**4)+1e-12
    return np.array([x,2*(y-x)])
print('Two geometric ratios. Truth %.7f %.7f.'%(r,q))
for k in [2,4,8,12,16]:
    d=infer(k+1)/infer(k)
    print('k=%2d   %.7f %.7f'%(k,*d))
assert np.max(abs(d-[r,q]))<.0001
base=readings([1],[i],[[Y]])[0]
for s,l in [(8,1),(1,2),(2,4)]:
    assert np.max(abs(base-readings([1],[i],[[Y]],s,l)[0]))<1e-13
print('Absolute scale and independent flip normalization ambiguities passed.')
print('Count   k    joint click rate   weighted bit    ideal limit')
for n in [1,2]:
    true=law@((T/sigma)**(2*n)*base)
    for k in [2,4,6,8]:
        keys=list(range(k,k+n))
        prod=np.prod([amplitude(j,i)**2 for j in keys])
        E=[effect(i)]*n
        bit,rate=readings([1]+keys,[i]*(1+n),[[Y]+E,[np.eye(3)]+E])@law
        print('%3d   %2d   %.5e       %.7f    %.7f'%(n,k,rate,bit/prod,true))
    assert abs(true-bit/prod)<.004
# For one unknown complex port mean, the leading real Y response is
# Re[-i <B> int_0^T exp(-i w tau) d tau]. Invert two independent rows.
def row(w,t):
    z=np.expm1(-1j*w*t)/w
    return [z.real,-z.imag]
# Test time-specific real outputs on two different weak slots, keeping their gaps.
def recover(k):
    s=[k,k+1]
    M=np.array([row(settings(j)[1],T[-1]) for j in s])
    y=[readings([j],[i],[[Y]])[0,-1]/settings(j)[0] for j in s]
    return np.linalg.solve(M,y),np.linalg.cond(M)
print('One port at the last support time. True mean 0.3 + 0.4i.')
for k in [4,8,12,16]:
    h,c=recover(k)
    print('k=%2d   %.6f %+.6fi   condition %.1f'%(k,*h,c))
assert np.max(abs(h-[.3,.4]))<.05

# Blind inversion for two elapsed times, given exact finite-setting probabilities.
T=np.array([.73,1.93])
law=np.array([.61,.39])
sigma=np.sqrt(law@(T*T))
base=readings([1],[i],[[Y]])[0]
def inverse(m2,m3,raw,weighted):
    v,w=np.linalg.solve([[1.,1.],[1.,m2]],[-m2,-m3])
    z=np.sort(np.roots([1,w,v]))
    assert np.isrealobj(z) and z[0]<1<z[1] and z[0]>0
    V=np.array([np.ones(2),z])
    p=np.linalg.solve(V,[1.,1.])
    m=np.linalg.solve(V,[raw,weighted])/p
    return np.sqrt(z),p,m
print('Unknown binary times. Fitted t/RMS, probability and conditional signs.')
for k in (2,4,6):
    m=[]
    for n in (2,3):
        ids=list(range(k,k+n))
        rare=readings(ids,[i]*n,[[effect(i)]*n],project=True)[0]@law
        m.append(rare/np.prod([amplitude(j,i)**2 for j in ids]))
    weighted=(readings([1,k],[i,i],[[Y,effect(i)]])[0]@law)/amplitude(k,i)**2
    t,p,bits=inverse(*m,base@law,weighted)
    print('k=%d   %.5f %.5f   %.5f %.5f   %+.5f %+.5f    triple %.4e'%(k,*t,*p,*bits,rare))
print('true  %.5f %.5f   %.5f %.5f   %+.5f %+.5f'%(*(T/sigma),*law,*base))
assert np.max(abs(t-T/sigma))<.001
assert np.max(abs(p-law))<.001
assert np.max(abs(bits-base))<.001
