"""R599. Carrier bounds and independent finite-sector tests. No devices."""
from pathlib import Path
from fractions import Fraction as Q
import math
import sys
import numpy as np
from scipy.linalg import schur
here=Path(__file__).resolve().parent
out=here.parent if (here.parent/'Draft-R595').is_dir() else here.parents[1]/'outputs'
sys.path.insert(0,str(out/'Draft-R595'))
from spectrum import NODES,witness

def rational():
    _,p=witness()
    pe=sum(v for n,v in zip(NODES,p) if n%2==0)
    assert Q('.499926')<2*pe*(1-pe)<Q('.499927')
    print('Incompatible parity hypotheses, unavoidable worst reference loss > 0.499926')
    transfer=here/'transfer.txt'
    if not transfer.is_file():transfer=here.parent/'R599-high'/'transfer.txt'
    rows=[l.split() for l in transfer.read_text(encoding='utf8').splitlines() if l.startswith('summary ')]
    assert len(rows)==6
    assert set(Q(z[1]) for z in rows)==set(map(Q,['-1','-1/2','-1/3','0','1/2','1']))
    q=[int(k) for z in rows for k in z[4:6]]
    assert min(q)>=-99934663 and max(q)<=-99930709
    assert max(abs(k+99932700) for k in q)<2100
    assert 1-Q('0.0021')**2/2>Q('.99999')
    print('Six transfer intervals, common rotation -99.9327, residual magnitude < 0.0021')
    # D <= 1, alternating residual <= .30, B norm <= .45.
    e=sum(Q(1,math.factorial(j)) for j in range(9))+Q(10,9*math.factorial(9))
    assert e*Q('.367')<1
    a=1
    u=Q('.45')
    v=2*u
    z=Q('.30')
    for M,L,d1,d2 in [(250000,Q('.45'),517,511),(10**8,Q('.499'),80,146)]:
        assert Q(20001,M-1)<Q('.081')
        assert (Q(1,2)-L)*M>10002
        assert Q(M-1,M-2)+4*Q('.081')**2 < Q('1.03')
        assert (1-L)/L<Q('1.5')**2
        assert Q('1.02')**2>Q('1.03')
        assert 2*u+Q('1.02')*u+2*u*u<4*Q('.45')
        for r,d in [(1,d1),(2,d2)]:
            lower=Q('.367')*(1-Q('.52')*u*u)*(1-z*z/2 if r==1 else 1)
            vs=(2+7*v+4*v*v)**2/2
            dv=4/lower**2*(r*r*(2*a+vs)/L+Q(4*20001,2)**2/M)
            assert dv<d*d
            print('M >=',M,'one' if r==1 else 'split','adjacent coefficient below',d)
    # Explicit worst-case bound for common preconditioning.
    for u in map(Q,['.45','1','2']):
        j=6
        s=4*j*u*u
        # At most 4 J u^2 individual entries, counting both signs of each offset.
        bound=Q(1,24)**math.ceil(s)
        assert 0<bound<=1
        assert Q(1,24)==Q(1,4*j)
        # Product uses the sign pair at each nonzero offset except the antipode.
        assert (1-Q(1,8))**2>Q(1,2)

def sectorTest(m=8):
    # State vectors of M bits, in exact Hamming sectors. Ideal phases removed.
    words=np.array([[(i>>j)&1 for j in range(m)] for i in range(1<<m)])
    center=m//2
    basis=[words[words.sum(axis=1)==k] for k in range(m+1)]
    size=len(basis[center])
    qset=np.array([0,2*np.pi/3,-2*np.pi/3])
    scale=np.exp(1j*qset)
    def polar(d):
        pad=np.zeros((size,size))
        pad[:d.shape[0],:d.shape[1]]=d
        l,_,r=np.linalg.svd(pad)
        return l@r
    alt=(-1)**np.arange(m)
    moves=[];plain=[]
    for k in range(center-2,center+2):
        diff=basis[k+1][:,None,:]-basis[k][None,:,:]
        allowed=(abs(diff).sum(axis=2)==1)
        lp=polar(allowed*((diff@alt)==1))
        lm=polar(allowed*((diff@alt)==-1))
        plain.append(polar(allowed))
        w=lp.T@lm
        z,v=schur(w,output='complex')
        assert np.linalg.norm(z-np.diag(z.diagonal()))<1.e-10
        nearest=scale[np.argmin(abs(z.diagonal()[:,None]-scale[None,:]**2),axis=1)]
        for x in scale:
            assert (abs(nearest-x)<=2*abs(z.diagonal()-x*x)+1.e-10).all()
        rot=(lp@v*nearest)@v.conj().T
        assert np.linalg.norm(rot@rot.conj().T-np.eye(size))<1.e-10
        moves.append(rot)
    def maps(seq):
        a=np.eye(size)
        full=[a]
        for u in seq:
            a=a@u.conj().T
            full.append(a)
        return [f[:,:len(s)] for f,s in zip(full,basis[center-2:center+3])]
    rout=maps(moves)
    ordinary=maps(plain)
    def run(q,h,b,rot):
        ret=np.empty((5,5),complex)
        for i,xi in enumerate(basis[center-2:center+3]):
            t=xi-.5
            for j,xj in enumerate(basis[center-2:center+3]):
                u=xj-.5
                diff=t[:,None,:]-u[None,:,:]
                def f(v):return ((v@b)*v).sum(axis=-1)+q*(v@alt)
                kernel=np.exp(-((diff@h)*diff).sum(axis=-1)+1j*(f(t)[:,None]-f(u)[None,:]))
                ret[i,j]=np.trace(rot[i]@kernel@rot[j].conj().T)/math.sqrt(len(t)*len(u))
        np.testing.assert_allclose(ret.diagonal(),1,atol=1e-11)
        np.testing.assert_allclose(ret,ret.conj().T,atol=1e-11)
        assert np.linalg.eigvalsh(ret).min()>-1e-10
        return ret
    eye=np.eye(m)
    step=np.roll(eye,1,axis=0)
    s=step+step.T
    h=.05*eye+.02*s
    b=.08*s-.025*s@s
    scores=[]
    for q in qset:
        restored=run(q,h,b,rout).mean().real
        simple=run(q,h,b,ordinary).mean().real
        scores.append((restored,simple))
    assert max(f[1] for f in scores[1:])<.10
    assert min(f[0] for f in scores)>.25
    print('Eight bits, three directions: split score > 0.25 on all, unsplit < 0.10 on both rotated tests')
    # q and q + pi induce the same spatial map up to logical parity.
    p=np.outer((-1.)**np.arange(5),(-1.)**np.arange(5))
    for route in (ordinary,rout):
        A=run(.17,h,b,route)
        B=run(.17+np.pi,h,b,route)
        np.testing.assert_allclose(B,A*p,atol=1.e-11)
        assert ((A+B)/2).mean().real<=.52+1e-10
    print('Five-sector relative-pi test passed')
    # Singular neighbor phase, jointly calibrated with five nearby possibilities.
    large=math.pi/2*s
    blank=np.zeros_like(s)
    assert abs(math.cos(large[0,1]))<1e-14
    for j in range(6):
        offset=(j-2.5)/1000
        before=run(offset,blank,large+offset*s,ordinary).mean().real
        after=run(offset,blank,large+offset*s-large,ordinary).mean().real
        assert before<.95 and after>.999
    print('Six strong nearest-neighbor phases: common correction recovered > 0.999')

def signTest():
    # Direct means of fixed-weight populations, iid product and reflection.
    n=13
    bits=np.array([[(i>>j)&1 for j in range(n)] for i in range(1<<n)])
    v=np.array([math.cos(i)/3 for i in range(n//2)])
    v=np.r_[v,.1,v[::-1]]
    v[0]=v[-1]=math.pi/2
    for c in [0.,.75,-.2]:
        x=v.copy();x[0]-=c;x[-1]-=c
        a=np.exp(1j*((2*bits-1)@x))
        b=np.array([a[bits.sum(axis=1)==k].mean() for k in range(n+1)])
        np.testing.assert_allclose(b,b[::-1].conj(),atol=1e-12)
        np.testing.assert_allclose(np.mean(a),np.prod(np.cos(x)),atol=1e-12)
        np.testing.assert_allclose(np.mean(a),sum(math.comb(n,k)*b[k] for k in range(n+1))/2**n,atol=1e-12)
        assert abs(a.mean().imag)<1e-12 and ((abs(a.mean())<1.e-12) if c==0 else (a.mean().real>.01))
    print('Fixed-weight conditioning and iid product checks passed on 8192 sign vectors')
if __name__=='__main__':
    rational()
    signTest()
    sectorTest()
