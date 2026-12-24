import json
from pathlib import Path
import tempfile
import unittest
import numpy as np
import engine as e
from simulate import save

class Lab(unittest.TestCase):
    def test_residue(self):
        z=np.array([[1,3,2,1,.5,.5,.5]]).T
        y=np.array([[1,.5,.5,1,2,3,.5]]).T
        d,r,*_=e.paths(z)
        self.assertAlmostEqual(r[-1],(1-e.DECAY)*(2*e.DECAY**5+e.DECAY**4))
        self.assertEqual(d[-1],e.paths(y)[0][-1])
        self.assertGreater(e.paths(y)[1][-1],r[-1])
        np.testing.assert_allclose(e.paths(np.tile(z,(1,2)))[0],d)

    def test_endpoint_is_insufficient(self):
        # Same last distance and residue. Opposite next predictions are still possible.
        x=np.arange(7.)[:,None]
        np.testing.assert_equal(e.paths(x)[1],e.paths(-x)[1])
        self.assertNotEqual(x[-1,0],-x[-1,0])

    def test_cost(self):
        self.assertEqual(e.cost('R','L',.35),2)
        self.assertEqual(e.cost(None,'L',None),2)
        self.assertEqual(e.cost('L','L',.35),.35)
        with self.assertRaises(ValueError):e.cost('L','L',-1)

    def test_data_quality(self):
        with self.assertRaises(ValueError):e.calibrate(np.ones((15,1)))
        with self.assertRaises(ValueError):e.calibrate(np.arange(10)[:,None])
        with self.assertRaises(ValueError):e.paths(np.ones((6,2)))

    def test_future_outcomes_never_fit(self):
        q=e.synthetic()
        a=e.evaluate(q)
        for r in q[48:]:r['y']=2-r['y']
        b=e.evaluate(q[::-1])
        self.assertEqual(a['predictions_s'],b['predictions_s'])
        self.assertNotEqual(a['all_mae_s'],b['all_mae_s'])

    def test_paired_fallback(self):
        q=e.synthetic()
        q[49]['z']=None
        a=e.evaluate(q)
        self.assertEqual(a['test_usable'],47)
        self.assertEqual(len(set(v[1] for v in a['predictions_s'].values())),1)
        for row in q[:5]:row['z']=None
        self.assertEqual(e.evaluate(q)['status'],'insufficient coverage')
        with self.assertRaises(ValueError):e.evaluate(q[:-1]+[q[1]])

    def test_frozen_demo(self):
        m=e.evaluate(e.synthetic(world='load'))
        self.assertLess(m['all_mae_s']['shape'],m['all_mae_s']['ida'])
        self.assertEqual(m['status'],'screen missed')

    def test_large_clean_sinusoid_can_be_rejected(self):
        from signals import _eeg, alpha_uv2
        t=np.arange(640)/160
        y=80*np.sin(2*np.pi*10*t)
        self.assertAlmostEqual(alpha_uv2(y,160),3200.,places=3)
        value,reasons=_eeg(list(zip(t,y,np.ones(640))),0,160)
        self.assertIsNone(value)
        self.assertEqual(reasons,["eeg:range"])

    def test_csv_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'run'
            save(p,1)
            s=e.read_session(p,pulse=True)
            self.assertEqual([r['z'].shape for r in s['rows']],[(7,2)]*8)
            json.dumps(e.export_session(s),allow_nan=False)
            f=p/'pulse.csv'
            f.write_text('t,bpm,quality\n')
            self.assertTrue(all(r['z'] is None for r in e.read_session(p,True)['rows']))
            self.assertTrue(all(r['z'].shape==(7,1) for r in e.read_session(p)['rows']))
            ev=p/'events.json'
            log=json.loads(ev.read_text())
            log['mode']='preview'
            ev.write_text(json.dumps(log))
            with self.assertRaises(ValueError):e.read_session(p)
            log['mode']='full'
            log['trials'][0]['probe']-=1
            ev.write_text(json.dumps(log))
            with self.assertRaises(ValueError):e.read_session(p)

if __name__=='__main__':unittest.main()
