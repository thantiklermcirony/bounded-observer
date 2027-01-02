"""Replayed token dictionary followed by closed, unlabelled transport."""
from carried import Reader,probes,targets,wave,td,mat
from symmetry.internal import dag, lost, infer
from itertools import permutations
import numpy as np
if not __debug__:raise RuntimeError("Enable assertions")
rng=np.random.default_rng(521)
q=3
I=np.eye(q)
def sample():
    h=rng.standard_normal((q,q))+1j*rng.standard_normal((q,q))
    h=(h+dag(h))/2
    h-=np.trace(h)*I/q
    return h/np.linalg.norm(h,2)
H=np.array([sample() for _ in range(4)]+[np.zeros_like(I)])
g=wave(sample(),1.2)
pairs=np.array(list(permutations(range(5),2)))[rng.permutation(20)]
i,j=pairs.T
w=probes(q)

def train(tokens):
    # Probabilities used for incidence, ratios of probe responses for the decoder.
    u,v,p,_,_=infer(tokens)
    probes0=w[:,:,0]
    el=np.einsum('ai,kij,aj->ak',probes0.conj(),tokens[p],probes0)
    ratios=np.angle(el*el[0].conj())
    return (u,v),np.linalg.pinv(ratios)

def travel(stream,L,decode,eps):
    reader=Reader(w,L)
    for signal in stream:reader.step(signal)
    rho=reader.out()
    # These coherences are ensemble observables. No claim of one-shot tomography.
    y=np.angle(rho[:,0])
    assert max(abs(y))<np.pi/2
    return eps*(decode@y),rho
print('Replayed calibration, then one unlabelled query per return with no meter resets.')
print('N L: scaled tally norm, forward error, reverse error, other basis error, output order distance')
for n in (16,64,256,1024,4096):
    e=.9/n
    V=np.array([wave(h,e) for h in H])
    x=V[i]@dag(V[j])
    u=dag(V[j])@V[i]
    phases=np.exp(2j*np.pi*rng.random((20,1,1)))
    y=g@x@dag(g)*phases
    (a,b),decoder=train(x)
    (A,B),decoder2=train(y)
    assert np.array_equal(a,A) and np.array_equal(b,B)
    (ra,rb),_=train(u)
    assert np.array_equal(ra,b) and np.array_equal(rb,a)
    ids=np.repeat([1,3,8,11],n//4)
    truth=e*(np.bincount(a[ids],minlength=5)-np.bincount(b[ids],minlength=5))[:4]
    assert np.linalg.norm(truth)>.1
    L=int(np.sqrt(n))
    m,p=travel(x[ids],L,decoder,e)
    r,o=travel(x[ids[::-1]],L,decoder,e)
    z,_=travel(y[ids],L,decoder2,e)
    errors=[np.linalg.norm(v-truth) for v in (m,r,z)]
    print(n,L,*['%.7f'%v for v in (np.linalg.norm(truth),*errors,td(p,o))])
assert max(errors)<.04

print('Orientation: e, maximum single-use norm gap / e^2, Bell rejection of false cancellation after floor(1/e^2) repeats')
for e in (1/16,1/32,1/64,1/128,1/256):
    V=np.array([wave(h,e) for h in H])
    x=V[i]@dag(V[j])
    u=dag(V[j])@V[i]
    def test(v):
        tab={tuple(p):v[k] for k,p in enumerate(pairs)}
        # D_01 D_12 D_20 is identity in the forward dictionary.
        h=tab[0,1]@tab[1,2]@tab[2,0]
        return lost(np.linalg.matrix_power(h,int(1/e**2)))
    assert test(x)<1e-18
    b=test(u)
    assert b>.001
    print('%.7f %.7f %.7f'%(e,max(np.linalg.norm(x-u,ord=2,axis=(1,2)))/e**2,b))
