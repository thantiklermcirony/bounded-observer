"""IDA Recoverability Lab. One person's chronologically ordered sessions.
Training and scoring are offline. No network or actuator.
"""
import argparse
import json
import math
from pathlib import Path
import numpy as np

BETA = 0.05
STEP = 4
DECAY = math.exp(-BETA*STEP)
CAP = 2.0
MODELS = ('context', 'present', 'history', 'ordinary', 'ida', 'shape')
def require(test, why):
    if not test:
        raise ValueError(why)

def calibrate(x):
    """Frozen quiet-session centre and component scales. No future task data."""
    x = np.asarray(x, float)
    require(x.ndim == 2 and x.shape[0] >= 12 and x.shape[1] in (1,2)
            and np.isfinite(x).all(), 'invalid calibration')
    centre = np.median(x, axis=0)
    scale = 1.4826*np.median(abs(x-centre),axis=0)
    require(np.all(scale > 1e-8), 'unresolved reference spread')
    return centre, scale

def paths(z):
    """First two rows are the challenge. Next five are return. No probe input."""
    z = np.asarray(z, float)
    require(z.shape in ((7,1),(7,2)) and np.isfinite(z).all(), 'invalid trial features')
    d = np.sqrt((z*z).mean(axis=1))
    r = 0.
    load = []
    for v in d:
        r = DECAY*r+(1-DECAY)*max(0., v-1.)
        load.append(r)
    # Descriptive reference distance and finite backward slopes. Never actuate.
    return d, np.array(load), (d[-2]-d[-1])/STEP, (d[1]-d[-1])/(5*STEP)

def features(context, z):
    d, r, s4, s20 = paths(z)
    present = np.r_[context,z[-1],d[-1]]
    history = np.r_[present,z[:-1].ravel()]
    # Matched comparisons. A richer baseline contains the complete distance trace.
    ordinary = np.r_[history,d[1],d[2:].mean(),d[2:].max(),d[2:].std(),s4,s20]
    return dict(context=np.array(context,float),present=present,history=history,
                ordinary=ordinary,ida=np.r_[ordinary,r[-1],r[-1]-r[1]],
                shape=np.r_[history,d[:-1],np.maximum(d-1,0)])

def cost(choice, correct, rt):
    if choice is None:
        require(rt is None, 'timeout with response time')
        return CAP
    require(choice in ('L','R') and isinstance(rt,(int,float)) and 0<=rt<=CAP, 'response')
    return float(rt) if choice==correct else CAP

def read_session(folder, pulse=False):
    from signals import read_windows
    folder = Path(folder)
    raw = json.loads((folder/'events.json').read_text(encoding='utf8'))
    conf = json.loads((folder/'alignment.json').read_text(encoding='utf8'))
    require(raw['version']=='ida-read-1' and raw['complete'] is True and
            raw['mode']=='full' and not raw['interruptions'], 'incomplete or interrupted session')
    require(isinstance(conf['session'],int) and conf['session']>=1, 'session number')
    verify = conf['sync_error_s']
    a, b = conf['rate'], conf['offset_s']
    require(conf['checked'] is True and 0<=verify<=0.050 and
            .999<=a<=1.001 and math.isfinite(b),'clock alignment unresolved')
    require(conf['units']=='uV','expected uV')
    require(len(raw['trials'])==8,'eight trials required')
    names = ['alpha','bpm'] if pulse else ['alpha']
    def windows(t,n):
        starts = [a*t+b]
        for _ in range(1,n): starts.append(starts[-1]+STEP)
        # Hardware CSV timestamps are in recorder seconds. Require a unit-rate
        # common clock for contiguous windows, or transform offline first.
        require(a==1., 'correct clock drift before importing')
        chunks=read_windows(folder/'eeg.csv',conf['channel'],conf['fs'],starts,
                            folder/'pulse.csv' if pulse else None)
        require(len(chunks)==n,'incomplete stream output')
        return chunks
    def ok(w):
        return not w['reasons'] and all(w[k] is not None and np.isfinite(w[k]) for k in names)
    base=raw['base']
    cal=windows(base,15)
    good=np.array([[w[k] for k in names] for w in cal if ok(w)])
    try:
        ref=calibrate(good)
    except ValueError:
        ref=None
    rows=[]
    tasks=raw['trials']
    require(sorted(t['hard'] for t in tasks)==[0]*4+[1]*4,'unbalanced task order')
    require(sorted(t['target'] for t in tasks)==['L']*4+['R']*4,'unbalanced targets')
    require(np.isfinite(base) and base>=0, "invalid baseline onset")
    require(len({(t["hard"],t["target"],t["odd"]) for t in tasks})==8, "unbalanced design")
    prev=base+60-1e-8
    for j,t in enumerate(tasks):
        start, end, probe=t['start'], t['returnAt'], t['probe']
        require(prev<=start and 8-1e-8<=end-start<=8.25 and 20.25-1e-8<=probe-end<=20.5,'invalid timing')
        require(t['rating'] in range(1,6) and t['target'] in ('L','R'),'context')
        require(t["odd"] in ("L","R") and t["hard"] in (0,1), "bad task")
        require((t["search"] is None and t["searchRT"] is None) or (t["search"] in ("L","R") and 0<=t["searchRT"]<=8),"bad search response")
        prev=probe+2-1e-8
        w=windows(start,2)+windows(end,5)
        reasons=[reason for item in w for reason in item['reasons']]
        if ref is None: reasons.append('baseline')
        if not all(ok(v) for v in w): reasons.append('missing feature')
        z=None
        if not reasons:
            z=(np.array([[item[k] for k in names] for item in w])-ref[0])/ref[1]
        y=cost(t['choice'],t['target'],t['rt'])
        context=[j/7,t['hard'],t['rating'],float(t['search']==t['odd']),t['searchRT'] if t['searchRT'] is not None else 8.]
        rows.append({'session':conf['session'],'trial':j,'x':context,'z':z,'y':y,
                     'reasons':sorted(set(reasons)),'windows':w})
    return {'session':conf['session'],'run':raw['run'],'start_ms':raw['originMs']+1000*base,
            'sensor':[conf['channel'],conf['fs'],pulse],'calibration':cal,'rows':rows,
            'ref':None if ref is None else [x.tolist() for x in ref]}

def ridge(train,test,name):
    X=np.array([r['feat'][name] for r in train])
    Z=np.array([r['feat'][name] for r in test])
    y=np.array([r['y'] for r in train])
    mu=X.mean(0)
    sd=X.std(0)
    sd[sd<1e-8]=1.
    X=(X-mu)/sd
    Z=(Z-mu)/sd
    coef=np.linalg.solve(X.T@X+10*np.eye(X.shape[1]),X.T@(y-y.mean()))
    return np.clip(y.mean()+Z@coef,0,CAP)

def evaluate(rows):
    """First six sessions for fitting. Six later sessions read once as a test block."""
    require(len(rows)==96 and sorted((r['session'],r['trial']) for r in rows)
            ==[(i,j) for i in range(1,13) for j in range(8)], 'need sessions 1..12 with trials 0..7')
    rows=sorted(rows,key=lambda r:(r['session'],r['trial']))
    for r in rows:
        require(0<=r['y']<=CAP and np.isfinite(r['x']).all(),'outcome or context')
        r['feat']={'context':np.array(r['x'])} if r['z'] is None else features(r['x'],r['z'])
    sizes={r['z'].shape[1] for r in rows if r['z'] is not None}
    require(len(sizes)<=1,'mixed sensor sets')
    train,test=rows[:48],rows[48:]
    keep=lambda group:[r for r in group if r['z'] is not None]
    tr,te=keep(train),keep(test)
    mask=np.array([r['z'] is not None for r in test])
    report={'train_usable':len(tr),'test_usable':len(te),'sessions':[
        sum(r['z'] is not None for r in rows if r['session']==i) for i in range(1,13)]}
    if min(len(tr),len(te))<39 or min(report['sessions'])<4:
        return dict(report,status='insufficient coverage')
    # Every paired model is trained on exactly the same records.
    fallback=ridge(train,test,'context')
    y=np.array([r['y'] for r in test])
    losses={}
    report['paired_mae_s']={}
    report['all_mae_s']={}
    report['predictions_s']={}
    for k in MODELS:
        pred=fallback.copy()
        pred[mask]=ridge(tr,te,k)
        losses[k]=abs(y-pred)
        report['predictions_s'][k]=pred.tolist()
        report['paired_mae_s'][k]=float(losses[k][mask].mean())
        report['all_mae_s'][k]=float(losses[k].mean())
    report['all_context_refit_mae_s']=float(np.mean(abs(y-fallback)))
    gains={k:(losses[k]-losses['ida']).reshape(6,8).mean(axis=1) for k in MODELS if k!='ida'}
    report['gain_by_session_s']={k:u.tolist() for k,u in gains.items()}
    # Practical screening rule, not a calibrated significance test.
    ok=all(v.mean()>=.020 and (v>0).sum()>=5 for v in gains.values())
    ok=ok and report['all_context_refit_mae_s']-report['all_mae_s']['ida']>=.020
    return dict(report,status='screen met' if ok else 'screen missed')

def synthetic(seed=49,world='null'):
    rng=np.random.default_rng(seed)
    out=[]
    for i in range(1,13):
        for j in range(8):
            z=rng.normal(size=(7,2))*rng.uniform(.4,2.8)
            x=[j/7,j%2,int(rng.integers(1,6)),1.,2.]
            r=paths(z)[1]
            y=.5+.04*x[2]+rng.normal(0,.025)
            if world=='load': y+=1.25*r[-1]
            if world=='snapshot': y+=.25*np.linalg.norm(z[-1])
            out.append(dict(session=i,trial=j,x=x,z=z,y=float(np.clip(y,0,2))))
    return out

def export_session(s):
    def one(t):
        x=t['z']
        if x is None:return t
        d,r,v,w=paths(x)
        return dict(t,z=x.tolist(),distance=d.tolist(),residue=r.tolist(),return4=v,return20=w)
    return dict(s,rows=[one(t) for t in s['rows']])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folders',nargs='*',type=Path)
    parser.add_argument('--pulse',action='store_true')
    parser.add_argument('--demo',action='store_true')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    if args.demo:
        require(not args.folders,'demo excludes recorded sessions')
        for name in ['null','snapshot','load']:
            d=evaluate(synthetic(world=name))
            print('SYNTHETIC',name,d['status'])
            print(' '.join(k+' %.5f'%v for k,v in d['all_mae_s'].items()))
        return
    require(len(args.folders) in [1,12] and args.output,'choose one inspection or 12 sessions and --output')
    sessions=[read_session(f,args.pulse) for f in args.folders]
    require(len({s['run'] for s in sessions})==len(sessions),'duplicate session')
    sessions.sort(key=lambda s:s['session'])
    require(all(s['sensor']==sessions[0]['sensor'] for s in sessions),'sensor changed')
    require(all(t['start_ms']-s['start_ms']>=300000 for s,t in zip(sessions,sessions[1:])),
            'overlap or wrong chronological order')
    result={'sessions':[export_session(s) for s in sessions]}
    if len(sessions)==12:
        result['report']=evaluate([dict(r) for s in sessions for r in s['rows']])
    txt=json.dumps(result,allow_nan=False,indent=2,default=lambda x:x.item())
    with args.output.open('x',encoding='utf8') as f:
        f.write(txt+'\n')
    print(result.get('report',{}).get('status','single-session inspection only'))
if __name__=='__main__':
    main()
