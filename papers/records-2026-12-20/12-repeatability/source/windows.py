"""An independent finite-window experiment and an exact recoil witness."""
import math
import csv
import numpy as np

def window(e,p,T):
    D=(e[:,None]-e[None,:])*T/(2*np.pi)
    return float(p @ (np.sinc(D)**2 @ p))

def run():
    n=256
    rows=[]
    for shift in [0.,3.]:
        for coupling in [.1,.25,.5,1.]:
            H=np.diag([0.]+[shift]*(n-1))
            j=np.arange(n-1)
            H[j,j+1]=H[j+1,j]=1.
            H[0,1]=H[1,0]=coupling
            e,B=np.linalg.eigh(H)
            p=B[0]**2
            assert abs(p.sum()-1)<2e-13
            assert abs(p@e)<1e-12
            assert abs(p@(e**2)-coupling**2)<1e-12
            for T in [1,2,4,8,12,16,20,24,28,32]:
                R=window(e,p,T)
                assert 0<R<1
                if shift>0: assert R>=.25
                if T==32 and shift==0:
                    if coupling==1: assert R<.25
                    if coupling==.1: assert R>.25
                # Agreement through degree 2n-1 with the half-line.
                trunc=max(1e-300,math.exp(math.log(4)+2*n*math.log(5*T)-math.lgamma(2*n+1)))
                assert trunc<1e-34
                rows.append((shift,coupling,T,f'{R:.10f}',f'{trunc:.4g}'))
            print('offset, coupling, R_32:',int(shift),coupling,rows[-1][-2])
    with open('windows.csv','w',newline='') as o:
        w=csv.writer(o)
        w.writerow(['offset','coupling','time','triangular_return','analytic_truncation_only'])
        w.writerows(rows)
    print('PASS',len(rows),'finite-window checks; largest truncation bound', rows[-1][-1])

    # Momentum P=8, speed ratio 4/5, masses 2,1,1. Equal co-directed daughters.
    def excess(r):
        return math.sqrt(68)-math.hypot(2,8-r)-math.hypot(2,.8*r)
    assert excess(0)<0<excess(5)
    lo,hi=0.,5.
    for _ in range(55):
        m=(lo+hi)/2
        if excess(m)<0:lo=m
        else:hi=m
    assert abs(excess(hi))<1e-13
    print('PASS collinear recoil',round(hi,10),'surplus at 5',round(excess(5),10))
if __name__=='__main__':run()

