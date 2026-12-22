"""External check only. Uses CAMB's own initial state, metric and perturbations."""
from horizon import *
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Imprint'))
import plasma
def control():
    p=plasma.params(RD,C)
    p.set_for_lmax(1600,lens_potential_accuracy=0)
    r=plasma.camb.get_results(p)
    def cmb(which):return binning(which(lmax=hi,CMB_unit='muK')[lo:hi+1,[0,3,1]].T)
    return cmb(r.get_unlensed_scalar_cls),cmb(r.get_lensed_scalar_cls)
if __name__=='__main__':
    u,l=control()
    np.savetxt(sys.stdout,np.column_stack([centers,u.T,l.T]),fmt='%.8g',header='ell raw_TT raw_TE raw_EE lensed_TT lensed_TE lensed_EE')
