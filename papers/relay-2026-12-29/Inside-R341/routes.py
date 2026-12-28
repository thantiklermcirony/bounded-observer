"""Check archived lower witnesses and simulate the one-qubit schedules.
Replay needs no optimizer or access to the fitted coefficients.
"""
from pathlib import Path
import numpy as np
import csv
root=Path(__file__).parent
names=sorted(p.stem for p in root.glob('MQC*.csv'))+['Bao60']

def export(directory):
    from passes import test
    with open(directory/'gates.csv','x',newline='',encoding='utf8') as op,open(directory/'witness.csv','x',newline='',encoding='utf8') as wi:
        gate=csv.writer(op,lineterminator='\n')
        wt=csv.writer(wi,lineterminator='\n')
        gate.writerow(['trace','step','a_real','a_imag','b_real','b_imag'])
        wt.writerow(['trace','row','weight'])
        for name in names:
            x,y,e,fit,d,c,u,ops,v=test(name,60 if name=='Bao60' else int(name[5]))
            for j,z in enumerate([u]+[np.linalg.eigh(P)[1][:,-1] for P in ops]):
                gate.writerow([name,j,*[format(t,'.17g') for s in z for t in (s.real,s.imag)]])
            for i,t in enumerate(v):wt.writerow([name,i,format(t,'.17g')])

def read(name):
    def tab(path):
        with open(root/path,encoding='utf8') as f:
            rows=[r for r in list(csv.reader(f))[1:] if r[0]==name]
        assert [int(r[1]) for r in rows]==list(range(len(rows)))
        return np.array([r[2:] for r in rows],float)
    z=tab('gates.csv')
    signals=z[:,::2]+1j*z[:,1::2]
    assert np.max(abs(np.linalg.norm(signals,axis=1)-1))<2.e-14
    return signals/np.linalg.norm(signals,axis=1)[:,None],tab('witness.csv').ravel()

def check(name):
    x,y,e=np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1).T
    z,v=read(name)
    d=len(z)-1
    state=np.tile(z[0],(len(x),1))
    for axis in z[1:]:
        state+=((np.exp(1j*x)-1)*(state@axis.conj()))[:,None]*axis
    assert np.max(abs(np.sum(abs(state)**2,axis=1)-1))<2e-12
    upper=max(abs(abs(state[:,0])**2-y)/e)
    debt=abs(sum(v))
    for j in range(1,d):debt+=2*abs(v@np.exp(1j*j*x))
    lower=(v@y-debt)/(np.abs(v)@e)
    assert upper<3<lower
    print(f"{name:14} {d:2d}   replay {upper:9.5f}   excluded below d at {lower:9.5f}")
    return d,upper,lower

if __name__=='__main__':
    for name in names:check(name)
    print("All frozen one-qubit schedules and lower witnesses independently reproduced.")
