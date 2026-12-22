"""Two microscopic transport rules in different proportions. Solve for common geometry."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Clock-Test'))
from coupled import History,K,exp,np,solve_ivp
from scipy.interpolate import CubicHermiteSpline
W=10/(24*4*K)
ETA=.01
Y0=.12
U=.001
MASS=.001
def run(n,side,mag=U,mass=MASS,tol=2.e-11):
    frames=[(History(n,2,label,0.,W),count/3) for label,count in
            [('left',3-side),('right',side)] if count]
    init=frames[0][0]
    assert all(abs(f.initialE-init.initialE)<1.e-11 for f,p in frames)
    width=len(init.initial)
    H0=((init.initialE/2+mag+mass)/(2*K)+ETA*W*W)/(2*W)
    state=np.r_[0.,H0,W,0.,np.concatenate([f.initial for f,p in frames])]
    def rhs(y,z,check=False):
        x,H,h,chi=z[:4].real
        assert h>0
        w=W*exp(-x-y)
        kinetic=2*K*w*w*(1+ETA)
        flux=mag*exp(-2*y)
        dust=mass*exp(-x-y)
        en=px=py=purity=0.
        changes=[]
        for (f,p),block in zip(frames,z[4:].reshape(-1,width)):
            e,a,b,vel=f.field(x,y,block,not check)
            en+=p*e
            px+=p*a
            py+=p*b
            if check:purity=max(purity,abs(f.weights@(abs(block)**2-abs(f.initial)**2)))
            else:changes.append(vel)
        if check:
            return abs(h*h+2*H*h-(en+kinetic+flux+dust)/(2*K)),purity,(px-en-2*flux-dust)/(8*K*h*h)
        dh=-(3*h*h+(px+kinetic-flux)/(2*K))/2
        dH=-(py+kinetic+flux)/(2*K)-dh-H*H-h*h-H*h
        return np.concatenate(([H,dH,dh,w],np.concatenate(changes)))/(2*h)
    # Sample every 1e-4. Cubic Hermite interpolation uses the phase AND the speed.
    ys=np.linspace(.107,.127,201)
    out=solve_ivp(rhs,(0.,ys[-1]),state,method='DOP853',rtol=tol,atol=tol*.001,t_eval=ys)
    assert out.success
    x,H,h,chi=out.y[:4].real
    speed=W*np.exp(-x-ys)/(2*h)
    track=CubicHermiteSpline(ys,chi,speed,extrapolate=False)
    errs=[]
    for j in range(5,200,10):
        a,b,d=rhs(ys[j],out.y[:,j],True)
        ratio=(speed[j+1]-speed[j-1])/.0002/speed[j]
        errs.append((a,b,abs(d-ratio)))
    maxerr=np.max(errs,axis=0)
    assert max(maxerr[:2])<1e-8 and maxerr[-1]<5.e-6,maxerr
    assert max(abs(CubicHermiteSpline(ys[::2],chi[::2],speed[::2])(ys)-chi))<2.e-11
    return np.array([ys,chi,speed]),maxerr
def cases():
    for n in (7,8,9):
        for side in range(4):yield n,side,U,MASS,2.e-11
    for mag,mass,tol in [(U,MASS,1.e-12),(.002,MASS,2.e-11),(U,0.,2.e-11)]:
        for side in range(4):yield 8,side,mag,mass,tol
    for side in (0,3):yield 8,side,0.,0.,2.e-11
def main():
    import json
    print('cut fraction_index flux mass tolerance chi dchi_dy constraint purity stress_delta')
    with open('tracks.txt','w',encoding='ascii') as data:
        for spec in cases():
            n,side,mag,mass,tol=spec
            path,err=run(*spec)
            chi,d=path[1:,130]
            print(*spec,f'{chi:.11f}',f'{d:.11f}',*[f'{val:.1e}' for val in err],flush=True)
            print(json.dumps([spec,path.tolist()],separators=(',',':')),file=data,flush=True)
            if mag==0:
                import register
                assert abs(chi-register.crossing(n,'left' if side==0 else 'right',ETA,mean=W)[1][11])<1.e-10
if __name__=='__main__':main()
