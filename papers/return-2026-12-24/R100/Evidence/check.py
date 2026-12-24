"""R100 repeated-record experiment. Python 3.10+ and NumPy. See README.md."""
from pathlib import Path
import argparse
import hashlib
import json
import math
import re
import zipfile

import numpy as np

HERE = Path(__file__).resolve().parent
COUNT_FILE = HERE / 'counts.json'
SUBSETS = [[0, 1, 9, 10, 18, 19], [0, 1, 6, 7, 12, 13, 18, 19],
           [0, 1, 4, 5, 9, 10, 14, 15, 18, 19]]
EPS, HALF_EPS = .0125, .018
SITE = [9, 3]
# Left factors for two discovery samples, then the same right factor.
A = np.array([[463,138,47], [26,76,140], [29,416,109], [38,232,633],
              [429,112,94], [31,88,143], [32,396,120], [38,259,643]])
B = np.array([[658,104,41,26], [50,23,74,124], [12,94,84,139]])



def stratify(x):
    # Within each preparation take disjoint triples, one shot per selected history.
    x=x[:,:4].reshape(200,1000,4)
    counts=np.zeros(3,int)
    sign=np.array([[0,1,-1],[-1,0,1],[1,-1,0]])
    for block in x:
        h=2*block[:,0]+block[:,1]
        y=np.minimum(2,2*block[:,2]+block[:,3])
        groups=[y[h==a] for a in [0,2,3]]
        n=min(map(len,groups))
        a,b,c=[u[:n] for u in groups]
        score=sign[a,b]*(c!=a)*(c!=b)
        counts+=np.bincount(score+1,minlength=3)
    return counts.tolist()


def raw(root):
    """Build derived counts from an extracted data directory or original ZIP."""
    archive = zipfile.ZipFile(root) if root.is_file() else None
    source = 'https://doi.org/10.5281/zenodo.11403595'
    doc = dict(credit='Google Quantum AI, 2024. Derived counts. CC BY 4.0.',
               source=source, license='https://creativecommons.org/licenses/by/4.0/',
               selected_zero_based=SUBSETS, samples={}, sha256={})
    for k in (0, 1, 2, 3):
        name = f'sample_{k:03d}'

        def get(filename):
            key = name + '/' + filename
            if archive:
                data = archive.read('sycamore_repetition_code_d21/' + key)
            else:
                data = (root / key).read_bytes()
            doc['sha256'][key] = hashlib.sha256(data).hexdigest()
            return data

        def unpack(filename, bits):
            data = np.frombuffer(get(filename), np.uint8).reshape(200000, -1)
            assert data.shape[1] == (bits + 7) // 8
            return np.unpackbits(data, axis=1, bitorder='little')[:, :bits]

        meta = json.loads(get('metadata.json'))
        if k == 2:
            assert SITE not in meta['meas_qubit_coords']
            continue
        assert (meta['shots'], meta['rounds'], meta['basis']) == (200000, 20, 'Z')
        circuit = get('circuit_ideal.stim').decode().splitlines()
        coord = {}
        for line in circuit:
            if line.startswith('QUBIT_COORDS'):
                u, v, q = map(int, re.findall(r'\d+', line))
                coord[q] = [u, v]
        meas = [[int(x) for x in line.split()[1:]] for line in circuit if line.startswith('M ')]
        assert len(meas) == 21 and len(meas[-1]) == 21 and meas[:20] == [meas[0]] * 20
        coords = [coord[i] for i in meas[0]]
        assert sorted(coords) == sorted(meta['meas_qubit_coords'])
        s = unpack('sweep_bits.b8', 21).reshape(200, 1000, 21)
        assert (s == s[:, :1]).all() and len(np.unique(s[:, 0], axis=0)) == 200
        m = unpack('measurements.b8', 421)[:, :400].reshape(200000, 20, 20)
        d = unpack('detection_events.b8', 420)[:, :400].reshape(200000, 20, 20)
        assert np.array_equal(m[:, 1:] ^ m[:, :-1], d[:, 1:])
        del d
        entries = []
        for j, xy in enumerate(coords):
            if k == 3 and xy != SITE:
                continue
            x = m[:, :, j].astype(np.int32)
            test = np.arange(len(x)) % 1000 >= 500
            def words(rounds, select=slice(None)):
                out = np.zeros(len(x), np.int32)
                for pos in rounds:
                    out = 2 * out + x[:, pos]
                return np.bincount(out[select], minlength=2**len(rounds)).tolist()
            entry = dict(xy=xy, position=j,
                         train=[words(range(i, i+3), ~test) for i in range(18)],
                         test=[words(u, test) for u in SUBSETS],
                         full=[words(u) for u in SUBSETS],
                         four=[words(range(i, i+4)) for i in range(17)])
            if xy == SITE:
                entry['stratified'] = stratify(x)
                codes=x[:,:4]@np.array([8,4,2,1])
                entry['short'] = [np.bincount(b,minlength=16).tolist() for b in codes.reshape(-1,50)]
            entries.append(entry)
        assert len(entries) == (1 if k == 3 else 20)
        doc['samples'][name] = entries
    if archive:
        archive.close()
    return doc


def hmm(y):
    """Construct a binary chain from adjacent triples, enforcing valid probabilities."""
    x = np.array([[(j >> i) & 1 for i in [2, 1, 0]] for j in range(8)])
    mu3 = y @ x
    mu = np.column_stack([mu3[:, 0, 0], mu3[:, :, 1], mu3[:, -1, 2]])
    centered = x[None, None, :, :] - mu3[:, :, None, :]
    def cov(i, j):
        return (y * centered[:, :, :, i] * centered[:, :, :, j]).sum(2)
    c = np.column_stack((cov(0, 1), cov(1, 2)[:, -1]))
    b = cov(0, 2)
    a = (y * np.prod(centered, axis=3)).sum(2)
    assert b.min() > 0 and c.min() > 0
    g = a / np.sqrt(b * c[:, :-1] * c[:, 1:])
    p = mu.copy()
    p[:, 1:-1] = (1 - g / np.sqrt(4 + g*g)) / 2
    assert np.all((p > 0) & (p < 1))
    gain = np.ones_like(p)
    gain[:, 1:-1] = np.sqrt(c[:, :-1] * c[:, 1:] / (b * p[:, 1:-1] * (1-p[:, 1:-1])))

    def binary(q):
        q = np.clip(q, 0, 1)
        return np.stack([1-q, q], axis=-1)

    def kernel(p, q, covariance):
        joint = np.clip(p*q + covariance, np.maximum(0, p+q-1), np.minimum(p, q))
        return binary(np.stack([(q-joint)/(1-p), joint/p], axis=-1))

    e = kernel(p, mu, gain*p*(1-p))
    t = kernel(p[:, :-1], p[:, 1:], c/(gain[:, :-1]*gain[:, 1:]))
    return binary(p[:, 0]), t, e


def predict(which, start, t, e):
    x = start[:, None, :]
    for i in range(t.shape[1]+1):
        if i in which:
            x = (x[:, :, None, :] * e[:, i].transpose(0, 2, 1)[:, None, :, :]).reshape(len(x), -1, 2)
        if i < t.shape[1]:
            x = x @ t[:, i]
    q = x.sum(-1)
    assert np.min(q) >= 0 and np.max(np.abs(q.sum(1)-1)) < 1e-12
    return q


def triples(v, length):
    x = v.reshape([-1] + [2]*length)
    return np.stack([x.sum(axis=tuple(j+1 for j in range(length) if j not in range(i,i+3)))
                     .reshape(len(v), 8) for i in range(length-2)], axis=1)


def ranks(v, length, crossed):
    n = 2**(length//2)
    if crossed:
        axes = [0] + list(range(1,length+1,2)) + list(range(2,length+1,2))
        v = v.reshape([-1]+[2]*length).transpose(axes)
    s = np.linalg.svd(v.reshape(-1,n,n), compute_uv=False)
    tails = np.sqrt(np.cumsum(s[:, ::-1]**2, axis=1)[:, ::-1])
    return (tails > EPS).sum(1), tails


def refit(rows):
    # Positive least squares for each row, exhaust all active sets of 3 labels.
    ans = []
    for row in rows:
        best, best_error = np.zeros(3), math.inf
        for mask in range(1, 8):
            use = [i for i in range(3) if (mask >> i) & 1]
            x = np.zeros(3)
            x[use] = np.linalg.lstsq(B[use].T, row, rcond=None)[0]
            err = np.linalg.norm(x @ B - row)
            if min(x) >= 0 and err < best_error:
                best, best_error = x, err
        ans.append(best)
    return np.array(ans)


def tail(n, eps):
    return 2 * math.exp(n*eps*eps*(math.exp(math.sqrt(2)*eps)/2-1))


def exact_three(counts, left):
    """No floating point in either side of the 3 vs 2 label certificate."""
    c = np.delete(counts.astype(object), 1, axis=0)
    g = c @ c.T - 2500**2 * np.eye(3, dtype=object)
    d1 = g[0,0]
    d2 = d1*g[1,1] - g[0,1]**2
    d3 = (d2*g[2,2] + 2*g[0,1]*g[0,2]*g[1,2]
          - g[0,0]*g[1,2]**2 - g[1,1]*g[0,2]**2)
    assert min(d1,d2,d3) > 0
    # Squared error in count units below 2500^2, after clearing denominators.
    approx = left.astype(object) @ B.astype(object)
    z = approx.sum()
    assert (((counts.astype(object)*z - 200000*approx)**2).sum() < (2500*z)**2)
    return d3


def exact_qubit():
    """Represent B with a single qubit, using only integer arithmetic."""
    states = np.array([[1,1,0], [5,-3,4], [13,-12,-5]], dtype=object)
    inv = np.array([[63,25,52], [77,-25,-52], [-21,125,-104]], dtype=object)
    multipliers = states[:,0]
    assert np.array_equal(states@inv, 140*np.diag(multipliers))
    assert all(a*a == x*x + z*z for a,x,z in states)
    w = B.astype(object).sum(1)
    common = math.lcm(*map(int,w))
    rows = B.astype(object) * (common//w)[:,None]
    effects = inv @ rows
    assert effects.sum(1).tolist() == [common*140,0,0]
    assert all(c > 0 and c*c > x*x + z*z for c,x,z in effects.T)
    assert np.array_equal(states @ effects, 140*multipliers[:,None]*rows)
    assert effects[1,0]*effects[2,1] != effects[1,1]*effects[2,0]
    print('Common qubit POVM, rows I X Z, integer numerators over', 140*common)
    for line in effects:
        print(' ', *line)


def run(data):
    assert data['selected_zero_based'] == SUBSETS
    samples = data['samples']
    rows = [v for group in samples.values() for v in group]
    assert [len(x) for x in samples.values()] == [20,20,1]
    focus = np.array([i for i, v in enumerate(rows) if v['xy'] == SITE])
    assert focus.tolist() == [17, 37, 40]
    # Cover every meter in the first twelve layouts, including unexamined ones.
    risk = 12*20*(48*tail(200000, EPS) + 3*tail(100000, HALF_EPS))
    assert risk < .01
    print('Google Quantum AI, Zenodo 11403595, CC BY 4.0. Derived counts.')
    print('41 meter/layout pairs, 3 x 200000 physical shots; 002 metadata only.')
    print(f'Full radius {EPS:.4f}, test radius {HALF_EPS:.4f}, union bound {risk:.8f}')
    print('One rank lower bound per cut. Two-bit history followed by two-bit future.')
    four = np.array([v['four'] for v in rows])
    assert four.shape == (41,17,16) and (four.sum(2)==200000).all()
    r, tails = ranks(four.reshape(-1,16)/200000, 4, False)
    d = tails[:,2].reshape(-1,17)
    print('All full-sample four-read windows exceeding the rank-2 radius')
    for i,j in zip(*np.where(d > EPS)):
        print('  sample %03d %s rounds %d-%d D2 %.8f' %
              (i//20 if i<40 else 3, rows[i]['xy'], j+1, j+4, d[i,j]))
    assert np.all(d[focus,0] > EPS)
    print('All other sites, largest D2 %.8f' % np.delete(d,focus,axis=0).max())
    t = four[focus,0].reshape(-1,4,4)/200000
    print('Site (9,3) first four. Order 00 01 10 11 for both rows and columns')
    exact_qubit()
    for j, label in enumerate(['000','001','003']):
        f = A[4*j:4*j+4] if j<2 else refit(t[j])
        left = f if j<2 else np.rint(f*10**9).astype(np.int64)
        d3 = exact_three(four[focus[j],0].reshape(4,4), left)
        print('  exact 3x3 determinant', d3)
        if j==2:
            print('  fitted 003 integer left factor', *left.ravel())
        q = left @ B
        assert (f >= 0).all() and (B >= 0).all()
        q = q / q.sum()
        error = np.linalg.norm(q-t[j])
        assert error < EPS
        print(f'{label} D2 {d[focus[j],0]:.8f} three-label error {error:.8f}')
        for line in four[focus[j],0].reshape(4,4):
            print('  ' + ' '.join(f'{u:5d}' for u in line))
    transfer = A.reshape(2,4,3).sum(0) @ B
    transfer = transfer/transfer.sum(1,keepdims=True)*t[2].sum(1,keepdims=True)
    print('003 using pooled fitted conditionals and only target row sums %.8f' %
          np.linalg.norm(transfer-t[2]))
    print('003 copying the complete 000 table %.8f; copying 001 %.8f' %
          (np.linalg.norm(t[0]-t[2]), np.linalg.norm(t[1]-t[2])))

    signs = np.array([rows[i]['stratified'] for i in focus])
    print('Within-preparation disjoint triples (negative, zero, positive)')
    for x in signs:
        print(' ', *x)
    neg, _, pos = map(int, signs.sum(0))
    m = neg+pos
    num = 2*sum(math.comb(m,k) for k in range(min(neg,pos)+1))
    den = 2**m
    multi = math.comb(12,3)*20*17*4*6
    assert num*multi*1000 < den
    print(f'Two-sided sign tail {num/den:.10g}, union {multi} tests {num*multi/den:.10g}')
    train = np.array([v['train'] for v in rows])
    assert train.shape == (41,18,8) and (train.sum(2)==100000).all()
    chain = hmm(train/100000)
    per_row = [[] for _ in rows]
    for j, u in enumerate(SUBSETS):
        n = len(u)
        all_words = np.array([v['full'][j] for v in rows])
        held = np.array([v['test'][j] for v in rows])
        assert (held.sum(1)==100000).all() and (all_words.sum(1)==200000).all()
        assert (all_words>=held).all() and (held>=0).all()
        p = all_words/200000
        cr, ctail = ranks(p,n,False)
        alt, atail = ranks(p,n,True)
        same = predict(list(range(n)), *hmm(triples(p, n)))
        err = np.linalg.norm(same-p,axis=1)
        assert (cr==2).all() and (err<EPS).all()
        test = np.linalg.norm(predict(u,*chain)-held/100000,axis=1)
        print('\nSpaced rounds', ' '.join(str(i+1) for i in u))
        print('First two layouts, 40 meters')
        print('  Chronological minimum 2 in each ball, min D1 %.8f, max chain error %.8f' %
              (ctail[:40,1].min(), err[:40].max()))
        print('  Interleaved rank lower bound (bound:count)', ' '.join(
              f'{a}:{b}' for a,b in zip(*np.unique(alt[:40],return_counts=True))))
        print('  Interleaved min D2 %.8f' % atail[:40,2].min())
        print('  Local triple forecast, median %.8f, outside %d/40, max other sites %.8f' %
              (np.median(test[:40]), (test[:40]>HALF_EPS).sum(), np.delete(test,focus).max()))
        print('  Site (9,3) forecast error 000 001 003', ' '.join(f'{test[i]:.8f}' for i in focus))
        if j==0:
            assert test[-1] > HALF_EPS
        for i in range(len(rows)):
            per_row[i].append(f'{alt[i]:2d} {err[i]:.6f} {test[i]:.6f}')
    print('\nLayout, slot (zero-based), site. For 6/8/10: interleaved lower bound,')
    print('same-table fitted binary-chain error, held-half local forecast error.')
    for i, v in enumerate(rows):
        print('%03d %2d (%2d,%2d)  ' %
              (i//20 if i<40 else 3,v['position'],*v['xy']) + '  '.join(per_row[i]))
    print('OK')


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--source', type=Path, help='ZIP or extracted sycamore_repetition_code_d21')
    opt = cli.parse_args()
    data = json.loads(COUNT_FILE.read_text(encoding='utf-8'))
    if opt.source:
        if raw(opt.source) != data:
            raise ValueError('Raw extraction does not match the packaged tables and hashes')
    run(data)
