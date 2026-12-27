"""R299. Fixed-gate record frontier, Gram probes and joint information checks.
The script stores only small examples. Proofs for arbitrary alphabets are in Record.md.
"""
import itertools
from fractions import Fraction as F
from math import ceil, exp, log, log2
import numpy as np


def entropy(r):
    p = np.linalg.eigvalsh(r)
    assert p.min() > -2e-12 and abs(p.sum()-1) < 2e-12
    p = p[p>1e-13]
    return -p@np.log2(p)


def kron(seq):
    a = np.array([[1.+0j]])
    for b in seq:
        a = np.kron(a,b)
    return a


def gates(d,k,n):
    # The first cell is operated on then moved to the end.
    D=d**k
    h=min(k,n-k)
    H=d**h
    Fm=np.exp(2j*np.pi*np.outer(np.arange(d),np.arange(d))/d)/np.sqrt(d)
    digits=list(itertools.product(range(d),repeat=k))
    ix={w:i for i,w in enumerate(digits)}
    rotate=np.zeros((D,D),complex)
    for i,w in enumerate(digits):
        rotate[ix[w[1:]+w[:1]],i]=1
    ops=[rotate@np.kron(np.roll(Fm,j,axis=0),np.eye(D//d)) for j in range(d)]
    # Select the eigenbasis so every seed gives a classical output at the endpoint.
    visits=[(n+k-1-i)//k for i in range(k)]
    seed=kron([np.linalg.matrix_power(Fm.conj().T,r)[:,:d if i<h else 1]
               for i,r in enumerate(visits)])
    assert seed.shape==(D,H)
    assert np.allclose(seed.conj().T@seed,np.eye(H))
    assert all(np.allclose(g.conj().T@g,np.eye(D)) for g in ops)
    return ops,seed


def check(d,k,n,peak):
    D,K=d**k,d**n
    ops,seed=gates(d,k,n)
    H=seed.shape[1]
    a=D/K
    p=np.ones(H) if H==1 else np.r_[peak,np.full(H-1,(1-peak)/(H-1))]
    assert peak>=1/H and min(p)>=0 and abs(p.sum()-1)<2e-14
    rho=(seed*p)@seed.conj().T
    s0=entropy(rho)
    old_h,old_c,old_s=0.,2*s0,s0
    histories=seed[None,:,:]
    L=0.
    for j in range(1,n+1):
        by_letter=np.array([g@histories for g in ops])
        histories=by_letter.reshape(-1,D,H)
        # Independent basis inputs, then a local measurement of the current letter.
        conditional=[g@rho@g.conj().T for g in ops]
        rho=sum(conditional)/d
        s=entropy(rho)
        inc=s-sum(map(entropy,conditional))/d
        assert abs(inc-(s-old_s))<1e-11 and inc>=-1e-11
        L+=inc
        psi=(histories*np.sqrt(p)/np.sqrt(d**j)).reshape(d**j,D*H)
        probe=psi@psi.conj().T
        er=psi.T@psi.conj()
        assert np.max(abs(er.reshape(D,H,D,H).trace(axis1=1,axis2=3)-rho))<1e-12
        reduced=er.reshape(D,H,D,H).trace(axis1=0,axis2=2)
        assert np.max(abs(reduced-np.diag(p)))<1e-12
        h=entropy(probe)
        assert abs(h-entropy(er))<1e-11
        c=s+s0-h
        assert abs(L+2*s0-c-h)<1e-11 and old_h<=h+1.e-11
        assert c>=-1.e-11 and c<=old_c+1.e-11
        assert L<=min(h,2*log2(D)-h)+1e-11
        old_h,old_s,old_c=h,s,c
    assert abs(s-log2(D))<1e-11 and abs(c)<1e-11
    # Uniform hidden seeds and output phase twirls on the excess calls.
    extra=K//(D*H)
    tail=np.arange(K)%extra
    unif=histories.reshape(K,-1)/np.sqrt(H)
    twirl=(unif@unif.conj().T)*(tail[:,None]==tail[None,:])
    assert np.max(abs(twirl-np.eye(K)))<1.e-11
    conf=np.sum(abs(histories)**2*p,axis=-1)
    guess=np.max(conf,axis=0).sum()/K
    assert abs(guess-a*peak)<1.e-11
    spectrum=np.linalg.eigvalsh(probe)
    expect=np.sort(np.r_[np.repeat(p/D,D),np.zeros(K-D*H)])
    assert max(abs(spectrum-expect))<1.e-11
    err=np.sum(abs(spectrum-1/K))/2
    assert abs(err-(1-np.minimum(p,a).sum()))<1e-11
    if min(p[1:],default=0.)<=a+1e-13:
        assert abs(err-(peak-a))<1e-11
        assert abs(guess-a*min(1,a+err))<1e-11
    purity=np.sum(spectrum**2)
    floor=peak**2/D+((1-peak)**2/(D*(H-1)) if H>1 else 0.)
    assert abs(purity-floor)<1.e-11
    return err,guess,purity,h,L,c


def series(d,k,n):
    D,K=d**k,d**n
    H=d**min(k,n-k)
    a=F(D,K)
    low=1-H*a
    for j in range(9):
        e=low+(1-a-low)*F(j,8)
        peak=a+e
        tail=(1-peak)/(H-1) if H>1 else F(0)
        assert 0<=tail<=a<=peak<=1
        assert peak+(H-1)*tail==1 and 1-(a+(H-1)*tail)==e
        vals=check(d,k,n,float(peak))
        if (d,k,n)==(2,2,3) and j==4:
            assert peak==F(3,4) and abs(vals[2]-5/32)<1.e-12
            print('Three-call example at 1/4 tolerance:',*(f'{x:.6f}' for x in vals[:5]))
    vals=check(d,k,n,1/H)
    assert abs(vals[0]-float(low))<1e-11
    print('d k N',d,k,n,'minimum error',low,'best joint guess there',a*(a+low))


if __name__=='__main__':
    for case in [(2,1,1),(2,1,2),(2,1,3),(2,2,3),(2,2,4),(2,2,5),
                 (2,3,4),(2,3,5),(2,3,6),(2,3,7),(3,1,2),(3,1,3),(3,2,3),
                 (3,2,4),(4,1,3)]:
        series(*case)
    print('150 fixed-gate tests with Gram, entropy, word recovery, purity and twirl checks.')
    assert exp(-60000/8192)<.001
    print('Directional tail at 60000 independent pairs %.9f'%exp(-60000/8192))
