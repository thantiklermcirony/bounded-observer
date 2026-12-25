"""Same resonances and calibrated vertices, changing the potential scale only."""
import importlib.util
from pathlib import Path
import math
def get_run(folder):
    path=Path(__file__).resolve().parents[1]/folder/'check.py'
    spec=importlib.util.spec_from_file_location(folder,path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.run
envelope=get_run('Gain')
field=get_run('Packets')

if __name__=='__main__':
    # At kappa=0 the exact transverse equation for V_F has the same
    # coefficients as the F=1 solver with its internal g argument set to g/F.
    print('g=1/8 fixed. T=12. Changing only F. D=rest energy/alpha.')
    print('F  D  rho  response at alpha=1/8, 1/16, 1/32  limiting envelope')
    for F in (.5,.8,1.,1.25,2.):
        D=16/F**2
        rho=math.sqrt(D)/8
        assert abs(rho-.5/F)<1e-12
        b,_=envelope(12,n=48,rho=rho)
        y=[abs(field(1/d,0,T=12,full=True,L=32,g=.125/F)[0,0]) for d in [8,16,32]]
        print('%g %g %.4f '%(F,D,rho)+'  '.join('%.5f'%v for v in y+[b]))
        assert abs(y[-1]/b-1)<.04
