"""Dense test of rapid primordial modulation against the full 189 primary bands."""
from sky import *
import sky
from scipy.integrate import quad
def main():
    sky.cycles=list(range(8,257,8))
    a,b=solvegrid(grid1,32,1.e-7,'flcheck.npz',[4,2])
    d=quad(lambda y:1/np.sqrt(A+C*y**3+R*y**4),1,1090.7243307)[0]
    print('last-scattering distance and diameter %.7f %.7f'%(d,2*d))
    print('m min_phase_distance inner_only_distance max_TT max_TE max_EE l2_189 quadrature_max')
    for i,m in enumerate(sky.cycles):
        print(m,*('%.7g'%v for v in [10*np.pi*m/(32*np.exp(.14)),10*np.pi*m/(18*np.exp(.14)),
           *abs(b[i]).max(axis=1),np.linalg.norm(b[i]),abs(b[i]-a[i]).max()]))
if __name__=='__main__':main()
