"""Table B2. Compare costs, Markov Fourier rates and bounds on missing sectors."""
import csv
import numpy as np
from scipy.optimize import linprog
from itertools import product
def system(n):
    d=n//2
    basis=np.vstack((np.zeros(d),np.eye(d)))
    U=basis[[min(j,n-j) for j in range(n)]]
    a=np.arange(n)
    H=-np.cos(2*np.pi*np.outer(a,a)/n)@U/n
    G=np.array([U[i]+U[j]-U[(i+j)%n] for i in range(1,n) for j in range(1,n)])
    return H[1:d+1],G
def optimize(A,box,j,sign):
    c=sign*np.eye(A.shape[1])[j]
    r=linprog(c,A_ub=-A,b_ub=np.zeros(len(A)),bounds=box,method='highs')
    assert r.success and min(A@r.x)>-1.e-7
    # Sign and stationarity of dual multipliers, and matching objectives.
    lam,lo,hi=r.ineqlin.marginals,r.lower.marginals,r.upper.marginals
    assert min(lo)>-1e-7 and max(hi)<1e-7 and max(lam)<1e-7
    assert max(abs(c+A.T@lam-lo-hi))<1e-7
    assert abs(r.fun-sum(x*l+(y or 0)*h for (x,y),l,h in zip(box,lo,hi)))<1e-7
    return r.x[j]
def run():
    for row in csv.DictReader(open('TableB2.csv',encoding='utf8')):
        n=int(row['N'])
        H,G=system(n)
        a=np.array([1.]+[float(row['root'+j]) for j in "234" if row['root'+j]])
        b=np.array([0.]+[float(row['err'+j]) for j in "234" if row['err'+j]])
        assert len(a)<=n//2
        print("SU("+row["device"]+")  normalized tensions",*['%.7f'%v for v in a*a])
        if row["root2S"]:
            wrong=(float(row["root2S"])-3*float(row["err2S"]))**2
            print("  excited control lower %.6f vs two-unit cost 2"%wrong)
            assert wrong>2
        if n//2==len(a):
            m=a*a
            corners=np.array([(a+b*d)**2 for d in product([-3.,3.],repeat=len(a))])
            rates=H@m
            print("  rates",*["%.7f"%v for v in rates])
            print("  box minima: slack %.7f   rate %.7f"%((G@corners.T).min(),(H@corners.T).min()))
            assert min((G@corners.T).min(),(H@corners.T).min())>0
            if n==8:
                print("  lowest excess at each charged output",
                    *["%.7f"%min(m[min(i,n-i)-1]+m[min((k-i)%n,(i-k)%n)-1]-m[k-1]
                        for i in range(1,n) if i!=k) for k in range(1,5)])
                reset=.1
                assert min(rates)>reset/n
                y=m-reset
                difference=.25*(np.exp(-y)-np.exp(-2*y))**2*np.exp(-2*reset)
                print("  same slopes, hidden mode differences t=1",*["%.7f"%v for v in difference])
        else:
            if n==12:
                witness=np.r_[a*a,2.45,2.]
                print('  possible under addition only: %.6f minimum slack, r3 %.6f'%(
                       min(G@witness),(H@witness)[2]))
                assert min(G@witness)>0 and (H@witness)[2]<0
            for z in [0,3]:
                box=list(zip((a-z*b)**2,(a+z*b)**2))+[(0,None)]*(n//2-len(a))
                for j in range(len(a),n//2):
                    for A in (G,np.vstack((G,H))):
                        vals=[optimize(A,box,j,s) for s in [1.,-1.]]
                        print("  +/- %d errors  k=%d   %-6s %.7f  %.7f"%(z,j+1,('sum' if A is G else 'both'),*vals))
if __name__=="__main__":run()
