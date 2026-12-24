"""Use no known amplitude scale and no input mass ratio in the inverse."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Ring'))
import check as ring
from check import *
from numpy.polynomial.polynomial import polyval,polyder

def octagon(w,y):
    # Solve a linear fit in the unknown numerator leading coefficient L.
    z=y/w
    W=w[:,None]**np.arange(4)
    mat=np.column_stack((W,-z[:,None]*W))
    a,b=np.linalg.solve(mat,np.column_stack((z*w**4,-w**4))).T
    fits=[]
    for L in np.roots([b[4],a[4]-b[0],-a[0]]):
        coeff=a+b*L
        N=np.r_[0.,coeff[:4],L]; D=np.r_[coeff[4:],1.]
        roots=np.roots(D[::-1])
        err=min(abs(roots[i]*roots[j].conjugate()-1) for i in range(4) for j in range(i))
        fits.append((err,N,D))
    return min(fits,key=lambda t:t[0])[1:]

def blind(w,Y):
    if len(w)==8:
        N,D=octagon(w,Y)
    else:
        W=w[:,None]**np.arange(7)
        M=np.column_stack([W,-Y[:,None]*W[:,:4]])
        coeff=np.linalg.solve(M,Y*w**4)
        N=coeff[:7];D=np.r_[coeff[7:],1.]
    poles=np.roots(D[::-1])
    _,i,j=min((abs(poles[i]*poles[j].conjugate()-1),i,j) for i in range(4) for j in range(i))
    v=2/(abs(poles[i])+abs(poles[j]))
    energies=[]
    p=np.zeros(3)
    for b in np.delete(poles,[i,j]):
        a=1/b.conjugate()
        residue=polyval(b,N)/polyval(b,polyder(D))
        energy=abs(-residue*(1+abs(a)**2)/(8*b*(b-a)))
        energies.append(energy)
        p+=energy*convert(a)
    z=np.linalg.norm(p[:2])/v
    amp=z+sum(energies)
    return np.sqrt(z*z-p@p)/amp,amp
def generate(m):
    # M=1. Select photon energy and opening angle, solve for its partner.
    u=(1-m*m)/2
    x=rng.uniform(.22,.82)*u; c=rng.uniform(-.87,.87)
    y=(u-x)/(1-x*(1-c))
    p=np.array([x,0,0]);q=np.array([y*c,y*np.sqrt(1-c*c),0])
    return np.array([x,y,1-x-y]),np.array([p,q,-p-q])@rotation()
for n in (11,8):
    rng=np.random.default_rng(951)
    ring.rng=rng
    print(n,"stations")
    w=np.exp(2j*pi*np.arange(n)/n)
    ratios=[]
    for L in (1,3,2):
        err=[];frac=[];gain=[]
        for trial in range(200):
            g0=rng.uniform(0,15)
            m=g0+4*L
            gaps=[]
            for d in (12*L,8):
                f=m/(m+d)
                E,P=generate(f)
                c=10.**rng.uniform(-1,1)*np.exp(2j*pi*rng.random())
                r,a=blind(w,c*measure(E,P,w))
                gaps.append(1/r-1)
                frac.append(abs(r-f))
                gain.append(abs(a/abs(c)-1))
            err.append(abs(gaps[0]/gaps[1]-3*L/2))
        assert np.isfinite(err).all()
        print('lambda',L,'predicted ratio',3*L/2,'errors at 95th percentile fraction, gain, ratio',*['%.3g'%np.percentile(t,95) for t in (frac,gain,err)])
        print('   within 1e-5 of ratio',sum(np.array(err)<1e-5),'of 200, max abs error %.3g'%max(err))
        assert sum(np.array(err)<1e-5)>=190
    print('PASS 1200 photon-pair inversions with independent complex gains. No noise added.')
