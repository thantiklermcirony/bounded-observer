"""Write inspectable, synthetic input fixtures outside the checkout. No hardware."""
import argparse
import itertools
import json
from pathlib import Path
import numpy as np

def save(folder, number, log=None):
    folder=Path(folder)
    folder.mkdir(parents=True,exist_ok=False)
    rng=np.random.default_rng(number+41288)
    if log is None:
        log=dict(version="ida-read-1",mode="full",run=f"synthetic-{number}",
            complete=True,interruptions=[],trials=[],originMs=number*86400000,base=0.)
        cells=list(itertools.product([0,1],"LR","LR"))
        rng.shuffle(cells)
        for j,(hard,odd,target) in enumerate(cells):
            t=62.+32*j
            log['trials'].append(dict(start=t,returnAt=t+8,probe=t+28.25,
                odd=odd,hard=hard,target=target,rating=int(rng.integers(1,6)),
                search=odd,searchRT=float(rng.uniform(1,6)),choice=target,
                rt=float(rng.uniform(.22,.65))))
    conf=dict(channel="demo",fs=64,units="uV",session=number,offset_s=-log['base'],
        rate=1.,sync_error_s=0.,checked=True,source="synthetic")
    for name,data in [('events',log),('alignment',conf)]:
        (folder/(name+'.json')).write_text(json.dumps(data,indent=2),encoding='utf8')
    t=np.arange(int(np.ceil(log['trials'][-1]['probe']+3-log['base']))*64)/64
    signal=(9+2*np.sin(.08*t))*np.sin(2*np.pi*10*t)+rng.normal(size=len(t))
    np.savetxt(folder/'eeg.csv',np.c_[t,signal],header='t,demo',comments='',delimiter=',',fmt='%.7f')
    t=t[::32]
    np.savetxt(folder/'pulse.csv',np.c_[t,70+4*np.cos(t/7),np.ones(len(t))],
               header='t,bpm,quality',comments='',delimiter=',',fmt='%.7f')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('destination',type=Path)
    args=p.parse_args()
    args.destination.mkdir(parents=True,exist_ok=False)
    for n in range(1,13):
        save(args.destination/f'run{n:02}',n)
    print('Written 12 synthetic sessions. No physiological observations.')
