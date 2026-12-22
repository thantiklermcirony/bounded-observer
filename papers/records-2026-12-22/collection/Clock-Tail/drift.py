"""Convergence study for the independent time and energy tests of the frozen fields."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Autonomous-Reader'))
from waves import World, np, pi
from scipy.integrate import cumulative_simpson,simpson

def run(n,m):
    w=World(n,m)
    a=w.solve(0.,0.)
    psi,chi,*_=a['seed']
    g,gt,gr,J,*_=a['coefs']
    E=sum(a['energy'][:2])
    # Energy of zero-data forced waves in sine coordinates at each time.
    # Numerical convention as in World.energy for a finished force.
    def free(f,omega):
        v=w.sine(f)*np.exp(1j*w.t[:,None]*omega)
        c=cumulative_simpson(v.real,dx=w.dt,axis=0)
        s=cumulative_simpson(v.imag,dx=w.dt,axis=0)
        return np.r_[0,pi*w.dr**2/3*np.sum(c*c+s*s,axis=1)]
    F=g*psi
    U=np.sum(g*(chi-w.beta*F),axis=0)
    e=free(U,w.k)+sum(free(q,w.wm) for q in F)
    e+=4*pi*w.dr*np.sum((.5*w.beta*F*F-F*chi)*w.r**2,axis=(0,2))
    j=3*w.nt//2
    I=simpson(e[:j+1],dx=w.dt)
    J3=I-4.5*E
    direct=w.integral((3+w.t[:,None])*J)
    t0=I/E-1.5
    print('%3d  %.6f  %.9f  %.9f  %.9f  %.9f  %.6f  %.7f'%(n,m,E,I,J3,direct,t0,6*J3/E))
    assert E>0 and J3>0 and t0>3 and np.max(abs(a['out']-1))<1.e-8
    return np.array([E,I,J3,direct,t0,6*J3/E])

print('n   mass      E0           integral E   J3 energy    J3 source    time zero   slope coefficient')
for mass in (.5,2/3):
    y=np.array([run(n,mass) for n in (80,120,160,200,240)])
    print('last two absolute changes',' '.join('%.3g'%t for t in abs(y[-1]-y[-2])))
    print('last independent J3 difference %.3g'%abs(y[-1,2]-y[-1,3]))
    assert abs(y[-1,2]-y[-1,3])<1.e-5
    assert abs(y[-1,4]-y[-2,4])<.001
print('These are predictions from the limiting flat trajectories. No observed data.')
