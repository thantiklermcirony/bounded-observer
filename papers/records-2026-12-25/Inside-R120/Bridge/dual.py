"""Full synthetic cross-test. Inference receives flag probabilities, labels and calibrated A."""
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve

def trial(kappa,L,center,half,spectators,n=65536):
    p=24*(np.arange(n)/n-.5)
    r=(np.arange(n)-n//2)*2*np.pi/24
    idx=abs(p-center)<half
    f=np.cos(np.pi*(p[idx]-center)/(2*half))
    g=-1j*f/np.linalg.norm(f)/(p[idx]-1j)
    weights=abs(g)**2
    A=weights@p[idx]**(-2)/sum(weights)
    angular=np.zeros(n,complex)
    density=np.zeros(n)
    for cost,weight in spectators:
        angular[idx]=g*np.exp(-1j*L*np.sqrt(2/(3*kappa))*np.sqrt(p[idx]**2+4+cost))
        F=np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(angular),norm='ortho'))
        density+=weight*abs(F)**2
    # Cross-correlate with h^2 by linear convolution. Include every possible difference.
    offset=(np.arange(2*n-1)-(n-1))*2*np.pi/24
    prob=fftconvolve(density,(.5-.5*np.tanh(offset))**2,mode='valid')
    for j in range(0,n,n//8):
        assert abs(prob[j]-density@((.5+.5*np.tanh(r-r[j]))**2))<1e-11
    assert np.diff(prob).max()<1e-12 and abs(prob[0]-sum(weights))<1e-11
    return A,r/L,prob

def read(row):
    A,w,prob=row
    # Clip the inverse at speed 0.12 to control the contribution of near-zero tails.
    points=.5*(w[:-1]+w[1:])
    mass=prob[:-1]-prob[1:]
    Y=mass@(1/np.maximum(.12,points)**2)/sum(mass)
    return A,Y
def estimate(rows):
    (a,y),(b,z)=map(read,rows[:2])
    slope=(y-z)/(a-b)
    intercept=y-slope*a
    c,t=read(rows[2])
    return 2*intercept/3,t-(intercept+slope*c)
def experiment(k,L,n=65536,changed=False):
    data=[]
    for i,(c,d) in enumerate([(1.1,.25),(3.,.5),(2.,.3)]):
        extra=((.25,.4),(1.5,.6)) if not changed or i!=2 else ((4.,1.),)
        data.append(trial(k,L,c,d,extra,n))
    return estimate(data)

if __name__=='__main__':
    lines=(Path(__file__).resolve().parents[1]/'Inverse'/'check.txt').read_text().splitlines()
    classical=[float(t.split()[2]) for t in lines if '1E-6' in t]
    print('Synthetic flag probabilities -> moment estimate -> kappa. Third preparation withheld.')
    for k,load in zip([.8,.4],classical,strict=True):
        fits=[]
        for L in [200,400,800,1600]:
            val,miss=experiment(k,L)
            fits.append(val)
            print('lambda*u %4d  loaded-wave fit %.8f  flag fit %.8f  withheld % .7f'%(L,load,val,miss))
        test=experiment(k,L,n=131072)
        assert max(abs(test[0]-val),abs(test[1]-miss))<2e-8
        assert abs(val-load)<.0004 and abs(val-k)<.0008 and abs(miss)<.0004
        print('Doubling spectral grid changes both entries by less than 2e-8.')
        print('Exploratory quadratic extrapolation %.8f'%((fits[-3]-6*fits[-2]+8*fits[-1])/3))
        _,bad=experiment(k,L,changed=True)
        assert abs(bad)>.45
        print('changed hidden energy on third preparation, residual %.7f'%bad)
