"""Run bounded, offline analyses in a temporary copy. Optional input folders are local only."""
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
if not __debug__:raise RuntimeError('Python assertions must be enabled')
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',MPLBACKEND='Agg')
import pandas as pd
import numpy as np
base=Path(__file__).resolve().parent
def quick():
    def load(name):return pd.read_csv(base/name)
    df=load('channels/nested.csv')
    assert len(df)==123
    for study,n,means,wins in [('Clerx',9,[15.913,9.784,9.831],9),('Kemp',5,[14.105,5.746,8.862],4)]:
        z=df[df.archive==study].pivot_table(index='cell',columns='bins',values='test_mae')
        assert len(z)==n and (z[2]<z[1]).sum()==wins
        np.testing.assert_allclose(z.mean().values,means,atol=.0006)
        print(study,'average absolute error in pA',z.mean().round(4).to_dict(),'gain',round(100*(1-z[2].mean()/z[1].mean()),3),'%')
    s=load('channels/scores.csv').query('first_ms==10 and protocol==0')
    assert len(s)==9 and s.n.sum()==327 and s.joint_pA.median()==110.0125 and (s.penalty_pA>0).sum()==5
    z=load('channels/cross_summary.csv').set_index('archive')
    assert z.at['UHN','beats_last']==88 and z.at['UHN','beats_ten']==14
    assert z.at['UHN_refit','last']<z.at['UHN_refit','pair']
    t=load('voltage/summary.csv').query("setting=='main' and source=='all'").iloc[0]
    assert t.n==91 and t.six_wins==5 and t.mae<t.naive_mae
    t=load('eye/results/summary.csv').query("variant=='main'")
    assert t.complete.sum()==20 and t.six_strict.sum()==1
    for e,ok in [('100',False),('320/3',True)]:
        res=subprocess.check_output([sys.executable,'-B','check.py','results/example.csv',e],cwd=base/'eye')
        assert json.loads(res)['feasible']==ok
    t=load('pupil/scores.csv').query('p==0.5 and mark==0.5').pivot(index='final',columns='predictor',values='mae')
    assert len(t)==2 and (t.linear>t.linear_flat).all() and t.loc[1,'linear']>t.loc[1,'zero']
    t=load('walking/comparisons.csv').iloc[:4:2]
    np.testing.assert_allclose((1-t.errors_new/t.errors_ref)*100,t.gain_pct)
    assert t.iloc[0].low<0<t.iloc[0].high and t.iloc[1].high<0
    t=load('plants/thresholds.csv');assert len(t)==12 and (t.max_error==.25).sum()==9
    t=load('field/scores.csv').query("group=='continuing' and subset=='all' and rule=='candidate'").iloc[0]
    assert t.pairs==140 and t.gap_gain<0<t.gain<1
    p=load('population/scores.csv').query("method=='stage'").set_index('dataset')
    for k in ['individual_pct','cohort_pct']:assert p.at['Portal',k]<0<p.at['Luquillo',k]
    print('Headline, arithmetic and exact timing checks passed.')
def replay(path,extras):
    def run(folder,script,*args):
        cmd=[sys.executable,'-B',script+'.py',*map(str,args)]
        print(folder,script,flush=True)
        p=subprocess.run(cmd,cwd=path/folder,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        if p.returncode:
            print(p.stdout[-4000:])
            p.check_returncode()
        return p.stdout
    def check(folder,names):
        for name in names.split():
            f=Path(folder)/(name+'.csv')
            pd.testing.assert_frame_equal(pd.read_csv(path/f),pd.read_csv(base/f),check_dtype=False,rtol=1e-8,atol=1e-8)
    for name in ('align','check_alignment','forecast','transfer','controls','nested','rescore','matched'):
        run('channels',name)
    check('channels','scores nested matched')
    for name in ('check_rates','supplement','xu_error','xu_variation'):run('plants',name)
    check('plants','thresholds anova_scale anova_terms policy_summary replicate_sensitivity curvature')
    for name in ('measure','check','verify_tuning'):run('population',name)
    check('population','scores signs sensitivity')
    if extras.field:
        for f in ['01-WH7618.zip','01-HB-YieldsJune2017.csv','broadbalk.wheat.txt']:
            shutil.copyfile(extras.field/f,path/'field'/f)
        run('field','rebuild')
        check('field','scores broadbalk_results hoosfield_results cancellation')
    if extras.nwb:
        run('voltage','extract',extras.nwb)
        for s in ['clock_audit','stress','shape']:run('voltage',s)
        run('voltage','verify',extras.nwb)
        check('voltage','summary')
        run('channels','extra_extract',extras.nwb)
        for s in ['external_test','rivals','extra_score','compression','cross_summary']:run('channels',s)
        run('channels','independent',extras.nwb)
        check('channels','cross_summary coefficients')
    if extras.walk:
        for r in pd.read_csv(path/'walking'/'sources.csv').itertuples():
            assert hashlib.sha256((extras.walk/r.source).read_bytes()).hexdigest()==r.sha256
        run('walking','prepare',extras.walk)
        for s in ['study','extras','verify']:run('walking',s)
        check('walking','comparisons extra_comparisons')
    if extras.mat or extras.transitions:
        raw=path/'eye'/'raw';raw.mkdir(exist_ok=True)
        if extras.mat:
            shutil.copyfile(extras.mat,raw/'DataTable.mat')
            run('eye','extract')
        else:shutil.copyfile(extras.transitions,raw/'transitions.npz')
        for s in ['analyse','day','offline']:run('eye',s)
        run('pupil','prepare',raw/'transitions.npz')
        run('pupil','compare')
        check('eye/results','summary example')
        check('pupil','scores')
    print('Selected replays passed. The original files were not changed.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--quick',action='store_true',help='Only check saved tables and the timing example')
    for k in ['nwb','field','walk','mat','transitions']:p.add_argument('--'+k,type=lambda t:Path(t).resolve())
    args=p.parse_args()
    quick()
    if not args.quick:
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)/'test'
            shutil.copytree(base,root,ignore=shutil.ignore_patterns('raw','__pycache__','*.npz','*.nwb'))
            replay(root,args)
