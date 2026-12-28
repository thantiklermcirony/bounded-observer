"""Replay R362 from the research archive. Run with assertions enabled."""
import argparse
from pathlib import Path
import tempfile
import re
import sys
import subprocess as sp
import os
from hashlib import sha256


def read(p):
    return p.read_text(encoding='utf8')


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def run(cmd, report, folder, env):
    r=sp.run(cmd,cwd=folder,env=env,capture_output=True,encoding='utf8')
    if r.returncode or r.stdout.strip()!=read(report).strip() or r.stderr.strip():
        raise RuntimeError(str(report.name)+' replay mismatch\n'+r.stdout[:2200]+r.stderr[-1200:])
    print(report.name,'reproduced',flush=True)


def main():
    if not __debug__:
        raise RuntimeError('Assertions required.')
    a=argparse.ArgumentParser()
    a.add_argument('--lean',type=Path,help='path of Lake project with pinned Mathlib')
    a.add_argument('--browser',type=Path,help='Chromium browser binary')
    a.add_argument('--browser-python',default=sys.executable)
    args=a.parse_args()
    root=Path(__file__).resolve().parent
    prev=root.parent/'Draft-R361'
    hashes={}
    for d in (prev,root):
        for row in read(d/'SHA256SUMS.txt').splitlines():
            h,key=row.split('  ',1)
            assert Path(key).name==key and (d/key) not in hashes
            assert digest(d/key)==h,key
            hashes[d/key]=h
    for p in root.iterdir():
        if p.is_file() and p.name!='SHA256SUMS.txt':
            assert p in hashes,p
    print("R361 and R362 manifests verified.",flush=True)
    for p in root.glob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',read(p)):
            if not link.startswith('https://'):
                assert (root/link.split('#')[0]).is_file(),(p,link)
    for link in re.findall(r'href="([^"]+)"',read(root/'index.html')):
        assert (root/link).is_file(),link
    env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
    for path in sorted(root.glob('*.py')):
        if path.name in ('verify.py','check_view.py'):
            continue
        run([sys.executable,'-B',path.name],path.with_suffix('.txt'),root,env)
    if args.browser:
        env['BROWSER_PATH']=str(args.browser.resolve())
        env.pop('SAVE_SHOTS',None)
        run([args.browser_python,'-B','check_view.py'],root/'check_view.txt',root,env)
    else:
        print('Browser replay skipped.')
    order=[(prev,x) for x in ('Path','Reserve','Trial')]
    order.extend((root,x) for x in ('Access','Envelope','Four','Plan'))
    assert {d/(m+'.lean') for d,m in order if d==root}==set(root.glob('*.lean'))
    counts=[]
    with tempfile.TemporaryDirectory() as tmp:
        env['LEAN_PATH']=tmp+os.pathsep+env.get('LEAN_PATH','')
        for d,m in order:
            p=d/(m+'.lean')
            report=d/(m+'-log.txt')
            source=read(p)
            assert not re.search(r'\b(sorry|admit|axiom|unsafe|sorryAx)\b',source)
            records=read(report).strip().splitlines()
            names=re.findall(r'^theorem (\w+)',source,re.M)
            assert len(records)==len(names)
            for name,line in zip(names,records):
                assert line.startswith("'"+m+('362' if d==root else '361')+'.'+name+"' ")
                if line.endswith('does not depend on any axioms'):
                    continue
                deps=re.search(r'depends on axioms: \[(.*?)\]$',line)
                assert deps and set(deps.group(1).split(', '))<={'propext','Classical.choice','Quot.sound'}
            if d==root:
                counts.append(len(records))
            if args.lean:
                run(['lake','env','lean','-j3','-DwarningAsError=true','-R',str(d),
                     '-o',str(Path(tmp)/(m+'.olean')),str(p)],report,args.lean.resolve(),env)
    assert counts==[4,8,6,14],counts
    print('Lean reports checked for',sum(counts),'R362 statements.',
          'Rebuilt with dependencies.' if args.lean else 'Rebuild skipped.')


if __name__=='__main__':
    main()
