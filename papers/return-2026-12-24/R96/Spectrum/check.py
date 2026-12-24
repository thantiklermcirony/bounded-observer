"""Check the spectrum, rates, a tie and mixture inversion on known grids."""
import numpy as np
from scipy.special import roots_legendre,eval_legendre
from pathlib import Path
import runpy
L=runpy.run_path(str(Path(__file__).resolve().parents[1]/'Lines/check.py'))
def speed(r):return 2*r/(1+r*r)
def f(l,v):
    x,w=roots_legendre(200)
    return (1-v*v)**2*(l+1)*(l+2)/4*np.dot(w/(1-v*x)**3,(v*(1-x*x)/(2*(1-v*x)))**l)
def trial():
    a=.42;b=a*a
    for h in (a,b):
        v=speed(h)
        assert abs(f(1,v)-v)<2e-13
        for ell in range(3,19):
            y,w=roots_legendre(128)
            g=(1-v*v)**2/2*np.dot(w/(1-v*y)**3,eval_legendre(ell,y))
            assert abs(f(ell,v)-g)<1e-12
    print('equal exponential rates, ratio f_l(v)^2 / f_l(v2)')
    vals=[]
    for ell in [12,24,48,96,192]:
        vals.append(f(ell,speed(a))**2/f(ell,speed(b)))
        print(ell,'%.4f'%vals[-1])
    assert all(x*2<y for x,y in zip(vals,vals[1:]))
    for n in (4,6,8,10,12):
        x=np.linspace(6/25,9/25,n)
        pairs=[(i,j) for i in x for j in x if i<=j]
        S=np.stack([L['measure'](i,j,.25)/L['conv'] for i,j in pairs],1)
        u,s,v=np.linalg.svd(S,full_matrices=False)
        w=np.arange(len(pairs),dtype=float)+1;w/=np.sum(w)
        err=np.linalg.norm(np.linalg.lstsq(S,S@w,rcond=None)[0]-w,1)
        print('levels',n,'pairs',len(pairs),'rank',np.linalg.matrix_rank(S),'condition %.2g'%float(s[0]/s[-1]),'L1 error below tolerance',bool(err<1e-6))
        if n<=8:assert err<1e-6
    print('PASS Rodrigues identity, equal-rate separation, finite candidate-grid replay')
if __name__=='__main__':trial()
