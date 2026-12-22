"""Independent basis decomposition at z=2.34 for the radial shift calculation."""
from transfer import basis,collect,mesh
import numpy as np
import sys
if __name__=='__main__':
    print('# b and comoving density for the common, plasma and cold columns')
    a=collect(mesh(),worker=basis)
    np.savetxt(sys.stdout,a[:,[0,1,5,9]],fmt='%.10e')
