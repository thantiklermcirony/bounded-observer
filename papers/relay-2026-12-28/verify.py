"""Offline R252–R308 verification. Python 3.12 and standard library."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import subprocess,sys,re

if not __debug__:
    raise RuntimeError("Assertions are required.")
root=Path(__file__).resolve().parent
manifest='COLLECTION-SHA256SUMS.txt'
files={p.relative_to(root).as_posix() for p in root.rglob('*')
       if p.is_file() and '__pycache__' not in p.parts}
def text(path):return (root/path).read_text(encoding='utf8')
def sha(path):return sha256((root/path).read_bytes()).hexdigest()
def check():
    seen=set()
    for row in text(manifest).splitlines():
        expected,path=row.split('  ',1)
        assert path in files and path not in seen and path!=manifest,path
        assert root in (root/path).resolve().parents and sha(path)==expected,path
        seen.add(path)
    assert files==seen|{manifest},'Unexpected file or missing member'
    for g in root.glob('*.md'):
        for url in re.findall(r'\]\(([^ )]+)\)',text(g)):
            if not url.startswith(('https://','#')):
                assert url.split('#')[0] in files,(g.name,url)
    ledger=text('R252-R308-checks.txt').splitlines()
    totals=[0,0,0,0,0]
    for n in range(252,309):
        r=f'R{n}'
        prefix='Inside-'+r+'/'
        archive=f'Bounded-Observer-{r}.zip'
        names={p for p in files if p.startswith(prefix)}
        assert {prefix+f for f in ('README.md','Checks.md','index.html','Record.lean','verify.py')}<=names,r
        assert r+'.md' in files and f'({r}.md)' in text('README.md'),r
        with ZipFile(root/archive) as z:
            assert len(names)==len(z.namelist()) and names==set(z.namelist()),archive
            for p in names:assert z.read(p)==(root/p).read_bytes(),p
        log=text(r+'-checks.txt').splitlines()
        assert log[0]==text(archive+'.sha256').strip()==sha(archive)+'  '+archive
        assert log[-1]==r+' replay complete.' and 'Local links match.' in log,r
        lean={p for p in names if p.endswith('-log.txt')}
        reports=sum(len(text(p).splitlines()) for p in lean)
        primary=len(text(prefix+'Record-log.txt').splitlines())
        assert log[1].startswith(f'{len(names)-1} files matched. {reports} saved dependency reports'),r
        assert all(p[len(prefix):]+' matched.' in log for p in lean),r
        assert [r,str(primary),str(len(names)),sha(archive)] in [row.split() for row in ledger],r
        matched=[line[:-len(' matched.')] for line in log if line.endswith('.txt matched.')]
        assert all(prefix+p in names for p in matched),r
        for w in (320,390,800,1280):
            assert any(s.startswith(f'Browser {w} px.') and s.endswith('passed.') for s in log),r
        stats=len(names),primary,reports,len([p for p in names if p.endswith('.py')])-1,len(matched)-len(lean)
        totals=[a+b for a,b in zip(totals,stats)]
    assert tuple(totals)==(1651,1629,1715,467,435),totals
    for n in range(252,309):
        print(f'R{n} portable check',flush=True)
        subprocess.run([sys.executable,'-B','-X','utf8','verify.py','--portable'],
                       cwd=root/f'Inside-R{n}',check=True)
    print(f'R252-R308 passed. {len(seen)} files hashed. {totals[0]} study files matched.')
    print('1629 primary Lean reports, 435 numerical log comparisons and 57 portable checks.')
    print('Recalculation, browser tests and Lean compilation are separate.')

if __name__=='__main__':check()
