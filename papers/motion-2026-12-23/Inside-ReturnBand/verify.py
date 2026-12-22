"""Run in a clean extracted Inside-ReturnBand directory. No downloads or installation."""
import argparse,hashlib,os,re,subprocess,sys
from pathlib import Path

def main():
    if not __debug__:raise RuntimeError("Please enable assertions")
    p=argparse.ArgumentParser()
    mode=p.add_mutually_exclusive_group()
    mode.add_argument('--lean',action='store_true')
    mode.add_argument('--portable',action='store_true')
    a=p.parse_args()
    root=Path(__file__).resolve().parent
    os.chdir(root)
    files={x.name for x in root.iterdir() if x.is_file() and x.name!='SHA256SUMS.txt'}
    rows=(root/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
    assert len(rows)==len(files)
    assert set(rows)=={hashlib.sha256(Path(f).read_bytes()).hexdigest()+'  '+f for f in files}
    for name in ('README.md','Checks.md','index.html'):
        for link in re.findall(r'(?:\]\(|href=")([^")]+)',Path(name).read_text(encoding='utf8')):
            assert link.startswith('https://') or link.split('#')[0] in files,link
    reports={}
    for name,prefix,count in [('CommonMoments','ReturnBand',8),('SplitPath','SplitPath',7),
                              ('ReturnTest','ReturnTest',5),('Menu','Menu',5),('Swap','Swap',4)]:
        src=Path(name+'.lean').read_text(encoding='utf8')
        assert not re.search(r'\b(?:sorry|axiom|admit|native_decide)\b',src)
        thms=[prefix+'.'+s for s in re.findall(r'^theorem (\w+)',src,re.M)]
        assert thms==re.findall(r'^#print axioms (.+)$',src,re.M)
        audit=Path(name+'-log.txt').read_text(encoding='ascii').splitlines()
        assert len(thms)==len(audit)==count
        for t,line in zip(thms,audit):
            assert line in [f"'{t}' depends on axioms: [propext, Classical.choice, Quot.sound]",
                            f"'{t}' depends on axioms: [propext]"]
        reports[name]=audit
    print(len(files),'files, guide links and 29 saved compiler reports checked.',flush=True)
    from dual import polys
    from fractions import Fraction
    from bands import best
    import json
    paper=Path('Paper.tex').read_text(encoding='utf8')
    assert len(re.findall(r'^\\hd\{',paper,re.M))==28
    for i,(p,t) in enumerate(zip(polys()[:3],(1176,2940,5880))):
        match=next(l for l in paper.splitlines() if l.startswith('$%d p_%d$'%(t,i)))
        assert [int(x) for x in re.findall(r'-?\d+',match.split('&',1)[1])]==[t*x for x in p]
    html=Path('index.html').read_text(encoding='utf8')
    weights=json.loads(re.search(r'weights=(\[\[.+?\]\])',html).group(1))
    phases=[Fraction(x,7) for x in (0,1,3)]
    _,rows=best(phases,5)
    for t,w in zip(phases,weights):
        assert [686*j for j in rows[t].values()]==w
        assert ','.join(map(str,w)) in paper.replace(r'\ ','')
    print('Typeset dual coefficients and interactive weights checked.',flush=True)
    if a.portable:return
    env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='2',OMP_NUM_THREADS='2')
    for job in ('bands','independent','dual','apparatus','blind','price','program','multiplicity','grid','exchangeable'):
        answer=subprocess.check_output([sys.executable,'-B',job+'.py'],env=env,text=True)
        assert answer.splitlines()==Path(job+'.txt').read_text(encoding='utf8').splitlines(),job
        print(job,'matched.',flush=True)
    if a.lean:
        for name,audit in reports.items():
            answer=subprocess.check_output(['lean','-j3','-DwarningAsError=true',name+'.lean'],env=env,text=True)
            assert answer.splitlines()==audit
            print(name,'recompiled with matching reports.',flush=True)
    else:print('Use --lean for a new kernel replay.')

if __name__=='__main__':main()
