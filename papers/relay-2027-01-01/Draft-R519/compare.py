"""Optional independent-kernel replay for the 60 frozen questions.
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
    assert len(set(names))==len(names)==60
    qs=(root/'Questions.in').read_text('utf8')
    assert qs.count('@PROOF@')==60 and qs.count('u = 2/5 ∧ v = 1/5')==1
    # The question file deliberately contains targets only. It is never
    # imported in the solution and does not supply any proof to it.
    qs=qs.replace('@PROOF@','sorry')
    wrong='u = 3/5 ∧ v = 1/5'.join(qs.rsplit('u = 2/5 ∧ v = 1/5',1))
    ans='import Glue\nimport Gap\nimport Split\nimport Cycle\nimport Sharp\nimport Readings\nimport Transport\n'
    ans+='\n'.join('#print axioms '+name for name in names)+'\n'
    full=dict(os.environ,PYTHONUTF8='1',**env)
    binpath=Path(subprocess.check_output(['lean','--print-prefix'],cwd=path,encoding='utf8').strip())/'bin'
    def executable(name):
        return str(binpath/(name+('.exe' if os.name=='nt' else '')))
    def run(args,stream=subprocess.PIPE):
        return subprocess.run(args,stdout=stream,stderr=subprocess.PIPE,env=full,cwd=path)
    def export(m,s):
        src=work/(m+'.lean')
        src.write_text(s,encoding='utf8',newline='\n')
        args=[executable('lean'),'-j4','-R',str(work),'-o',str(src.with_suffix('.olean')),str(src)]
        res=run(args)
        if res.returncode or res.stderr:
            raise RuntimeError((res.stdout+res.stderr).decode('utf8','replace')[-1500:])
        if m=='Answers':
            lines=res.stdout.decode().splitlines()
            reports = {l.split("'")[1]:l for mod in ('Glue', 'Gap', 'Split', 'Cycle', 'Sharp', 'Readings', 'Transport')
                       for l in (root/(mod+'-log.txt')).read_text('utf8').splitlines()}
            expected = [reports[n] for n in names]
            assert lines==expected,lines
        out=work/(m+'.ndjson')
        with out.open('wb') as stream:
            r=run([executable('leanexport'),m,'--',*names],stream)
        if r.returncode or r.stderr or out.stat().st_size<1000:
            raise RuntimeError(r.stderr.decode('utf8','replace')[-800:])
        return str(out)
    question=export('Questions',qs)
    answer=export('Answers',ans)
    control=export('Control',wrong)
    for tool,q in [('con-leche',question),('con-ron',question),('con-leche',control)]:
        result=run([executable(tool),'--verified','--jobs=4','--compare',q,answer])
        log=(result.stdout+result.stderr).decode('utf8','replace')
        if q==control:
            assert result.returncode==1 and 'Inside519.Cycle.forceScores has another type' in log,log[-1600:]
            print('Negative control detected by',tool)
        else:
            assert result.returncode==0 and all('theorem '+n+' justified by the solution' in log for n in names),log[-1500:]
            print(tool,'accepted all 60 targets.')
