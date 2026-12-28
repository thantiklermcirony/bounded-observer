"""R349 supplement. Preserve the linked main study as a sibling folder."""
from pathlib import Path
import argparse,sys,hashlib,re,subprocess as sp
root=Path(__file__).resolve().parent
main=root.parent/'Inside-R349'
if not __debug__: raise RuntimeError("Enable assertions.")
parser=argparse.ArgumentParser()
parser.add_argument('--lean',action='store_true')
args=parser.parse_args()

def read(p):return (root/p).read_text(encoding='utf8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(main/'SHA256SUMS.txt')=='9b148ff525f48cf5628e26d31dbec75890590f37585ab36abdb50232a68697b1'
for folder in (main,root):
    assert read(folder/'SHA256SUMS.txt')==''.join(sha(f)+'  '+f.name+'\n' for f in sorted(
        (q for q in folder.iterdir() if q.is_file() and q.name!='SHA256SUMS.txt'),key=lambda q:q.name))
for path in root.glob('*.md'):
    for url in re.findall(r'\]\(([^ )]+)\)',read(path)):
        if not url.startswith(('https:', '#')):
            q=(root/url.split('#')[0]).resolve()
            assert q.is_file() and q.parent in (main,root),url
print("Both study folders match their manifests. Supplement links checked.")
def replay(cmd,log,folder):
    x=sp.run(cmd,capture_output=True,encoding='utf8',cwd=folder)
    if x.returncode:raise RuntimeError(x.stdout+x.stderr)
    assert x.stdout.strip()==read(log).strip(),log
    print(log,'matched')
for name in ('tally','answer','arithmetic'):
    replay([sys.executable,'-B',name+'.py'],name+'.txt',root)
for name,n in [('Mix',6),('Answer',6),('Congruence',5)]:
    s=read(name+'.lean')
    assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',s)
    theorems=[name+'349.'+v for v in re.findall(r'(?m)^theorem (\w+)',s)]
    assert theorems==re.findall(r'(?m)^#print axioms (\S+)',s)
    log=name+'-log.txt'
    lines=read(log).strip().splitlines()
    assert len(lines)==n==len(theorems)
    for th,line in zip(theorems,lines):
        assert line.startswith("'"+th+"' depends on axioms: [")
        assert set(line.split('[')[1].rstrip(']').split(', '))<={'propext','Classical.choice','Quot.sound'}
    if args.lean:replay(['lean','-j3','-DwarningAsError=true',str(root/(name+'.lean'))],log,None)
print('17 supporting statements audited. R349 supplement complete.')
