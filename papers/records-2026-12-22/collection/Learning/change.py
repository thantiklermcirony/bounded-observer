"""The surviving Fourier mode, direct stress intervention, switch and storage costs."""
from sum_all import kernel
from test import np,FAST
from birth import launch,release,W,H,K
def main():
    print('shots asymptotic_accuracy')
    for m in [1,7,31,63]:
        c=kernel(m,(1,-3,3))[2*m-1,2*m+3] if m>1 else 0j
        print(m,f'{.5+.5*c.real:.10f}')
    print('cells_per_probe total_cells memory_bits')
    print(12*FAST,379*12*FAST,379+6*6+3*8+3*8+1)
    width=1.e-17
    print('per_contact_distance_bound and 379_contact_bound_given_speed_le_one')
    print('%.10g %.10g'%(np.pi/2*FAST*width,379*np.pi/2*FAST*width))
    print('n side mass rho p_x limit_curvature actual_curvature cos_change_from_light')
    for n in [8,9]:
        for side in ['left','right']:
            model=launch(n,side)
            for dust in [.001,.033]:
                rho=model[1]+dust
                p=model[2]
                v=W/(2*np.sqrt(rho/(6*K)))
                curvature=2*FAST*H**2*v*.75*(p/rho-1)
                actual=np.diff(release(model,dust)[:4]*2*FAST,n=2)[0]
                if dust==.001:light=actual
                print(n,side,dust,*[f'{x:.9f}' for x in [rho,p,curvature,actual,np.cos(actual-light)]])
                assert abs(actual-curvature)<.004
                if dust>.001:assert np.cos(actual-light)<-.999
    print('Checks passed.')
if __name__=='__main__':main()
