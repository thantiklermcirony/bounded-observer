"""Offline tests. Artificial answers only. Never opens an archive or contacts a host."""
from pathlib import Path
from subprocess import check_output
import csv, hashlib, sys, tempfile, itertools
ROOT = Path(__file__).resolve().parent

def scores(path, trials):
    keys = ['subject', 'lag.set', 'session', 'trial', 'c.resp', 'resp', 'sync.judge', 'rating']
    for name in ('afterScreening_18pps.csv', 'beforeScreening_18pps.csv'):
        with (path/name).open('w', newline='') as f:
            w = csv.writer(f)
            w.writerow(keys)
            for i, trial in enumerate(trials):
                for lag in (80, 180):
                    for j, (m, t) in enumerate(trial):
                        rec = [f'private-fixture-{i}', lag, 1, j, j%2, m, t, 1+5*m]
                        # Two rows represent the same trial in this fixture.
                        w.writerows([rec, rec])
    out = check_output([sys.executable, '-I', '-B', ROOT/'score.py', path], text=True)
    assert 'private-fixture' not in out
    return out

def run():
    # Thresholds at 0..5 and inputs at 0..4 cover all ordered sets of five values.
    for a, b in itertools.product(range(6), repeat=2):
        observed = {(x < a, x < b) for x in range(5)}
        assert not {(True, False), (False, True)} <= observed
    for d in [ROOT]:
        for row in (d/'ORIGINAL_LOCK.txt').read_text().splitlines()[:-1]:
            digest, name = row.split()
            if name.endswith('.py'):
                assert hashlib.sha256((d/name).read_bytes()).hexdigest() == digest
    matched = [(j//2%2, j//2%2) for j in range(48)]
    independent = [(j//2%2, j//4%2) for j in range(48)]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for sample, ratio, flag in [([matched], '0.000', 'stands'),
                                    ([independent], '1.000', 'lost'),
                                    ([independent]+[matched]*3, '0.250', 'stands'),
                                    ([independent]*3+[matched]*5, '0.375', 'undecided')]:
            text = scores(tmp, sample)
            assert text.count('S = '+ratio+' ') == 2 and text.count('verdict: '+flag) == 2
        out = check_output([sys.executable, '-I', '-B', ROOT/'attack.py', tmp], text=True)
        assert 'private-fixture' not in out and 'S = 1.00' in out
    print('Thresholds, original script hashes, trial deduplication, pooled decisions and aggregate output passed.')
if __name__ == '__main__':
    run()
