"""Energy left over after controlled emission at fixed total momentum.
The source and the daughter are read from full signed matrix spectra.
No transition amplitudes are inferred. All values are in model units.
"""
import csv
import numpy as np
from waves import gamma, B0

EYE = np.eye(4)
ZERO = np.zeros((4,4))
DRIFT = np.array([.18,-.07,.04])
UNIT = np.array([[1.,0.,0.],[0.,1.,0.],[0.,0.,1.],[-1.,0.,0.],[1.,1.,1.]])
UNIT /= np.linalg.norm(UNIT,axis=1)[:,None]


def H(p,s,offset,drift):
    A = np.einsum('i,ijk->jk',p,gamma)
    C = 2*B0+A
    D = B0+s*A+offset*EYE
    return np.block([[C,ZERO],[ZERO,D]])+(drift@p)*np.eye(8)


def trial(n,r,q,s,a,drift):
    def eig(x):
        return np.linalg.eigvalsh(H(x*n,s,a,drift))
    def F(x):
        return eig(x)[-1]
    # Positive modes at p, as well as excitations corresponding to
    # negative modes at -p, carry physical momentum p.
    x,y = eig(r),eig(-r)
    energy = min(min(x[x>=0]),min(-y[y<0]))
    alpha = np.linalg.eigvalsh(H(n,s,a,drift)-H(0*n,s,a,drift))[-1]
    M = max(abs(eig(0.)))
    gain = F(q)-F(q-r)-energy
    limit = r*alpha-energy
    bound = limit-2*M*r/(q-r)
    assert bound-1e-12 <= gain <= limit+1.e-12
    assert abs(limit-(r-np.hypot(1,s*r)+a))<1.e-12
    assert abs(alpha-(1+drift@n))<1.e-12
    return energy, F(q),F(q-r),gain, bound, limit


def run():
    # Analytic onset at fixed emitted momentum r=2, plus a separate
    # bisection calculation from both signed matrix spectra.
    e = np.hypot(1.,1.6)
    onset = 1+e/2*np.sqrt(1+16/(4-e**2))
    lo,hi = 3., 18.
    for _ in range(52):
        mid=(lo+hi)/2
        if trial(UNIT[0],2.,mid,.8,0.,DRIFT)[3] > 0:
            hi=mid
        else:
            lo=mid
    assert abs(onset-mid)<1e-12
    print("Analytic onset %.10f numerical onset %.10f" % (onset,mid))
    rows=[]
    for name,s,a in [('shared',1.,0.),('slower',.8,0.),('offset',1.,.16)]:
        for n in UNIT:
            for r in [.5,1.,1.5,2.,3.,8.]:
                prior = -np.inf
                for inc in [.25,1.,4.,16.,80.]:
                    q=r+inc
                    home=trial(n,r,q,s,a,np.zeros(3))
                    moved=trial(n,r,q,s,a,DRIFT)
                    assert max(abs(x-y) for x,y in zip(home[3:],moved[3:])) < 1e-12
                    assert prior <= home[3]+1e-12
                    prior=home[3]
                    if name=='shared':
                        assert home[3] < 0
                    if inc==80 and (name=='slower' and r>=2 or name=='offset' and r>=8):
                        assert home[3]>0
                    if name=='slower' and r==2 and n[0]==1.:
                        print("Q %.2f gain %.9f lower %.9f limit %.9f" % (q,*home[3:]))
                    rows.append([name,*n,r,q,*home,moved[3]])
    with open('recoil.csv','w',newline='') as file:
        w=csv.writer(file)
        w.writerow(['model','nx','ny','nz','r','Q','emitted_energy','initial_energy',
                    'recoil_energy','surplus','lower','limit','drifting_surplus'])
        w.writerows(rows)
    print("PASS  450 recoil comparisons, each repeated in a drifting frame.")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
