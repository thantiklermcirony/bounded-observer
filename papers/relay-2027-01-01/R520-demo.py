"""Four-button demonstration. Standard library Python 3.11, synthetic records only.

python -B R520-demo.py                  # fresh masked run with a replay seed
python -B R520-demo.py --seed 520       # replay
python -B R520-demo.py --seed 520 --control  # gains redrawn on every press
python -B R520-demo.py --seed 520 --csv trial.csv  # save the transcript in a NEW file

This exercise simulates both the instrument and the reader. It does not certify
a physical device or provide independent experimental blinding.
"""
import argparse
import csv
from math import sqrt
from random import Random, SystemRandom

def sign(rng):
    return 1 if rng.getrandbits(1) else -1

def setting(rng,retained):
    if retained:
        return sign(rng)/sqrt(2),sign(rng)/sqrt(2)
    return rng.choice([(0,sign(rng)),(sign(rng),0)])

def record(rng,retained,control):
    for _ in range(47):
        gains=setting(rng,retained)
        v=[]
        for axis in (0,0,1,1):
            if control:gains=setting(rng,retained)
            v.append(1 if rng.random()<(1+gains[axis])/2 else -1)
        yield tuple(v)

def read(blocks):
    # Accept only the blinded sign records. No access to instrument or random state.
    if len(blocks)!=47:raise ValueError('47 complete blocks required')
    for x in blocks:
        if len(x)!=4 or any(v not in [-1,1] for v in x):
            raise ValueError('Four signs per block required')
    marks=tuple(i+1 for i,(a,b,c,d) in enumerate(blocks) if a!=b and c!=d)
    return bool(marks),marks

def run(seed,control,path=None):
    rng=Random(seed)
    truth=bool(rng.getrandbits(1))
    blocks=tuple(record(rng,truth,control))
    decision,marks=read(blocks)
    label=lambda x:'retention' if x else 'loss'
    print('Simulation only. Four presses per block, 47 blocks.')
    print('Double disagreements',len(marks),'in blocks',marks)
    if control:print('Control. Setting changed after every press. Inference disabled.')
    else:print('Decision from signs',label(decision))
    print('Generator revealed after scoring',label(truth))
    print('Replay seed',seed)
    if path is not None:
        with open(path,'x',newline='',encoding='utf8') as h:
            out=csv.writer(h)
            out.writerow(['synthetic_block','a1','a2','b1','b2','mark','control'])
            for i,x in enumerate(blocks,1):out.writerow([i,*x,int(i in marks),int(control)])

if __name__=='__main__':
    ap=argparse.ArgumentParser(description='Run a synthetic four-button trial.')
    ap.add_argument('--seed',type=int)
    ap.add_argument('--control',action='store_true')
    ap.add_argument('--csv',help='Create a new file with the synthetic signs')
    args=ap.parse_args()
    run(args.seed if args.seed is not None else SystemRandom().getrandbits(64),
        args.control,args.csv)
