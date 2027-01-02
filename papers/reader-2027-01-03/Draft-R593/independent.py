"""Independent real-valued Bianchi I integration for the 14 R593 cases.

Reads closed.txt only after performing all integrations. Independent numerical
control, not an interval proof. See Elastic.md for the seven input occupations.
"""
from decimal import Decimal
from pathlib import Path
import re
import numpy as np
from scipy.integrate import solve_ivp

# Fixed comoving covectors. The sign convention reverses actual covector
# components on a (+---) spacetime, without changing S or these observations.
MOM=np.array([
    [-2,0,-2],[-1,-1,-1],[-1,-1,1],[-1,1,-1],[-1,1,1],
    [0,-2,2],[0,0,0],[1,-1,1],[1,1,-1],[1,1,1],[2,2,0]
],dtype=float)
STATES=((0,6,7,9),(1,2,6,10),(1,2,8,9),(1,3,7,9),
        (1,4,7,8),(2,3,7,8),(3,5,6,8))
DIR=np.array([4.,2.,1.])/np.sqrt(21.)
KAPPA=1/3
SLOTS=np.triu_indices(3)
def pack(h,K,L,W):
    return np.r_[h[SLOTS],K[SLOTS],L,W]
def unpack(y):
    h=np.zeros((3,3));K=np.zeros((3,3))
    h[SLOTS]=y[:6];K[SLOTS]=y[6:12]
    return (h+np.triu(h,1).T,K+np.triu(K,1).T)

def solve(j,beam):
    # Explicit pair of opposite null streams, each initially weighted by 1/2.
    p=np.vstack([MOM[list(STATES[j])],np.zeros(3),DIR,-DIR])
    m2=np.array([1.]*5+[0.,0.])
    n=np.array([1.]*5+[beam/2,beam/2])
    assert np.linalg.norm(n@p)<1.e-13
    def matter(h):
        inv=np.linalg.inv(h)
        volume=np.sqrt(np.linalg.det(h))
        energy=np.sqrt(m2+np.einsum('ij,ij->i',p@inv,p))
        density=n/volume
        rho=density@energy
        stress=p.T@((density/energy)[:,None]*p)
        return inv,volume,rho,stress
    H=np.sqrt((9.+beam)*KAPPA/3)
    y0=pack(np.eye(3),np.eye(3)*H,0.,0.)
    def rhs(t,y):
        h,K=unpack(y)
        inv,vol,rho,S=matter(h)
        theta=np.trace(inv@K)
        dK=2*K@inv@K-theta*K+KAPPA*(S+h*(rho-np.trace(inv@S))/2)
        # Also integrate independent checks of volume and null energy.
        v=inv@DIR
        return pack(2*K,dK,theta,-(v@K@v)/(v@DIR))

    T=.125
    ran=solve_ivp(rhs,(0.,T),y0,method='DOP853',max_step=T/16,rtol=2.e-13,
                  atol=2.e-15,t_eval=np.linspace(0.,T,33))
    assert ran.success
    for y in ran.y.T:
        h,K=unpack(y)
        inv,vol,rho,S=matter(h)
        assert np.linalg.eigvalsh(h)[0]>.99
        theta=np.trace(inv@K)
        ham=theta**2-np.trace(inv@K@inv@K)-2*KAPPA*rho
        assert abs(ham)<1.e-11
        assert abs(np.log(vol)-y[-2])<1.e-12
        assert abs(.5*np.log(DIR@inv@DIR)-y[-1])<1.e-12
    final=ran.y[:,-1]
    h,K=unpack(final)
    length=np.sqrt(DIR@h@DIR)
    frequency=np.sqrt(DIR@np.linalg.solve(h,DIR))
    # Cross-check with fixed-step classical RK4 on the same reduced field.
    dt=T/128
    y=y0.copy()
    for _ in range(128):
        a=dt*rhs(0,y)
        b=dt*rhs(0,y+a/2)
        c=dt*rhs(0,y+b/2)
        d=dt*rhs(0,y+c)
        y+=(a+2*b+2*c+d)/6
    assert np.max(np.abs(y-final))<1.e-11
    # Initial length acceleration times 18*21, after subtracting common terms.
    A=unpack(rhs(0,y0))[1]
    score=378*(DIR@A@DIR-.5-2*beam/9)
    assert abs(score-round(score))<1.e-9
    return length,frequency,round(score)

def compare(cases):
    file=Path(__file__).resolve().with_name('closed.txt')
    lines=file.read_text(encoding='utf-8-sig').splitlines()
    unit=Decimal(lines[0].split('by ')[1].split()[0])
    results={}
    for line in lines:
        if line.startswith('Probe energy'):beam=int(line.split()[2])
        matched=re.fullmatch(r'(\d+) \[(\d+),(\d+)\] \[(\d+),(\d+)\]',line)
        if matched:
            j,a,b,c,d=matched.groups()
            key=beam,int(j)
            assert key not in results
            results[key]=[(Decimal(a)/unit,Decimal(b)/unit),
                          (Decimal(c)/unit,Decimal(d)/unit)]
    assert set(results)==set(cases)
    for key,pair in results.items():
        for v,(lo,hi) in zip(cases[key][:2],pair):
            assert lo<Decimal(str(v))<hi
            assert lo<Decimal(f'{v:.11f}')<hi
    print('All 28 values and displayed roundings inside closed.txt intervals')
    # h and its inverse control different observables unless the direction
    # is an eigenvector. Use the exact scaled integer interval endpoints.
    floors=[int(results[b,j][0][0]*unit)*int(results[b,j][1][0]*unit)
            for b in (0,1) for j in range(7) if j!=4]
    assert len(floors)==12 and min(floors)*1000000>1000001*int(unit)**2
    print('12 interval products L*omega > 1.000001, excluding setting 4')

def main():
    cases={(b,j):solve(j,b) for b in (0,1) for j in range(7)}
    print('Symmetric h,K integration at t=1/8')
    print('beam setting length_ratio frequency_ratio z=1/frequency_ratio-1')
    for (b,j),(r,w,score) in cases.items():
        print(b,j,f'{r:.11f} {w:.11f} {1/w-1:.11f}')
    scores=[cases[0,j][2] for j in range(7)]
    assert scores==[cases[1,j][2] for j in range(7)]
    assert scores==[17,153,66,-30,-126,-174,-247]
    print('Initial scores from K derivative',scores)
    for b in (0,1):
        for k in (0,1):
            gap=np.diff(sorted(cases[b,j][k] for j in range(7))).min()
            assert gap>1/2000
            print('beam',b,['length','frequency'][k],'minimum gap',f'{gap:.10f}')
    shift=min(cases[0,j][1]-cases[1,j][1] for j in range(7))
    print('Minimum frequency decrease with light',f'{shift:.10f}')
    assert shift>0
    print('Hamiltonian and DOP853 vs RK4 below 1e-11')
    print('Log volume and integrated log frequency residuals below 1e-12')
    compare(cases)
if __name__=='__main__':main()
