"""Forecast exclusively from the saved Paul coordinates. No feature table is opened."""
from pathlib import Path
from four import hyper
import sys,numpy as np,hashlib
def forecast(folder):
    f=next(folder.glob('Paul_MFI*.csv'))
    z=np.loadtxt(f,delimiter=',')
    K=np.exp(-2*hyper(z))
    a=np.ones(len(z))
    for _ in range(1000):
        row=a*(K@a)
        if abs(row-1).max()<1e-11:break
        a/=np.sqrt(row)
    assert abs(row-1).max()<1e-11
    assert K.min()/len(z)>1e-20 and K.min()*a.min()**2>1e-20
    gain=np.log(a*a*K.sum(axis=1)).mean()
    return len(z),gain,hashlib.sha256(f.read_bytes()).hexdigest()
if __name__=='__main__':
    n,g,h=forecast(Path(sys.argv[1]))
    print('Paul',n,'coordinate SHA256',h)
    print('Forecast absolute drop in forward KL, nats per row %.12f'%g)
    print('Separate empirical bet: symmetric loss decreases. No magnitude specified.')
