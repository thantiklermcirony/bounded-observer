"""Deterministic check on one shrinking five-door configuration. No Monte Carlo."""
import numpy as np
if not __debug__:raise RuntimeError('Enable assertions')
def dagger(a):return a.conj().T
def ray(a,b):return max(0.,1-abs(np.trace(a@dagger(b))/len(a))**2)
def wave(a,s):
    v,t=np.linalg.eigh(a)
    return (t*np.exp(1j*v*s))@dagger(t)
def turn(a,k):
    return np.linalg.matrix_power(a,k)
rng=np.random.default_rng(560)
q=6
I=np.eye(q)
def sample():
    h=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
    h=(h+dagger(h))/2
    return (h-h.trace()/q*I)/np.sqrt(q)
a,b,c=sample(),sample(),sample()
alpha=.8
x,y=wave(a-c,alpha),wave(b-c,alpha)
pred=ray(x,I),ray(x@y,y@x)
print('Single constructed example. q=6. k=0.8 beta^(1/4).')
print('k, single return distance, twice/single, k-return distance, order distance')
for k in (4,16,64,256,1024):
    e=alpha/k
    u=wave(a,e)@dagger(wave(c,e))
    v=wave(b,e)@dagger(wave(c,e))
    s,t=turn(u,k),turn(v,k)
    ratio=ray(u@u,I)/ray(u,I)
    values=ray(s,I),ray(s@t,t@s)
    print(k,*['%.7f'%z for z in (ray(u,I),ratio,*values)])
print('predicted limiting k-return and order distances',*['%.7f'%x for x in pred])
assert abs(ratio-4)<.0001 and max(abs(x-y) for x,y in zip(pred,values))<.002
assert min(pred)>.05
