"""Finite-range checks of the continuum matrix inequalities.
Momentum labels are in a non-orthogonal chart. All data are simulated.
"""
import csv
import numpy as np
I,X,Y,Z=np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1])
gamma=np.array([np.kron(X,q) for q in (X,Y,Z)])
B0=np.kron(Z,I)
L=np.array([[1.1,.14,.2],[0,.84,-.1],[0,0,1.24]])
C=L.T@L
eye=np.eye(4)

def mat(y):
    return np.einsum('i,ijk->jk',y,gamma)
def norm(H):
    return np.max(abs(np.linalg.eigvalsh(H)))
def one(s,m,shift,n,r):
    # n is a unit covector in whitened coordinates. Its dual gives
    # the laboratory momentum in this simulation.
    p=np.linalg.solve(L,r*n)
    A=s*mat(L@p)
    H=m*B0+shift*eye+A
    J=[]
    for e in np.eye(3):
        Au=s*mat(L@e)
        J.append(.5*(H@Au+Au@H))
    values,vectors=np.linalg.eigh(H)
    # Direct velocity, no derivative of a degenerate eigenvector.
    measured=[]
    centered=[]
    for E,psi in zip(values,vectors.T):
        v=np.array([np.vdot(psi,s*mat(L@e)@psi).real for e in np.eye(3)])
        j=np.array([np.vdot(psi,jj@psi).real for jj in J])
        assert np.linalg.norm(E*v-j)<1.e-13*max(abs(E),1.)
        measured.append(np.linalg.norm(np.linalg.solve(L.T,j-C@p)))
        # The trace form of this sector alone has C_sector=s^2 C.
        # The independent reference sector has the original form C.
        centered.append(np.linalg.norm(np.linalg.solve(L.T,j-s*s*C@p)))
    delta=norm(H@H-(m*B0+shift*eye)@(m*B0+shift*eye)-r*r*eye)
    return np.min(abs(values))-r,delta,max(measured),max(centered)

def run():
    rng=np.random.default_rng(1463)
    data=[]
    for R in (2.,4.,8.,16.,32.,64.):
        for name,s,a in [('shared',1.,0.),('offset',1.,1/(np.hypot(1,R)+R)),
                         ('slower',np.sqrt(1-1/R**2),0.)]:
            # Independent standard sector can supply the external speed limit.
            M=1+abs(a)
            for frac in (.0,.25,.5,1.,1.25):
                v=[]
                for _ in range(15):
                    u=rng.normal(size=3)
                    u/=np.linalg.norm(u)
                    v.append(one(s,1,a,u,frac*R))
                budget=np.min(np.array(v)[:,0])
                deficit,jump,sector=np.max(np.array(v)[:,1:],axis=0)
                if frac<=1:
                    assert budget>-1.e-12 and deficit <= frac*M*M+1.e-10
                    assert jump<=M*M*(1/(2*R)+2*frac/R)+1.e-11
                    assert sector<=M*M*(1/(2*R)+frac/R)+1.e-11
                elif name!='shared':assert budget<-.0001
                if name=='shared':assert deficit<1e-10 and jump<1e-12
                if name=='slower':assert abs(deficit-frac**2)<1.e-10
                data.append([name,R,frac,a,s,M,budget,deficit,frac*M*M,jump,sector])
            if R==8: print(name,"R=8, squared defect at R",round(data[-2][7],9),
                          "price margin at 1.25 R",round(budget,9))
    with open('waves.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['model','R','r_over_R','energy_offset','speed','mass_norm',
                    'smallest_price','square_defect','in_range_limit','current_defect','trace_current_defect'])
        w.writerows(data)
    print("PASS  1350 matrix checks. Limits apply only for r/R at most one.")
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run()
