"""Numerical external control. Write conditional tables with CAMB 1.6.6."""
from bath import *
from scipy.optimize import root
import camb
import os
os.environ['OMP_NUM_THREADS']='2'
assert camb.__version__=='1.6.6'
theta0=1.04109
def params(rd,ct):
    p=camb.CAMBparams()
    h0,dm=parameters(rd,ct)
    p.set_cosmology(H0=h0,ombh2=B,omch2=dm,mnu=0,nnu=NE,TCMB=T,tau=.0544)
    p.InitPower.set_params(ns=.9649,As=exp(3.044)*1e-10)
    p.set_accuracy(AccuracyBoost=1.5)
    return p
def clock(rd,ct):
    d=camb.get_background(params(rd,ct)).get_derived_params()
    ratio=d['thetastar']
    a=d['DAstar']*1000/rd*sqrt(w)
    return d['rdrag'],ratio*a/sin(a),d['zdrag'],d['rstar'],d['zstar']
def solve():
    r1=brentq(lambda r:clock(r,C)[0]-r,142,154,xtol=1e-6)
    def residual(x):
        rd,c=x
        r,t,*_=clock(rd,c*1e-4)
        return [r-rd,1000*(t-theta0)]
    sol=root(residual,[r1,C*1e4],options={'eps':1e-9,'xtol':1e-8})
    assert np.max(abs(sol.fun))<.0001,sol
    return [(r1,C),(sol.x[0],sol.x[1]*1e-4)]
def volume(rd,ct):
    R=OR*(rd/L)**2
    def inv(z):return 1/sqrt(A+ct*(1+z)**3+R*(1+z)**4)
    def fid(z):return L/sqrt(.69+.31*(1+z)**3)
    s=quad(inv,0,.61)[0]
    trans=quad(fid,0,.61)[0]*sqrt(w)/sin(sqrt(w)*s)
    radial=fid(.61)/inv(.61)
    return trans,radial,(trans**2*radial)**(1/3)
def main():
    print('id rd_Mpc C H0 omega_c 100theta* z_drag r_star z_star DESI_Q s_perp s_parallel s_volume')
    states=solve()
    for i,(r,ct) in enumerate(states):
        h0,dm=parameters(r,ct)
        dd=clock(r,ct)
        assert abs(dd[0]-r)<1e-5
        print(i,' '.join('%.11g'%x for x in (r,ct,h0,dm,*dd[1:],sky.score(sky.trial([A,0,ct,0,OR*(r/L)**2,w])),*volume(r,ct))))
    print('id k_fid k_phys P_density P_vel_cdm P_cross P_vel_baryon (powers in fiducial volume)')
    for i,(r,ct) in enumerate(states):
        p=params(r,ct)
        p.WantCls=False
        p.set_matter_power(redshifts=[.61],kmax=1.0,k_per_logint=120,silent=True)
        res=camb.get_results(p)
        k=.025+np.arange(8)*.01
        factor=volume(r,ct)[2]/r
        def value(a,b):
            interp=res.get_matter_power_interpolator(nonlinear=False,var1=a,var2=b,
                    hubble_units=False,k_hunit=False)
            return interp.P(.61,k*factor)*factor**3
        den='delta_nonu'
        v='v_newtonian_cdm'
        vb='v_newtonian_baryon'
        vals=value(den,den),value(v,v),value(den,v),value(vb,vb)
        assert max(abs(vals[2]**2/(vals[0]*vals[1])-1))<.0001
        for row in zip(k,k*factor,*vals):
            print(i,' '.join('%.10g'%x for x in row))
if __name__=='__main__':main()
