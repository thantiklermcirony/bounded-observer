"""Spectral variance certificate for any nonnegative closed-sphere spectrum.
Data are the decimal tokens in survey_sdss.txt. The lower bound uses exact
integers and fractions. The constructive upper examples use floating point."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt, factorial
import numpy as np
from scipy.stats import chi2
import survey

# Fourth-difference coordinates times 10000, selected numerically, checked below.
WEIGHTS=[
[36134,96266,179576,278571,438264,607833,795377,959845,1032728,1004529,876857,668768,479269,353032,228143,120770,52983],
[30548,89311,179352,288137,424712,578238,764141,945940,1037779,991723,853212,666617,481921,331746,195705,84281,11925],
[25119,96110,197541,303286,421006,574791,752586,914787,1016725,992137,856062,662120,466733,290474,148623,55649,16676]]
DEGREES=[[23843,43480,63086],[23843,42911,63086],[23906,42532,60999]]
POWER=[[9839,8717,5528],[6760,6067,5230],[1641,10363,718]]
SCALE=10**42
def read(j):
    pieces=Path(__file__).with_name('survey_sdss.txt').read_text().split('## ')[1:]
    def block(part):
        return [[F(t) for t in row.split()] for row in part.splitlines()[1:] if row.strip()]
    data=block(pieces[2*j])
    V=block(pieces[2*j+1])
    assert len(data)==len(V)==21
    assert all(r[0]==F(105,2)+5*i for i,r in enumerate(data))
    return [r[1] for r in data],V

def difference(v):
    d=[0]*21
    for i,a in enumerate(v):
        for j,c in enumerate([1,-4,6,-4,1]):d[i+j]+=a*c
    for j in range(4):assert sum(v*i**j for i,v in enumerate(d))==0
    return [F(t,10000) for t in d]
def root_up(q):
    scale=10**20
    return F(isqrt(q.numerator*scale**2//q.denominator)+1,scale)

def multiply(z,t):
    a,b=z
    c,d=t
    return ((a*c-b*d)//SCALE,(a*d+b*c)//SCALE)
def rotation():
    # Taylor step 0.001 radians
    z=sum(F((-1)**(i//2),factorial(i)*1000**i) for i in range(0,15,2))
    t=sum(F((-1)**(i//2),factorial(i)*1000**i) for i in range(1,16,2))
    assert F(1,1000**16*factorial(16))<F(1,SCALE)
    return int(z*SCALE),int(t*SCALE)

def certify(weights):
    edge=[0]*22
    for i,t in enumerate(weights):
        j=i+10
        a=24000*t/((j+1)**3-j**3)
        edge[i]-=a
        edge[i+1]+=a
    # Integral scale x=s/100, bin [j/20,(j+1)/20].
    beta=[int(c*SCALE) for c in edge]
    assert sum(map(abs,edge))<20000
    curve=sum(abs(t)*F((i+11)**2,1200) for i,t in enumerate(weights))
    tail=sum(abs(t)*F(20,i+10) for i,t in enumerate(weights))/125
    assert tail<1
    assert sum(map(abs,weights))<110
    # rotation error below 1e-34 after all nested multiplications
    assert (6250*7*32+1000)*F(1,SCALE)<F(1,10**34)
    assert (20000*200*F(1,10**34)+22*200*F(1,SCALE))*50**3<F(1,10**20)
    step=rotation()
    ph=(SCALE,0)
    best=F(0)
    where=0
    for j in range(1,6251):
        ph=multiply(ph,step)
        h=(SCALE,0)
        s=0
        for k in range(1,32):
            h=multiply(h,ph)
            if k>=10:
                s+=beta[k-10]*(1000*h[1]-j*k*h[0])
        r=F(s*50**3,SCALE**2*1000*j**3)
        if r>best:best,where=r,j
    # |chi| <= .0006 for all distances used, since fiducial ruler >= 90.
    assert F(155,90)**2/F(10**7)<F(6,10000)**2
    curvature=110*(1/(1-F(6,10000)**2/6)-1)
    hi=max(best+F(1,10**20)+curve/(8*50**2),tail)+curvature
    assert hi<F('1.01')
    return best,where,hi
def certificate(j,details=False):
    lam=difference(WEIGHTS[j])
    data,cov=read(j)
    dot=sum(x*y for x,y in zip(lam,data))
    var=sum(lam[i]*lam[k]*cov[i][k] for i in range(21) for k in range(21))
    noise=root_up(var)
    best,idx,hi=certify(lam)
    floor=(dot-6*noise)/hi
    assert floor>F([237,178,125][j],10000)
    print('Projection %.8f, projected error %.8f'%(float(dot),float(noise)))
    print('Max sampled %.8f at t=%.2f. All frequencies <= %.8f'%(float(best),idx/50,float(hi)))
    print('Variance strictly above %.7f'%(int(floor*10**7)/1.e7))
    return (floor,dot-6*noise,hi) if details else floor

def upper(j,count,show=False):
    z,_,_,s,y,V=list(survey.load())[j]
    d=survey.projection(z)[2]
    k=(np.array(DEGREES[j])+1)*np.sqrt(1.e-7)
    v=np.array(POWER[j])/1.e6
    nodes,wt=np.polynomial.legendre.leggauss(count)
    bins=s[:,None]+2.5*nodes
    measure=wt*bins**2
    dist=bins/d
    T=(np.sinc(dist[:,:,None]*k/np.pi)/np.sinc(dist[:,:,None]*np.sqrt(1.e-7)/np.pi))@v
    pred=np.sum(T*measure,axis=1)/measure.sum(axis=1)
    H=np.column_stack([((s-100)/50)**i for i in range(4)])
    U=np.linalg.cholesky(V)
    r=np.linalg.solve(U,y-pred)
    X=np.linalg.solve(U,H)
    b=np.linalg.lstsq(X,r,rcond=None)[0]
    residual=np.linalg.norm(r-X@b)
    assert residual<6
    if show:
        print('Tuned three-degree variance %.6f, residual %.6f'%(v.sum(),residual))
        print('Added cubic coefficients',' '.join('%.9f'%a for a in b))
    return residual
if __name__=='__main__':
    print('Union bound for 3 projected Gaussian errors, nominal tail %.9f'%(3*chi2.sf(36,17)))
    for j in range(3):
        print('Redshift',(.38,.51,.61)[j])
        floor=certificate(j)
        assert abs(upper(j,16)-upper(j,32,True))<1.e-10
        assert sum(POWER[j])/1.e6/float(floor)<1.02
    print('All positive-spectrum witnesses and numerical counterfits passed.')
