"""A proposed hardware comparison. Offline schedule, scorer and planning simulations.

python prospective.py plan
python prospective.py schedule --seed 100001 --out schedule.csv
python prospective.py score counts.csv

No job submission. Example seeds are public. Choose and commit a fresh seed before use.
"""
import argparse, csv, hashlib, json
from pathlib import Path
import numpy as np

B,N=30,5000
T=1.6991270265334972  # t(29) one-sided .95
ETA=(4+np.sqrt(2.))**2/36
MARGIN=0.10
MIN_GAP=0.002
ANGLE=np.array([1,-1,3,-3,0])

def setting_probabilities():
    # Four equatorial pi/2 pulses with phases in multiples of pi/4.
    def pulse(k):
        z=np.exp(1j*np.pi*k/4)
        return np.array([[1,-1j*np.conj(z)],[-1j*z,1]])/np.sqrt(2)
    x=[]
    for read in -ANGLE[:4]:
        for prep in ANGLE:
            ket=np.array([1.,0.])
            for a in [0,prep,read,0]: ket=pulse(a)@ket
            x.append(abs(ket[1])**2)
    return np.array(x)

X=setting_probabilities()
HIGH=X>.625
assert list(np.flatnonzero(HIGH))==[2,3,7,8,10,11,14,15,16,19]
assert np.isclose(X.var(),.09)
assert np.isclose((X[HIGH].mean()-X[~HIGH].mean())**2/4/X.var(),ETA)

def contrasts(p):
    # Last 3 dimensions are independent block, panel and assigned setting.
    d=p[...,HIGH].mean(-1)-p[...,~HIGH].mean(-1)
    c=p-p.mean(-1,keepdims=True)
    full=(c[...,0,:]*c[...,1,:]).mean(-1)
    bit=d[...,0]*d[...,1]/4
    return np.stack((d.mean(-1)-MIN_GAP,full,bit-(ETA-MARGIN)*full,
                     (ETA+MARGIN)*full-bit,bit),axis=-1)

def bounds(v):
    mean=v.mean(-2)
    half=T*v.std(axis=-2,ddof=1)/np.sqrt(B)
    return mean,mean-half,mean+half

def score(path):
    p=np.full((B,2,20),np.nan)
    with open(path,encoding='utf-8-sig',newline='') as fp:
        for row in csv.DictReader(fp):
            j,k,s,n,y=map(int,(row[t] for t in ('block','panel','setting','shots','ones')))
            if not (0<=j<B and 0<=k<2 and 0<=s<20 and n==N and 0<=y<=n):
                raise ValueError('Invalid design index, allocation or count')
            if np.isfinite(p[j,k,s]): raise ValueError('Duplicate cell')
            p[j,k,s]=y/n
    if not np.isfinite(p).all(): raise ValueError('Missing cell: flag the run incomplete')
    m,l,u=bounds(contrasts(p))
    names=['gap_minus_0.002','full_gain','above_lower_margin','below_upper_margin','bit_gain']
    print('Contrast, mean, lower and upper limits of central 90% interval')
    for row in zip(names,m,l,u):print(*row)
    print('Mean gap',m[0]+MIN_GAP)
    print('Joint pass' if (l[:4]>0).all() else 'Joint prediction did not pass')
    if l[1]>0: print('Gain ratio, descriptive only',m[4]/m[1])
    if u[0]<0:print('Gap lies below the practical target')
    if l[1]>0 and (u[2]<0 or u[3]<0):print('Retention outside the proposed band')
    print('Input SHA256',hashlib.sha256(path.read_bytes()).hexdigest())

def schedule(seed,path):
    rng=np.random.default_rng(seed)
    # Each panel is an independently shuffled multiset, not 1000 adjacent repeats.
    with open(path,'x',newline='',encoding='utf-8') as f:
        w=csv.writer(f)
        w.writerow(['block','panel','position','setting','beta_pi_over_4','phi_pi_over_4','bit'])
        for j in range(B):
            for k in range(2):
                for pos,s in enumerate(rng.permutation(np.repeat(np.arange(20),N))):
                    w.writerow([j,k,pos,s,ANGLE[s%5],-ANGLE[s//5],int(HIGH[s])])
    print('SHA256',hashlib.sha256(path.read_bytes()).hexdigest())

def plan():
    rng=np.random.default_rng(18122026)
    print('Ideal class probability by setting',X)
    print('Expected retention for affine response',ETA)
    for size in [1000,N]:
        print('Shots per setting per panel:',size)
        for slope in (0.,.005,.01,.015,.02):
            p=.016+slope*X
            hits=0;gaps=0
            for _ in range(20):
                obs=rng.binomial(size,p,size=(250,B,2,20))/size
                lower=bounds(contrasts(obs))[1]
                hits+=int((lower[...,:4]>0).all(-1).sum())
                gaps+=int((lower[:,0]>0).sum())
            print('slope, gap, gap only, joint pass',slope,p[HIGH].mean()-p[~HIGH].mean(),gaps/5000,hits/5000)
    # Instrument checks. A constant response fails. A large affine effect passes.
    # A pure two-class response has retention 1 and fails the upper margin.
    for p,expected in [(0*X+.016,False),(.016+.015*X,True),(.016+.01*HIGH,False)]:
        v=contrasts(np.broadcast_to(p,(B,2,20)))
        assert bool((bounds(v)[1][:4]>0).all())==expected
    print('Three deterministic instrument checks passed.')

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    commands=cli.add_subparsers(dest='op',required=True)
    commands.add_parser('plan')
    sc=commands.add_parser('schedule')
    sc.add_argument('--seed',type=int,required=True)
    sc.add_argument('--out',type=Path,required=True)
    commands.add_parser('score').add_argument('file',type=Path)
    args=cli.parse_args()
    if args.op=='plan': plan()
    elif args.op=='schedule': schedule(args.seed,args.out)
    else: score(args.file)
