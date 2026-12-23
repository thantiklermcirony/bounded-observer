"""Geometry and relative phase. Exhaustive two-array checks and exact risk controls."""
from fractions import Fraction as F
from math import comb, sqrt, cos, pi
from itertools import product
import numpy as np

def sign(a):
    return -1 if a%2 else 1

def phase(i):
    return sign(i*(i-1)//2)

def exact(n):
    size=1<<n
    matches=0
    contacts=0
    for a,c in product(range(size),repeat=2):
        i,j=a.bit_count(),c.bit_count()
        z=a^c
        if not z:
            matches+=1
            continue
        mask=z&-z
        aa,cc=a^mask,c^mask
        assert (aa^cc)==z
        u,v=aa.bit_count(),cc.bit_count()
        assert i+j==u+v and abs(u-i)==abs(v-j)==1
        raw=phase(u)*phase(v)*phase(i)*phase(j)
        assert -raw==sign(i+j)
        for x in range(2):
            g=sign(1+x+i+j-1)
            assert -raw*g==sign(x)
        contacts+=1
    assert matches==size and contacts==size*size-size
    assert F(matches,2*size**2)==F(1,2**(n+1))

def simulation(n,t,drop=False,offset=0.):
    # Full n-qubit registers. No pinching is needed for the two-sign score.
    m=1<<n
    d=m*m
    amp=np.empty(d,complex)
    s=np.empty(d,int)
    W=np.zeros((d,d))
    for a,c in product(range(m),repeat=2):
        u=a*m+c
        i,j=a.bit_count(),c.bit_count()
        s[u]=i+j
        amp[u]=1/m if drop else np.exp(1j*(pi+offset)*(i*(i-1)+j*(j-1))/2)/m
        for l in range(n):
            mask=1<<l
            if (a&mask)!=(c&mask):
                W[u,(a^mask)*m+(c^mask)]=-1
                break
    assert np.allclose(W,W.T) and np.max(abs(W*(s[:,None]-s[None,:])))==0
    assert np.all(np.diag(W)==0) and np.max(abs(np.linalg.eigvalsh(W)))<=1+1e-12
    records={}
    probs=[]
    for x in (0,1):
        state=amp*np.exp(-1j*t*np.sqrt(1+x+s))
        geom=(-1.)**(x+s)
        joint=np.zeros((2,2))
        for q in (0,1):
            post=state*(geom==sign(q))
            for r in (0,1):
                joint[q,r]=np.vdot(post,(post+sign(r)*W@post)/2).real
        if x==0:wmarg=joint.sum(axis=0)
        else:assert np.max(abs(joint.sum(axis=0)-wmarg))<1e-12
        assert np.max(abs(joint.sum(axis=1)-.5))<1e-12
        success=joint[0,x]+joint[1,x^1]
        probs.append(success)
        if not drop and not offset:
            assert abs(success-(1-2**(-n-1)))<1e-12
        # Unread total-load measurement. Compare parity plus either reduced matrix.
        mat=state.reshape(m,m)
        for side,reader in enumerate((mat,mat.T)):
            for q in (0,1):
                total=np.zeros((m,m),complex)
                for w in range(2*n+1):
                    if (w+x)%2!=q:continue
                    a1=reader*(s.reshape(m,m)==w)
                    total+=a1@a1.conj().T
                if x==0:
                    records[side,q]=total
                else:
                    assert np.max(abs(records[side,q]-total))<1e-12
    formula=(1+sum(2.**(-l-1)*cos(offset/2)**(2*(n-l-1)) for l in range(n)))/2
    if drop:formula=(1+2.**(-n))/2
    assert max(abs(p-formula) for p in probs)<1e-12
    return formula

def risk(n):
    from decimal import Decimal as D,localcontext
    # rationalized expression avoids subtracting nearly equal terms
    with localcontext() as ctx:
        ctx.prec=55
        total=D(0)
        identity=F(0)
        for j in range(n+1):
            q=comb(2*n,2*j)
            d=comb(n,j)
            identity+=F(d*d,q)
            total+=D(d*d)/(D(q)+D(q*q-d*d).sqrt())
        assert identity==F(4**n,comb(2*n,n))
        loss=total/(2*D(4**n))
        assert D(1)/D(4*comb(2*n,n))<=loss<=D(1)/D(2*comb(2*n,n))
        return float(loss)

def transfer(n):
    # Exact transport between even and odd charge distributions.
    # On each charge sector normalize after restricting to the given parity.
    out=0
    maxnorm=0
    for s in range(2*n+1):
        I=list(range(max(0,s-n),min(n,s)+1))
        w=[comb(n,i)*comb(n,s-i) for i in I]
        q=sum(w)
        e=sum(w[::2])
        o=q-e
        assert q==comb(2*n,s)
        assert abs(e-o)==(comb(n,s//2) if s%2==0 else 0)
        if o==0:continue
        v=[F(a,e if j%2==0 else o) for j,a in enumerate(w)]
        edge=F(0)
        H=np.zeros((len(I),len(I)))
        for j in range(len(I)):
            edge=v[j]-edge
            assert edge>=0
            if j+1<len(I):
                H[j,j+1]=H[j+1,j]=float(edge)/sqrt(float(v[j]*v[j+1]))
        assert edge==0
        norm=max(abs(np.linalg.eigvalsh(H)))
        assert abs(norm-1)<1e-12
        maxnorm=max(norm,maxnorm)
        psi=np.array([phase(i)*phase(s-i)*sqrt(a/q) for i,a in zip(I,w)])
        got=-sign(s)*(psi@H@psi)
        assert abs(got-2*sqrt(e*o)/q)<1e-12
        out+=got*(q/4**n)
    assert abs((1-out)/2-risk(n))<1e-12
    assert abs(maxnorm-1)<1e-12

def alternate():
    # Counterexample to global optimality of the binomial preparation.
    def err(p):
        ans=0.
        for s in range(9):
            w=[p[i]*p[s-i] for i in range(max(0,s-4),min(4,s)+1)]
            ans+=(sqrt(sum(w[::2]))-sqrt(sum(w[1::2])))**2/2
        return ans
    b=[F(comb(4,i),16) for i in range(5)]
    c=[F(h,10000) for h in (629,2500,3742,2500,629)]
    assert sum(c)==1 and sum(c[::2])==F(1,2)
    assert all(c[i]**2>=c[i-1]*c[i+1] for i in (1,2,3))
    assert err(c)<err(b)-7e-7
    print('Alternative preparation at n=4, error %.12g vs %.12g'%(err(c),err(b)))

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    for n in range(1,11):exact(n)
    print('Pairing and phase identities checked for all input strings through n=10.')
    for n in range(1,5):
        for t in (0,.234,11.492,1001.):
            simulation(n,t)
            simulation(n,t,True)
            simulation(n,t,False,.13)
    print('48 full two-source matrix tests including local marginals and phase perturbations passed.')
    for n in (*range(1,21),32,64):transfer(n)
    print('Exact edge transports and numerical spectral checks passed through n=20 and at n=32,64.')
    print('n  matched loss   coherent loss   omitted phases success   0.1 rad offset success')
    for n in (1,2,3,4,6,8,10,12,16,24,32,64,128):
        noisy=(1+sum(2.**(-l-1)*cos(.05)**(2*(n-l-1)) for l in range(n)))/2
        print('%3d %.10g %.10g %.10f %.10f'%(n,2.**(-n-1),risk(n),.5+2.**(-n-1),noisy))
    alternate()
