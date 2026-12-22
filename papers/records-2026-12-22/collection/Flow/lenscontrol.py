"""Independent CAMB lensing controls using the external plasma calibration."""
from lensing import *
import standard
def make_lens():
    pl=standard.plasma
    camb=pl.camb
    out=[]
    for nl in (False,True):
        p=pl.params(RD,C)
        p.set_for_lmax(2500,lens_potential_accuracy=1)
        p.NonLinear=camb.model.NonLinear_lens if nl else camb.model.NonLinear_none
        raw=camb.get_results(p).get_lens_potential_cls(lmax=400,raw_cl=True)[:,0]
        z=np.arange(401,dtype=float)
        out.append(raw*(z*(z+1.))**2/4.)
    return np.array(out)
if __name__=='__main__':
    a=make_lens()
    np.savetxt(sys.stdout,a.T,fmt='%.9g',header='linear nonlinear convergence, rows 0..400')
