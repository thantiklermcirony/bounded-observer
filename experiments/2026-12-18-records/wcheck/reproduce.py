"""Recompute the order audit offline. Never write over archived tables."""
import argparse
import csv
from hashlib import sha256
from math import isclose
import os
from pathlib import Path
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic


HERE = Path(__file__).resolve().parent
INPUTS = {
    'circuits/inputs/runs_in_order.json':
        'ae62ed735922d81acc3f98008bf9ae0acdbad282c03d255ee7cdaadfa9e785e5',
    'circuits/inputs/blind_runs.json':
        'e062af3aae19d5bc0fb05c9c20ae8f18880ff83659ec81bbd1e0222da53f0fe2',
    'wcheck/sources/published_tables.json':
        'a2e83a890aba11b9f8a7b3a73443be74e62455035f49a84da61855e0d79becd3',
}
CORE = [
    'sources/trace', 'main/balance', 'main/geometry', 'crosscheck/inspect81',
    'design/make_lists', 'design/verify_design',
]
EXTENDED = [
    'main/statistics81', 'precision/precision', 'precision/extensions',
    'transfer/transfer', 'transfer/check', 'transfer/orientation',
    'chance/study', 'chance/fixed', 'chance/check',
]


def compare(expected, actual):
    """Require identical shape, text and integers. Allow small floating error."""
    count = 0
    with expected.open(encoding='utf-8', newline='') as a, actual.open(
            encoding='utf-8', newline='') as b:
        for i, (left, right) in enumerate(zip(csv.reader(a), csv.reader(b), strict=True), 1):
            for j, (x, y) in enumerate(zip(left, right, strict=True), 1):
                count += 1
                if x == y:
                    continue
                if i > 1 and not (x.lstrip('-').isdigit() and y.lstrip('-').isdigit()):
                    try:
                        if isclose(float(x), float(y), rel_tol=1e-9, abs_tol=1e-8):
                            continue
                    except ValueError:
                        pass
                raise ValueError(f'{expected.relative_to(HERE)} row {i} field {j} '
                                 f'expected {x!r}, got {y!r}')
    if not count:
        raise ValueError(f'Empty reference table {expected.name}')
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true',
                        help='only source, reweighting, geometry, bin and design checks')
    parser.add_argument('--verbose', action='store_true', help='show output of each script')
    args = parser.parse_args()
    start = monotonic()
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
               MKL_NUM_THREADS='1', PYTHONUTF8='1')
    # Script-level scientific checks rely on assertions.
    env.pop('PYTHONOPTIMIZE', None)
    with TemporaryDirectory(prefix='wcheck-') as folder:
        root = Path(folder)
        work = root / 'wcheck'
        for rel, digest in INPUTS.items():
            payload = (HERE.parent / rel).read_bytes()
            if sha256(payload).hexdigest() != digest:
                raise ValueError(f'Unexpected source bytes in {rel}')
            (root / rel).parent.mkdir(exist_ok=True, parents=True)
            (root / rel).write_bytes(payload)
        for script in HERE.glob('*/*.py'):
            dst = work / script.relative_to(HERE)
            dst.parent.mkdir(exist_ok=True, parents=True)
            copyfile(script, dst)
        # No archived CSV enters the temporary directory.
        for item in CORE + ([] if args.quick else EXTENDED):
            print(f'Replaying {item}.py', flush=True)
            script = work / (item + '.py')
            subprocess.run([sys.executable, '-B', str(script)], cwd=script.parent,
                           env=env, check=True,
                           stdout=None if args.verbose else subprocess.DEVNULL)
        tables = {p.relative_to(work) for p in work.glob('*/*.csv')}
        reference = {p.relative_to(HERE) for p in HERE.glob('*/*.csv')}
        if args.quick:
            reference = {p for p in reference if p.parts[0] in ('main', 'design', 'crosscheck')
                         and p.stem not in ('score_tests', 'paired_resamples')}
        if tables != reference or len(tables) != (12 if args.quick else 35):
            raise ValueError(f'Unexpected output inventory ({len(tables)} tables), '
                             f'differences {sorted(reference ^ tables)}')
        fields = sum(compare(HERE / rel, work / rel) for rel in sorted(tables))
    print(f'Passed {len(tables)} tables, {fields:,} CSV fields, {monotonic()-start:.1f} s')


if __name__ == '__main__':
    main()
