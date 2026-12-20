"""Offline checks for the 18 December experimental supplement."""
import argparse
import csv
import hashlib
import math
import os
from pathlib import Path
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / 'MANIFEST.sha256'


def require(flag, message):
    if not flag:
        raise ValueError(message)


def inventory():
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(ROOT.rglob('*')) if p.is_file() and p != MANIFEST
            and '__pycache__' not in p.parts and p.name != '.DS_Store'}


def verify():
    items = inventory()
    expected = {}
    for line in MANIFEST.read_text(encoding='utf-8').splitlines():
        digest, path = line.split('  ', 1)
        require(path not in expected, path)
        expected[path] = digest
    require(items == expected, sorted(set(items.items()) ^ set(expected.items()))[:5])
    links = 0
    for name in items:
        f = ROOT / name
        if f.suffix == '.md':
            for url in re.findall(r'\]\(([^)\s]+)\)', f.read_text(encoding='utf-8')):
                if url.startswith(('https:', 'http:', '#', 'mailto:')):
                    continue
                target = (f.parent / url.split('#')[0]).resolve()
                require(target.is_relative_to(ROOT.parents[1]) and target.exists(), (name, url))
                links += 1
        elif f.suffix == '.zip':
            with zipfile.ZipFile(f) as z:
                require(z.testzip() is None, f)
                require(all(not n.startswith(('/', '\\')) and '..' not in Path(n).parts
                            for n in z.namelist()), name)
    kit = ROOT / 'one-bit'
    with zipfile.ZipFile(kit/'One-bit-timestamp-receipt.zip') as receipt:
        signed = receipt.read('SHA256SUMS.txt')
        require(hashlib.sha256(signed).hexdigest() ==
                '44ae9b0718519f96b4ad4dcbaedeab1f80ce98bdc92728907a5672dbb26ad023',
                'unexpected timestamp manifest')
        lines = signed.decode().splitlines()
        require(len(lines) == 3, 'expected three timestamped files')
        for line in lines:
            digest, filename = line.split()
            require(hashlib.sha256((kit / filename).read_bytes()).hexdigest() == digest, filename)
    print('Three controller files match the original timestamp manifest.')
    print(f'{len(items)} release files verified, {links} local document links checked.')


def rows(name):
    with (ROOT / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def numbers():
    a = (2 - math.sqrt(2)) / 4
    p = [.25, .5, 1, .75, a, .5, .25, .75, 1, a, 1, .75, .25, .5, 1-a, .75, 1, .5, .25, 1-a]
    by_bit = [statistics.mean(x for x in p if (x > .5) == h) for h in [False, True]]
    fraction = statistics.pvariance(by_bit) / statistics.pvariance(p)
    require(math.isclose(fraction, .8142696805273547), fraction)
    jobs = rows('wcheck/main/geometry_jobs.csv')
    y, prev, nxt = [[float(r[k]) for r in jobs] for k in ('actual','schedule','following')]
    require(len(jobs) == 22 and sum(x*t > 0 for x,t in zip(prev,y)) == 19, 'signs')
    require(all((prev[i]-prev[i+1])*(y[i]-y[i+1]) > 0 for i in range(0,22,2)), 'pairs')
    require(abs(statistics.correlation(prev, y) - .948416) < 1e-6, 'previous')
    require(abs(statistics.correlation(nxt, y) - .035179) < 1e-6, 'next')
    cases = rows('wcheck/main/all_qubits.csv')
    require(len(cases) == 41 and sum(float(r['drop_abs']) > 0 for r in cases) == 17, 'pooling')
    q = next(r for r in cases if r['collection']=='Mar' and r['qubit']=='81')
    require(round(100*(1-abs(float(q['balanced'])/float(q['raw']))),2)==72.13, q)
    scores = [r for r in rows('biofinal/channels/transfer.csv') if r['case']=='protocol']
    cells = {r['cell'] for r in scores}
    means = [statistics.mean(statistics.mean(float(r[k]) for r in scores if r['cell']==c)
                             for c in cells) for k in ['pair','last']]
    require(len(cells)==9 and [round(x,3) for x in means]==[16.058,12.143],means)
    print('Plot, sign, grouping, Brier fraction and failed channel comparison checked.')


def replay():
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',
               MKL_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1')
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)/'study'
        shutil.copytree(ROOT, tmp)
        def run(folder, script, node=False):
            print('Checking', folder, script, flush=True)
            cmd = ['node'] if node else [sys.executable,'-B']
            result = subprocess.run(cmd+[script], cwd=tmp/folder, env=env,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if result.returncode:
                raise RuntimeError(result.stdout.decode('utf-8','replace')[-2400:])
        run('morning','check_context.py')
        run('morning/Observer-Lab','run_checks.py')
        run('ai-essay','verify.py')
        run('circuits', 'run_all.py')
        run('wcheck', 'reproduce.py')
        run('biofinal', 'replay.py')
        run('biology/tools','check_conjectures.py')
        for sub,script in [('catcher','check_records.py'),('ledger-test','verify.py'),
                           ('observer-claim','check.py')]:
            run('studies/'+sub,script)
        run('studies/two-views','check.mjs',True)
    print('All requested offline replay steps passed.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay',action='store_true')
    args = parser.parse_args()
    verify()
    numbers()
    if args.replay:
        replay()
