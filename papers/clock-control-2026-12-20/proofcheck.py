"""Use Lean 4.37.0-rc2 with pinned Mathlib and the release InsideKernel build."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os,shutil,subprocess,sys,re,hashlib
here=Path(__file__).resolve().parent
def check():
    lean=shutil.which('lean')
    assert lean, 'Make Lean and Mathlib available first'
    env=os.environ.copy()
    def run(*args):
        x=subprocess.run([lean,*args],cwd=tmp,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf-8')
        if x.returncode: print(x.stdout)
        x.check_returncode()
        return x.stdout.strip()
    with TemporaryDirectory(dir=here) as tmp:
        env['LEAN_PATH']=tmp+os.pathsep+env.get('LEAN_PATH','')
        version=run('--version')
        assert '4.37.0-rc2' in version
        audit=['Local fresh compilation. Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e',version]
        rel=Path('FromInside/FromTheLaw.lean')
        source=here.parent/'from-inside-2026-12-17'/'formal'/rel
        data=source.read_bytes().replace(b'\r\n',b'\n')
        digest=hashlib.sha256(data).hexdigest()
        assert digest=='42a7425487f4c9df83cfa8063812dccea97735af189785277126589d6fc7d0b2'
        target=Path(tmp)/rel
        target.parent.mkdir()
        target.write_bytes(data)
        run('-j2','-o',str(rel.with_suffix('.olean')),str(rel))
        audit.append('Dependency built here, FromInside/FromTheLaw.lean LF SHA256 '+digest)
        total=0
        for name in [p.stem for p in sorted(here.glob('*.lean'))]:
            src=here/(name+'.lean')
            text=src.read_text(encoding='utf8')
            raw=src.read_bytes()
            assert not re.search(r'\b(sorry|admit|axiom|unsafe)\b',text)
            names=re.findall(r'^theorem\s+(\w+)',text,re.M)
            space,=re.findall(r'^namespace\s+(\w+)',text,re.M)
            (Path(tmp)/src.name).write_bytes(raw)
            log=run('-DwarningAsError=true','-o',name+'.olean',src.name)
            q=Path(tmp)/'AuditLocal.lean'
            q.write_text('import '+name+'\n'+''.join('#print axioms '+space+'.'+x+'\n' for x in names),encoding='utf8')
            msg=run('-DwarningAsError=true',q.name)
            # A long declaration name can make Lean wrap the axiom list.
            msg=re.sub(r',\r?\n[ \t]+',', ',msg)
            assert [row.split("'")[1] for row in msg.splitlines()]==[space+'.'+x for x in names]
            assert len(msg.splitlines())==len(names),msg
            for line in msg.splitlines():
                vals=re.search(r'axioms: \[([^\]]+)\]',line)
                assert (vals and set(vals[1].split(', '))<={'propext','Classical.choice','Quot.sound'}) or 'does not depend on any axioms' in line,line
            audit+=['',src.name+'   SHA256 '+hashlib.sha256(raw).hexdigest(),str(len(names))+' named theorems, compiler exit 0',msg]
            total+=len(names)
            print(src.name,len(names),'passed',flush=True)
        audit+=['','Total named theorems checked = '+str(total)]
        log='\n'.join(audit)+'\n'
        if '--record' in sys.argv:(here/'Proof-audit.txt').write_bytes(log.encode('utf-8'))
        else:print('Passed',total,'named theorems.')
if __name__=='__main__':check()
