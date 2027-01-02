"""Two directed gaps, one filtered reading, and an orientation-free second test.
A separate implementation of the scout's effective two-pair model, not the full graph.
"""
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.linalg import eigh_tridiagonal
from scipy.special import jv
from math import acosh, exp, sinh


def dispersion(hold=6.5):
    z = np.exp(2j*np.pi*np.arange(32)/32)
    diag = np.zeros(60)
    diag[0] = -hold
    E = np.empty((32,32))
    least = 1.
    for i,x in enumerate(z):
        for j,y in enumerate(z):
            off = np.full(59,abs(x+y))
            off[0] = abs(x+y+.5)
            if off[1]<1e-14:
                off[1:]=0.
            vals, vec = eigh_tridiagonal(diag,off)
            assert np.argmax(vec[0]**2)==0
            least = min(least,vec[0,0]**2)
            E[i,j] = vals[0]
    assert least > .8
    return np.fft.ifft2(E).real


def operator(c,w,reach):
    # First and second gaps are labelled, minimum 2. Remove a constant phase.
    idx = np.arange(w*w).reshape(w,w)
    a,b = np.indices((w,w)).reshape(2,-1)+2
    row,col,val = [],[],[]
    for i in range(-reach,reach+1):
        for j in range(-reach,reach+1):
            if i==j==0:
                continue
            weight = c[i,j]+c[j,i]
            if abs(weight)<2e-9:
                continue
            dest = idx[max(0,i):w+min(0,i),max(0,j):w+min(0,j)].flatten()
            source = dest-(i*w+j)
            row.append(dest)
            col.append(source)
            val.append(np.full(len(dest),weight))
    M=coo_matrix((np.concatenate(val),(np.concatenate(row),np.concatenate(col))),
                 shape=(w*w,w*w)).tocsr()
    assert abs(M-M.T).max()<1e-12
    U=-sum(1/(1+np.minimum(a+x,b+2-x)) for x in (0,1,1,2))
    return ((M+M.T)/2).tocsr(),a,b,U


def simulate(M,a,b,U,pull):
    T=80
    diag = pull*U
    radius = np.asarray(abs(M).sum(axis=1)).ravel()
    lo, hi = (diag-radius).min(),(diag+radius).max()
    mid, half = (lo+hi)/2,(hi-lo)/2
    assert half<2.5
    B = ((M+diags(diag-mid))/half).tocsr()
    z = T*half
    n = int(z+8*z**(1/3)+32)
    eta = acosh((n+1)/z)
    assert 2*exp(z*sinh(eta)-(n+1)*eta)/(1-exp(-eta))<1e-13
    coeff = 2*(-1j)**np.arange(n+1)*jv(np.arange(n+1),z)
    def step(v):
        # Apply a real sparse operator to two real columns per complex vector.
        vec = np.ascontiguousarray(v).view(float).reshape(len(a),-1)
        x,y = vec,B@vec
        ans = coeff[0]/2*x.view(complex).reshape(v.shape)
        ans += coeff[1]*y.view(complex).reshape(v.shape)
        for w in coeff[2:]:
            x,y = y,2*(B@y)-x
            ans += w*y.view(complex).reshape(v.shape)
        assert np.max(abs((abs(ans)**2).sum(axis=0)-1))<1e-10
        return ans
    initial = ((a==4)&(b==4)).astype(complex)
    first = step(initial)
    yes = np.exp(-((a-25)/(2*25/6))**2)
    A = first*yes
    Bno = first*np.sqrt(1-yes**2)
    p = np.vdot(A,A).real
    assert .000001<p<.999999
    joint = step(np.stack((first,A/p**.5,Bno/(1-p)**.5),axis=1))
    free, accepted, rejected = (abs(joint)**2).T
    far = np.minimum(a,b)>20
    d1 = (abs(A)**2@a)/p
    short = np.minimum(a,b)
    dmin = (abs(A)**2@short)/p
    mix = p*accepted+(1-p)*rejected
    return np.array([p,d1,accepted@a/d1,dmin,accepted@short/dmin,
                     free@far,accepted@far,p*(accepted@far),mix@far,
                     max(abs(free-mix).sum()/2,0.),accepted@(np.maximum(a,b)>a.max()-4)])


def main():
    print("pull width reach | acceptance, mean A at 80, growth A, mean min, growth min,")
    print("Pr(far) free at 160, given yes, joint yes/far, after unread bit, TV of gap pairs, selected edge mass")
    c=dispersion()
    assert .901**32<.036 and 32*.0011<.036
    for w,r in [(144,3),(180,3),(180,4)]:
        M,a,b,U=operator(c,w,r)
        for g in (0.,2.75):
            results=simulate(M,a,b,U,g)
            assert (results[7]>.10 if g==0. else results[7]<.0001)
            print(g,w,r,*(f"{v:.9f}" for v in results),flush=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    main()
