"""Verify all files in this edition and the new theorem. See Checks.md."""
from pathlib import Path
import hashlib,re,subprocess,sys,os
if not __debug__:raise RuntimeError('Enable assertions.')
root=Path(__file__).resolve().parent
os.chdir(root)
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=Path('SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
for line in manifest:
    h,name=line.split('  ')
    assert digest(root.parent/name)==h,name
print(len(manifest),'source checksums matched',flush=True)
for file in [*root.glob('*.md'),root.parent/'00-OPEN.html']:
    src=re.sub(r'<script>.*?</script>', '',file.read_text(encoding='utf8'),flags=re.S)
    for a,b in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"',src):
        link=a or b
        if not link.startswith(('https://','#')):
            path=file.parent/link.split('#')[0]
            assert path.is_file(),link
            if '#L' in link:
                assert ('def Law ' if link=='InsideKernel/Law.lean#L107' else 'theorem ') in path.read_text(encoding='utf8').splitlines()[int(link.split('#L')[-1])-1],link
for line in Path('base-log.txt').read_text().splitlines():
    _,p,h=line.split()
    assert digest(Path(p))==h,p
for f in ('failure','tests'):
    actual=subprocess.check_output([sys.executable,'-B',f+'.py'],text=True)
    assert actual==Path(f+'.txt').read_text(),f
    print(f,'exact transcript matched',flush=True)
if '--rebuild' in sys.argv:
    subprocess.run([sys.executable,'-B','rebuild.py'],check=True)
elif '--lean' in sys.argv:
    subprocess.run([sys.executable,'-B','rebuild.py','--quick'],check=True)
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Selection-Clock',check=True)
print('Integrated record checks passed.')
