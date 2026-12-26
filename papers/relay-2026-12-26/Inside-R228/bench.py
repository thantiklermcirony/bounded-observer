"""Independent full-matrix forward integration for the interactive comparison."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import coupled as c
import gravity as g

def run(al,angle,check=False):
    # Use full metric variables. Evolve in original wave-counter time.
    x=c.initial()
    x[28]=-.18*np.cos(angle)-.2*np.sqrt(3)*np.sin(angle)
    x[32:35]=.2*np.cos(angle)-.18/np.sqrt(3)*np.sin(angle)
    init=np.r_[x,1.,0.]
    sol=solve_ivp(lambda t,y:g.rhs(t,y,al),(0,.8),init,method="DOP853",
                  rtol=2.e-12,atol=1.e-13,max_step=.035,dense_output=True)
    assert sol.success
    def u(t):
        blocks=sol.sol(t)[1:10].T.reshape(-1,3,3)
        return np.linalg.det(blocks)**(1/6)
    def hit(a):return brentq(lambda t:u(t)[0]-a,0.,.8)
    gates=[hit(v/16) for v in (23,24,26)]
    def val(when):
        return sol.sol(when)[19:27]
    # Close the two counter integrals and the dilution integral separately.
    def phase(l,r,density):
        def segment(a,b,fade):
            t=(b+a+(b-a)*nodes)/2
            A=val(t)
            power=((A[0 if density else 1:]/A[:1])**2).sum(axis=0)
            if fade:
                f=16*(u(t)-23/16 if density else t-l)
                power=power*(1-3*f**2+2*f**3)
            return (b-a)/2*(power@weights)
        return segment(0.,l,False)+segment(l,r,True)
    P=phase(*gates[:2],True)
    L=phase(10/16,11/16,False)
    E=phase(6/16,7/16,False)
    v=sol.sol(gates[-1])
    slope=3/(13/8*np.trace(v[10:19].reshape(3,3)))
    S=(6*L-13*E)/7
    if al:
        assert 1.17<P<1.20 and -.2817<S<-.27935 and 1.33<slope<1.36
    else:
        assert .96<P<.98 and -.27635<S<-.274 and .85<slope<.88
    if check:
        assert abs(P-(1.184789744 if al else .969537679))<1e-8
        assert abs(L-(.744456669 if al else .753697282))<1e-8
    return list(map(float,(P,L,S,slope)))

nodes,weights=np.polynomial.legendre.leggauss(40)
def data():
    cases=[]
    for alpha in (0.,.1):
        cases.append([[round(v,10) for v in run(alpha,j/100,j==0)] for j in range(-20,21)])
    tie=run(.1,-.12146839126195492)
    assert abs(tie[1]-cases[0][20][1])<1.e-9
    return {'path':cases,'tie':[round(v,10) for v in tie]}

if __name__=='__main__':
    curves=data()
    print('Full spatial evolution. 41 angles per law plus unsigned alias.')
    print('Density phase, unsigned phase, signed phase, final dT/du')
    for row in [curves['path'][0][20],curves['path'][1][20],curves['tie']]:
        print(' '.join('%.9f'%v for v in row))
