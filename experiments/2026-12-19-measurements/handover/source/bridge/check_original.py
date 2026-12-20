"""Compare the constructed tables with the previous study's unmodified local scorers.
Requires NumPy. Writes no analytical outputs. Use a fresh results path for a saved log.
"""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout
from io import StringIO
import csv, one_bit, paired
here=Path(__file__).resolve().parent
expected={'compare.py':'0962d6ea3d6fa1372e388152dbf765af545ba1b1313ad91dd7159bb6861f6a76',
          'prospective.py':'77d25288c80042f4dc114728ff2c9aea6335848808340170775cf79753bee42c',
          'settings.csv':'527b31e1b9c5e4a4f36734cfe1a2ab66b5cbc9a8687ed36d66af531c9432148a'}
if not __debug__:raise RuntimeError('Enable assertions')
for f,digest in expected.items():
    assert sha256((here/f).read_bytes()).hexdigest()==digest,f
import prospective, compare
def captured(f,arg):
    s=StringIO()
    with redirect_stdout(s):f(arg)
    return s.getvalue()
print('Synthetic counts only. Repeated panels and blocks are identical by construction.')
for a in ('flat','graded'):
    path=here/'synthetic'/(a+'-counts.csv')
    report=captured(prospective.score,path)
    assert ('Joint pass' in report)==(a=='graded')
    print(a,report)
    for tag in ('minus','zero','plus'):
        prefix=a+'-'+tag
        joint=here/'synthetic'/(prefix+'-joint.csv')
        raw=here/'synthetic'/(prefix+'-paired.csv')
        assert paired.convert(raw.read_bytes())==(path.read_bytes(),joint.read_bytes())
        result=captured(compare.measured,joint)
        digest,recs,avg=one_bit.run(joint)
        assert digest in result
        for line,expected_value in zip(result.splitlines()[-4:],[avg[0],avg[1],avg[4]-avg[1],avg[4]-avg[0]]):
            assert abs(float(line.split('mean ')[1].split()[0])-float(expected_value))<1e-5
        print(prefix,result)
assert one_bit.validate()==(here/'selection.csv').read_text(encoding='ascii')
print('All six synthetic tables agree with the archived primary and joint scorers.')
