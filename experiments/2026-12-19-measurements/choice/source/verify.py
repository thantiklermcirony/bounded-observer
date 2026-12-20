"""Check supplied files and recompute the pilot and Landsat decisions. No network."""
import sys,tempfile,csv
from pathlib import Path
from hashlib import sha256
from subprocess import run
ROOT=Path(__file__).resolve().parent
if not __debug__: raise SystemExit('Run without -O')
def check(manifest,folder):
    for line in manifest.read_text().splitlines():
        h,q=line.split('  ',1)
        item=(folder/q).resolve()
        assert item.is_relative_to(folder.resolve())
        assert sha256(item.read_bytes()).hexdigest()==h,q
def compare(left,right):
    assert left.read_text().splitlines()==right.read_text().splitlines(),(left,right)
def execute(*args):run([sys.executable,*map(str,args)],cwd=ROOT,check=True,capture_output=True)
check(ROOT/'SHA256SUMS.txt',ROOT)
for a,b in [('stamp','frozen'),('transfer-stamp','transfer-plan'),('hard-stamp','hard-plan')]:
    check(ROOT/a/'SHA256SUMS.txt',ROOT/b)
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp)
    execute('frozen/devices.py',d/'cases')
    for p in (d/'cases').glob('*.txt'):compare(p,ROOT/'frozen'/p.name)
    execute('score.py',d/'scores')
    execute('value.py',d/'scores'/'decomposition.csv')
    for p in (ROOT/'evaluated').glob('*.csv'): compare(p,d/'scores'/p.name)
    execute('landsat.py',ROOT/'source'/'landsat.zip',d/'site')
    for p in (ROOT/'satellite').glob('*.csv'):compare(p,d/'site'/p.name)
with (ROOT/'forest'/'areas.csv').open() as f:
    a=list(csv.DictReader(f))
    assert len(a)==4 and sum(int(x['n']) for x in a)==581012
    assert sum(int(x['adaptive'])-int(x['base']) for x in a)==-5757
    assert sum(int(x['adaptive'])-int(x['fixed']) for x in a)==6502
    assert sum(float(x['delta_pp'])>0 for x in a)==3
print('All file hashes, frozen input hashes, device cases, scores, Landsat tables and Covertype totals verified.')
print('Run area_audit.py in a copy for full Covertype re-estimation. Timestamp signatures use separate verification scripts.')
