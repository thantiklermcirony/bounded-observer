"""Offline verification of the R327–R333 release. Python 3.12, standard library."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import re,sys,subprocess
if not __debug__:raise RuntimeError("Run with assertions enabled.")
root=Path(__file__).resolve().parent
def read(p):return (root/p).read_text(encoding="utf8")
def digest(p):return sha256((root/p).read_bytes()).hexdigest()
index='COLLECTION-SHA256SUMS.txt'
files=sorted(p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!=index)
assert read(index)==''.join(f'{digest(p)}  {p}\n' for p in files)
for guide in root.glob('*.md'):
    for url in re.findall(r'\]\(([^ )]+)\)',read(guide)):
        if not url.startswith(('https:','#')):assert url.split('#')[0] in files+[index],(guide.name,url)
t=[0,0,0]
for n in range(327,334):
    r=f'R{n}'
    folder='Inside-'+r
    name=f'Bounded-Observer-{r}.zip'
    receipt=read(r+'-checks.txt')
    signature=digest(name)+'  '+name
    assert signature==read(name+'.sha256').strip() and signature in receipt
    assert r+' replay complete' in receipt and f'({r}.md)' in read('README.md')
    names={p for p in files if p.startswith(folder+'/')}
    with ZipFile(root/name) as z:
        assert len(names)==len(z.namelist()) and names==set(z.namelist())
        assert all(z.read(p)==(root/p).read_bytes() for p in names)
    originals={p for p in names if not p.startswith("Inside-R332/R331/")}
    sub=[len(names),sum(p.endswith('.lean') for p in originals),sum(len(read(p).splitlines()) for p in originals if p.endswith('-log.txt'))]
    assert ' '.join([r,*map(str,sub),digest(name)]) in read('R327-R333-checks.txt').splitlines()
    t=[x+y for x,y in zip(t,sub)]
    subprocess.run([sys.executable,'-B','-X','utf8','verify.py','--portable'],cwd=root/folder,check=True)
copy=root/"Inside-R332/R331"
master=root/"Inside-R331"
for p in master.rglob("*"):
    if p.is_file():assert (copy/p.relative_to(master)).read_bytes()==p.read_bytes()
assert t==[228,20,280],t
print(len(files),"files hashed. Study files, Lean files, saved statements:",t)
print("7 portable checks complete. Numerical, browser and Lean replays are separate.")
