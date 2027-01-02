import itertools as it
import math
import unittest
from fractions import Fraction as F
import numpy as np
from ranking import BinaryRanks, K, _keys


def oracle(x, y):
    p = [v for v, t in zip(x,y) if t]
    n = [v for v, t in zip(x,y) if not t]
    auc = F(sum(2*int(a>b)+int(a==b) for a in p for b in n), 2*len(p)*len(n))
    ap = sum(F(sum(int(v>=a) for v in p), sum(int(v>=a) for v in x)) for a in p)/len(p)
    return auc, ap


class Check(unittest.TestCase):
    def test_all_patterns(self):
        x = np.arange(65536, dtype=np.uint16).view(np.float16)
        x = np.sort(x[np.isfinite(x)])
        self.assertEqual(len(x), 63488)
        np.testing.assert_array_equal(_keys(x), np.unique(x,return_inverse=True)[1])
        self.assertEqual(K, 63487)

    def test_shards(self):
        rng = np.random.default_rng(28)
        for _ in range(100):
            x = rng.choice([-65504., -1., -0., 0., 2.**-24, 1., 65504.],size=23).astype(np.float16)
            y = rng.integers(0,2,len(x))
            y[:2] = [0,1]
            auc, ap = oracle(x, y)
            a = BinaryRanks().update(y,x)
            b = BinaryRanks().update(y[1::2],x[1::2])
            b.merge(BinaryRanks().update(y[::2],x[::2]))
            self.assertEqual(a.scores(), b.scores())
            self.assertEqual(a.exact_auc(), auc)
            np.testing.assert_allclose(a.scores(),[float(auc),float(ap)],rtol=1e-14)

    def test_reject(self):
        b = BinaryRanks()
        for v in [np.nan, np.inf, -np.inf]:
            with self.assertRaises(ValueError):
                b.update([0], np.array([v],np.float16))
        for y,x in [([2],[1]),([1,0],[2])]:
            with self.assertRaises(ValueError):
                b.update(y,np.array(x,np.float16))
        self.assertEqual(b.size, 0)
        with self.assertRaises(ValueError):
            b.update([1],np.ones(1,np.float16)).scores()

    def test_integer_products(self):
        # Totals fit in int64 while the pair count is beyond int64.
        a = BinaryRanks().update([0,1,0,1],np.array([0,1,1,1],dtype=np.float16))
        for _ in range(36):
            a.merge(a)
        self.assertEqual(a.exact_auc(), F(3,4))
        np.testing.assert_allclose(a.scores(),[.75, 2/3], rtol=1e-14)
        for _ in range(24):
            a.merge(a)
        with self.assertRaises(OverflowError):
            a.merge(a)
        self.assertEqual(a.exact_auc(), F(3,4))

    def test_distinguishable(self):
        # Exhaust every pair of histograms with 3 positives, 3 negatives, 4 levels.
        hist = list(it.combinations_with_replacement(range(4),3))
        signatures = set()
        for ps,ns in it.product(hist,repeat=2):
            x=list(ps+ns)
            y=[1]*3+[0]*3
            s=[oracle(x,y)[0]]
            for i,t in it.product(range(4),[0,1]):
                s.append(oracle(x+[i],y+[t])[0])
            signatures.add(tuple(s))
        self.assertEqual(len(signatures), math.comb(6,3)**2)


if __name__ == '__main__':
    unittest.main()
