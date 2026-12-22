"""Independent conventional lensed and unlensed control for the held-out range."""
from detail import *
import standard
def reference():
    plasma=standard.plasma
    p=plasma.params(RD,C)
    p.set_for_lmax(2600,lens_potential_accuracy=0)
    r=plasma.camb.get_results(p)
    def cmb(which):return binall(which(lmax=maxl,CMB_unit='muK')[lo:maxl+1,[0,3,1]].T)
    return cmb(r.get_unlensed_scalar_cls),cmb(r.get_lensed_scalar_cls)
if __name__=='__main__':
    U,L=reference()
    np.savetxt(sys.stdout,np.column_stack([centres,U.T,L.T]),fmt='%.9g',header='ell raw_TT raw_TE raw_EE lensed_TT lensed_TE lensed_EE')
