"""Optional independent-kernel replay for the 14 frozen questions.
Run through verify.py --lean ... --compare in a trusted copy of this project.
"""
from pathlib import Path
import json
import subprocess
import os
import sys

root=Path(__file__).resolve().parent

def compare(path, work, env):
    config=json.loads((root/'comparator.json').read_text('utf8'))
    names=config['theorem_names']
    assert len(set(names))==len(names)==14
    qs=(root/'Questions.in').read_text('utf8')
    assert qs.count('@PROOF@')==14 and qs.count('(h : EncodableScores F) : Reach F ↔ Small F')==1
    # The question file deliberately contains targets only. It is never
    # imported in the solution and does not supply any proof to it.
    qs=qs.replace('@PROOF@','sorry')
    wrong='(h : EncodableScores F) : Reach F ↔ ¬ Small F'.join(qs.rsplit('(h : EncodableScores F) : Reach F ↔ Small F',1))
    ans='import Archive\n'
    ans+='\n'.join('#print axioms '+name for name in names)+'\n'
    full=dict(os.environ,PYTHONUTF8='1',**env)
    binpath=Path(subprocess.check_output(['lean','--print-prefix'],cwd=path,encoding='utf8').strip())/'bin'
    def executable(name):
        return str(binpath/(name+('.exe' if os.name=='nt' else '')))
    def run(args,stream=subprocess.PIPE):
        return subprocess.run(args,stdout=stream,stderr=subprocess.PIPE,env=full,cwd=path)
    def export(m,s,only_module=False):
        src=work/(m+'.lean')
        src.write_text(s,encoding='utf8',newline='\n')
        args=[executable('lean'),'-j4','-R',str(work),'-o',str(src.with_suffix('.olean')),str(src)]
        res=run(args)
        if res.returncode or res.stderr:
            raise RuntimeError((res.stdout+res.stderr).decode('utf8','replace')[-1500:])
        if only_module:
            return
        if m=='Answers':
            lines=res.stdout.decode().splitlines()
            reports = {l.split("'")[1]:l for mod in ('Archive',)
                       for l in (root/(mod+'-log.txt')).read_text('utf8').splitlines()}
            expected = [reports[n] for n in names]
            assert lines==expected,lines
        out=work/(m+'.ndjson')
        with out.open('wb') as stream:
            r=run([executable('leanexport'),m,'--',*names],stream)
        if r.returncode or r.stderr or out.stat().st_size<1000:
            raise RuntimeError(r.stderr.decode('utf8','replace')[-800:])
        return str(out)
    header=""
    chunks=qs.split("\n\n-- NEXT MODULE\n\n")
    assert len(chunks)==1
    from concurrent.futures import ThreadPoolExecutor
    def target(item):
        k,body=item
        export("Target"+str(k),header+body,True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(target,enumerate(chunks)))
    imports="".join("import Target"+str(k)+"\n" for k in range(1))
    question=export('Questions',imports)
    answer=export('Answers',ans)
    changed=wrong.split("\n\n-- NEXT MODULE\n\n")
    assert [j for j in range(1) if changed[j]!=chunks[j]]==[0]
    export("AltArchive",header+changed[0],True)
    control=export('Control',imports.replace("import Target0","import AltArchive"))
    for tool,q in [('con-leche',question),('con-ron',question),('con-leche',control),('con-ron',control)]:
        result=run([executable(tool),'--verified','--jobs=4','--compare',q,answer])
        log=(result.stdout+result.stderr).decode('utf8','replace')
        if q==control:
            assert result.returncode==1 and 'Inside550.message_criterion has another type' in log,log[-1600:]
            print('Negative control detected by',tool)
        else:
            assert result.returncode==0 and all('theorem '+n+' justified by the solution' in log for n in names),log[-1500:]
            print(tool,'accepted all 14 targets.')
