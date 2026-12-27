"""Data for the local illustration. Intervals come from the linked replays."""
from pathlib import Path
from frame import stats


def samples():
    home=Path(__file__).resolve().parent
    def read(name):
        return (home/(name+'.txt')).read_text(encoding='utf8')
    lines=read('game').splitlines()
    probs=list(map(int,next(s.split(':')[1] for s in lines if 'per million' in s).split()))
    assert sum(probs)==1000000
    assert '0.950612 to 0.950620' in lines[-1] and '0.917404 to 0.917405' in lines[0]
    assert '(.64285,.64287)' in read('threshold')
    assert "0.51191330" in read('singular') and "0.771171661" in read('ring')
    scan=[list(map(float,L.split())) for L in read('delay').splitlines()
          if L.split() and L.split()[0].isdigit()][:16]
    assert len(scan)==16
    sizes=[10,20,50,100]
    return dict(odds=[[x/1e6 for x in probs],[0]*7+[1]],
                game=[[.950612,.950620],[.917404,.917405]],
                levels=[.64285,.64287],
                label=[.518085596,.771171661],
                scan=scan,counts=[[stats(n,min(q,n)) for q in range(101)] for n in sizes],
                sizes=sizes)
