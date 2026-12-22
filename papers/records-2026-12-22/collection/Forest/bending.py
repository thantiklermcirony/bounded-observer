"""Effect on the previous linear Born/Limber lensing calculation."""
from waves import *
from weyl import frequency_mesh,seed,X,solve_mode
from scipy.integrate import cumulative_simpson
from concurrent.futures import ProcessPoolExecutor
from math import log
import sys
def one(b):
    return solve_mode(b,seed(1.e6,b,24),24,1.e6)[0]
def load():
    if len(sys.argv)==2:
        file=np.load(sys.argv[1])
        b=file['b']
        sel=(b>=12)&(b<=40)
        return b[sel],file['q'][sel,7,:len(X)]
    b=frequency_mesh()
    b=b[(b>=12)&(b<=40)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        return b,np.stack(list(pool.map(one,b)))
def distance(x):return np.sin(np.sqrt(W)*x)/np.sqrt(W)
def changes(b,Weyl,count):
    t=np.linspace(0,log(1090.7243307),20001)
    y=np.exp(t)
    r=cumulative_simpson(1/np.sqrt(A/y**2+C*y+R*y*y),x=t,initial=0.)
    star=r[-1]
    chi=CubicSpline(r,-t)
    potential=RectBivariateSpline(b,X,Weyl)
    logb=np.linspace(np.log(15),np.log(37),count+1)
    db=logb[1]-logb[0]
    q=np.exp(logb[:-1]+db/2)
    base=2*np.pi**2*AS*(q/(RD*.05))**(NS-1)*db/q**3
    p=np.stack([patch(q,m)*base for m in [1,2,4,8,16,32]])
    out=np.zeros((len(p),401))
    for l in range(8,401):
        s=(l+.5)/q
        d=np.arcsin(s*np.sqrt(W))/np.sqrt(W)
        u=potential.ev(q,chi(d))
        out[:,l]=p@((l*(l+1)*u*distance(star-d)/distance(star))**2/s**3/np.cos(np.sqrt(W)*d))
    win=np.loadtxt(root.parent/'Flow/lens_window.txt')
    return out@win.T
def main():
    b,Weyl=load()
    x,y=[changes(b,Weyl,n) for n in (4096,8192)]
    L=np.linalg.cholesky(np.loadtxt(root.parent/'Flow/lens_cov.txt'))
    print('cycles largest_band_change norm_in_covariance norm_quadrature_change')
    for m,a,d in zip((1,2,4,8,16,32),y,x-y):
        print(m,*('%.6g'%v for v in (max(abs(a)),np.linalg.norm(np.linalg.solve(L,a)),np.linalg.norm(np.linalg.solve(L,d)))))
if __name__=='__main__':main()
