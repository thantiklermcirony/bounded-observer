"""Non-mutating local release checks. Run from a full checkout with Python 3.11+."""
from pathlib import Path
from collections import Counter
import json
import hashlib
import re
import subprocess
import sys
import os

R=Path(__file__).resolve().parents[1]

def run(*args):
    print('Checking',' '.join(args),flush=True)
    subprocess.run([sys.executable,'-B',*args],check=True,cwd=R,env={**os.environ,'PYTHONUTF8':'1','PYTHONDONTWRITEBYTECODE':'1'})

def read(path):
    return json.loads((R/path).read_text(encoding='utf-8'))

def validate():
    if not __debug__:raise RuntimeError('Assertions are required')
    frozen='papers/one-law-2026-12-17'
    entries=read(frozen+'/manifest.json')['files']
    for item in entries:
        raw=(R/frozen/item['path']).read_bytes()
        assert len(raw)==item['bytes'] and hashlib.sha256(raw).hexdigest()==item['sha256'],item['path']
    print('Original One Law manifest:',len(entries),'files matched.')
    registry={r['id']:r for r in read('registry/branches.json')['branches']}
    sources=read('observatory/catalog.json')
    groups=Counter(x['group'] for x in sources['branches'])
    assert {x['id'] for x in sources['branches']}==set(registry)
    assert len(sources['branches'])==len(registry) and groups['foundation']==2
    for b in sources['branches']:
        assert b['landing']==registry[b['id']]['landing']
        for link in b['links']:
            target=link['href']
            assert target.startswith('https://') or (R/target).is_file(),target
    if '--site-only' not in sys.argv:
        run('.github/scripts/lean_audit.py','check','formal')
        for folder in ['one-law-2026-12-17','from-inside-2026-12-17']:
            run('.github/scripts/one_law_audit.py','check','papers/'+folder+'/formal')
        run('papers/from-inside-2026-12-17/formal/list_theorems.py','--check')
        run('papers/from-inside-2026-12-17/make_manifest.py','--check')
        run('observatory/echo/check.py')
    run('papers/relay-2026-12-25/Inside-R141/verify.py','--portable')
    for number in range(145,192):
        run(f'papers/relay-2026-12-25/Inside-R{number}/verify.py','--portable')
    run('papers/relay-2026-12-25/Inside-R144/verify.py','--portable')
    run('papers/relay-2026-12-25/Inside-R143/verify.py','--portable')
    run('papers/relay-2026-12-25/Inside-R142/verify.py','--portable')
    edition=R/'papers/relay-2026-12-25'
    ida=R/'apps/ida-lab'
    added=[(edition,edition/f'Bounded-Observer-R{n}.zip.sha256') for n in range(148,192)]
    added.append((edition.parent,edition.parent/'Bounded-Observer-R165-R175.zip.sha256'))
    added.append((edition.parent,edition.parent/'Bounded-Observer-R176-R181.zip.sha256'))
    assert (edition/'R176-R181.md').is_file()
    added.append((edition.parent,edition.parent/'Bounded-Observer-R182-R187.zip.sha256'))
    assert (edition/'R182-R187.md').is_file()
    added.append((edition.parent,edition.parent/'Bounded-Observer-R188-R191.zip.sha256'))
    assert (edition/'R188-R191.md').is_file()
    for number in range(176,192):
        assert (edition/f'R{number}.md').is_file()
        lab = Path(f'Inside-R{number}/index.html')
        if number == 177 and not (edition/lab).is_file():
            continue
        original = (edition/lab).read_text(encoding='utf8')
        mirror = (R/'site/records'/lab).read_text(encoding='utf8')
        # Discovery adds metadata to the pages. Preserve each inline experiment.
        scripts = [item.partition('</script>')[0] for item in original.split('<script>')[1:]]
        assert scripts and all('<script>'+code+'</script>' in mirror for code in scripts),lab
    waves=R/'papers/relay-2026-12-26'
    for doc in ('README.md','CORRECTIONS.md','CHECKS.md'):
        assert (waves/doc).is_file(),doc
    added.append((waves.parent,waves.parent/'Bounded-Observer-R192-R236.zip.sha256'))
    for number in range(192,237):
        run(f'papers/relay-2026-12-26/Inside-R{number}/verify.py','--portable')
        added.append((waves,waves/f'Bounded-Observer-R{number}.zip.sha256'))
        assert (waves/f'R{number}.md').is_file() and (waves/f'R{number}-checks.txt').is_file(), number
        if number==194:
            continue  # The battery study has no interactive page.
        lab=Path(f'Inside-R{number}/index.html')
        original=(waves/lab).read_text(encoding='utf8')
        mirror=(R/'site/records'/lab).read_text(encoding='utf8')
        # Preserve embedded simulation tables as well as executable JavaScript.
        scripts=re.findall(r'<script\b[^>]*>.*?</script>',original,re.S | re.I)
        assert scripts and all(tag in mirror for tag in scripts),lab
        assert f'../../records.html#R{number}' in mirror and f'relay-2026-12-26/Inside-R{number}/index.html' in mirror,lab
    detectors=R/'papers/relay-2026-12-27'
    for doc in ('README.md','CHECKS.md'):
        assert (detectors/doc).is_file(),doc
    added.append((detectors.parent,detectors.parent/'Bounded-Observer-R237-R251.zip.sha256'))
    for number in range(237,252):
        run(f'papers/relay-2026-12-27/Inside-R{number}/verify.py','--portable')
        added.append((detectors,detectors/f'Bounded-Observer-R{number}.zip.sha256'))
        assert (detectors/f'R{number}.md').is_file() and (detectors/f'R{number}-checks.txt').is_file(), number
        lab=Path(f'Inside-R{number}/index.html')
        original=(detectors/lab).read_text(encoding='utf8')
        mirror=(R/'site/records'/lab).read_text(encoding='utf8')
        # Preserve embedded simulation tables as well as executable JavaScript.
        scripts=re.findall(r'<script\b[^>]*>.*?</script>',original,re.S | re.I)
        assert scripts and all(tag in mirror for tag in scripts),lab
        assert f'../../records.html#R{number}' in mirror and f'relay-2026-12-27/Inside-R{number}/index.html' in mirror,lab
    assert (detectors/'Inside-R245/Detector.pdf').read_bytes()==(R/'site/records/Inside-R245/Detector.pdf').read_bytes()
    readers=R/'papers/relay-2026-12-28'
    for doc in ('README.md','CHECKS.md'):
        assert (readers/doc).is_file(),doc
    added.append((readers.parent,readers.parent/'Bounded-Observer-R252-R308.zip.sha256'))
    for number in range(252,309):
        run(f'papers/relay-2026-12-28/Inside-R{number}/verify.py','--portable')
        added.append((readers,readers/f'Bounded-Observer-R{number}.zip.sha256'))
        assert (readers/f'R{number}.md').is_file() and (readers/f'R{number}-checks.txt').is_file(), number
        lab=Path(f'Inside-R{number}/index.html')
        original=(readers/lab).read_text(encoding='utf8')
        mirror=(R/'site/records'/lab).read_text(encoding='utf8')
        # Preserve embedded simulation tables as well as executable JavaScript.
        scripts=re.findall(r'<script\b[^>]*>.*?</script>',original,re.S | re.I)
        assert scripts and all(tag in mirror for tag in scripts),lab
        assert f'../../records.html#R{number}' in mirror and f'relay-2026-12-28/Inside-R{number}/index.html' in mirror,lab
    portal=(R/'site/records.html').read_text(encoding='utf8')
    def embedded(name):
        tag=f'<script type="application/json" id="{name}">'
        return json.loads(portal.split(tag,1)[1].split('</script>',1)[0])
    indexed=Counter(item[0] for item in embedded('inventory22'))
    terms=embedded('terms24')
    assert not any(path.startswith('Inside-R332/R331/') for path in indexed), 'R331 listed twice'
    for first,last,suffix in ((309,326,'b'),(327,333,'c')):
        records=R/f'papers/relay-2026-12-28{suffix}'
        span=f'R{first}-R{last}'
        for doc in ('README.md',f'{span}.md','CHECKS.md'):
            assert (records/doc).is_file(),doc
        assert (R/f'proofs/relay{first}.md').is_file()
        added.append((records.parent,records.parent/f'Bounded-Observer-{span}.zip.sha256'))
        for number in range(first,last+1):
            folder=f'Inside-R{number}'
            run(f'papers/{records.name}/{folder}/verify.py','--portable')
            added.append((records,records/f'Bounded-Observer-R{number}.zip.sha256'))
            assert (records/f'R{number}.md').is_file() and (records/f'R{number}-checks.txt').is_file(), number
            assert f'id="R{number}"' in portal and f'{records.name}/R{number}.md' in portal,number
            for path in (f'R{number}.md',f'{folder}/README.md'):
                assert indexed[path]==1 and terms[path],path
            for source in (records/folder).glob('*.lean'):
                path=source.relative_to(records).as_posix()
                assert indexed[path]==1,path
            lab=Path(folder)/'index.html'
            linked=f'href="records/{lab.as_posix()}"' in portal
            assert linked==(records/lab).is_file(),lab
            if not linked:
                continue
            original=(records/lab).read_text(encoding='utf8')
            mirror=(R/'site/records'/lab).read_text(encoding='utf8')
            scripts=re.findall(r'<script\b[^>]*>.*?</script>',original,re.S | re.I)
            assert scripts and all(tag in mirror for tag in scripts),lab
            assert f'../../records.html#R{number}' in mirror and f'{records.name}/{lab.as_posix()}' in mirror,lab
    records=R/'papers/relay-2026-12-29'
    run('papers/relay-2026-12-29/verify.py','--portable')
    added.append((records.parent,records.parent/'Bounded-Observer-R334-R362.zip.sha256'))
    assert 'Inside-R335/Local.lean' not in indexed and 'Inside-R335/Local-log.txt' not in indexed
    for number in range(334,363):
        code=f'R{number}'
        folder=('Inside-' if number<=360 else 'Draft-')+code
        guide=('' if number<=360 else 'Where-we-stand-')+code+'.md'
        assert f'id="{code}"' in portal and f'{records.name}/{guide}' in portal,code
        for path in (guide,f'{folder}/README.md'):
            assert indexed[path]==1 and terms[path],path
        for directory in records.glob('*-'+code):
            if not directory.is_dir():
                continue
            for file in directory.rglob('*'):
                if not file.is_file() or '__pycache__' in file.parts:
                    continue
                path=file.relative_to(records).as_posix()
                if path in ('Inside-R335/Local.lean','Inside-R335/Local-log.txt'):
                    continue
                assert indexed[path]==1,path
                if file.suffix not in ('.pdf','.html'):
                    continue
                assert f'href="records/{path}"' in portal,path
                copy=R/'site/records'/path
                if file.suffix=='.pdf':
                    assert copy.read_bytes()==file.read_bytes(),path
                    continue
                mirror=copy.read_text(encoding='utf8')
                scripts=re.findall(r'<script\b[^>]*>.*?</script>',file.read_text(encoding='utf8'),re.S|re.I)
                assert scripts and all(tag in mirror for tag in scripts),path
                assert f'../../records.html#{code}' in mirror and f'{records.name}/{path}' in mirror,path
    records=R/'papers/relay-2026-12-30'
    run('papers/relay-2026-12-30/verify.py','--portable')
    added.append((records.parent,records.parent/'Bounded-Observer-R363-R411.zip.sha256'))
    for number in range(363,412):
        code=f'R{number}'
        folder='Draft-'+code
        guide='Where-we-stand-'+code+'.md'
        assert f'id="{code}"' in portal and f'{records.name}/{guide}' in portal,code
        for path in (guide,f'{folder}/README.md'):
            assert indexed[path]==1 and terms[path],path
        for directory in records.glob('*-'+code):
            if not directory.is_dir():
                continue
            for file in directory.rglob('*'):
                if not file.is_file() or '__pycache__' in file.parts:
                    continue
                path=file.relative_to(records).as_posix()
                assert indexed[path]==1,path
                if file.suffix not in ('.pdf','.html'):
                    continue
                assert f'href="records/{path}"' in portal,path
                copy=R/'site/records'/path
                if file.suffix=='.pdf':
                    assert copy.read_bytes()==file.read_bytes(),path
                    continue
                mirror=copy.read_text(encoding='utf8')
                scripts=re.findall(r'<script\b[^>]*>.*?</script>',file.read_text(encoding='utf8'),re.S|re.I)
                assert scripts and all(tag in mirror for tag in scripts),path
                assert f'../../records.html#{code}' in mirror and f'{records.name}/{path}' in mirror,path
    run('branches/computing/weight_recovery.py')
    run('branches/computing/memory.py')
    run('branches/computing/distinguish.py')
    run('branches/computing/revisions.py')
    run('branches/computing/carry.py')
    run('branches/computing/pair.py')
    run('branches/computing/warning.py')
    run('site/build_review439.py')
    run('site/check_review500.py')
    run('site/build_records500.py','--check')
    run('site/build_records545.py','--check')
    run('site/build_records553.py','--check')
    run('site/build_records570.py','--check')
    run('papers/relay-2027-01-02/verify.py')
    run('papers/marks-2027-01-02/verify.py')
    run('papers/scales-2027-01-02/verify.py')
    run('papers/returns-2027-01-02/verify.py')
    run('papers/reader-2027-01-03/verify.py')
    review=R/'papers/relay-2026-12-30b'
    hashes=(review/'EDITION-SHA256SUMS.txt').read_text('utf8').splitlines()
    assert len(hashes)==970 and len({line[66:] for line in hashes})==970
    for line in hashes:
        assert hashlib.sha256((review/line[66:]).read_bytes()).hexdigest()==line[:64],line
    for n in range(412,452):
        run(f'papers/relay-2026-12-30b/Draft-R{n}/verify.py')
    run('papers/relay-2026-12-30b/Draft-R419/route.py')
    run('papers/relay-2026-12-30b/Draft-R417/history.py')
    run('papers/relay-2026-12-30b/Draft-R417/echo.py')
    run('apps/ida-lab/Invitation/verify.py','--portable')
    added.append((ida,ida/'IDA-Choice.zip.sha256'))
    for name in ('Pairings','Asking','Wear','Pause','Frozen','Silence'):
        run(f'apps/ida-lab/{name}/verify.py','--portable')
        added.append((ida,ida/f'IDA-{name}.zip.sha256'))
    for src,listing in added+[(edition,edition/'Bounded-Observer-R141.zip.sha256'),
                        (edition,edition/'Bounded-Observer-R145.zip.sha256'),
                        (edition,edition/'Bounded-Observer-R146.zip.sha256'),
                        (edition,edition/'Bounded-Observer-R147.zip.sha256'),
                        (R/'apps/ida-lab',R/'apps/ida-lab/IDA-Coordination.zip.sha256'),
                        (R/'apps/ida-lab',R/'apps/ida-lab/IDA-Timing-Replay.zip.sha256'),
                        (edition,edition/'Bounded-Observer-R144.zip.sha256'),
                        (R/'apps/ida-lab',R/'apps/ida-lab/IDA-Return-Code.zip.sha256'),
                        (edition,edition/'Bounded-Observer-R143.zip.sha256'),
                        (edition,edition/'Bounded-Observer-R142.zip.sha256'),
                        (R/'apps/ida-lab/ReturnEvidence',R/'apps/ida-lab/ReturnEvidence/SHA256SUMS.txt')]:
        for line in listing.read_text(encoding='ascii').splitlines():
            digest,name=line.split('  ',1)
            assert hashlib.sha256((src/name).read_bytes()).hexdigest()==digest,name
    data=R/'apps/ida-lab/ReturnEvidence'
    result=subprocess.check_output([sys.executable,'-B',str(data/'field.py')],encoding='utf8')
    assert result.strip()==(data/'field.txt').read_text(encoding='utf8').strip()
    for group,script in [('Coordination','check.py'),('TimingReplay','replay.py')]:
        new=R/'apps/ida-lab'/group
        result=subprocess.check_output([sys.executable,'-B',str(new/script)],encoding='utf8')
        assert result.strip()==(new/'check.txt').read_text(encoding='utf8').strip()
    rc=R/'apps/ida-lab/ReturnCode'
    assert subprocess.check_output([sys.executable,'-B',str(rc/'check.py')],encoding='utf8').strip()==(rc/'check.txt').read_text(encoding='utf8').strip()
    for tag in ('<main>','<script>'):
        end='</'+tag[1:]
        assert (R/'site/ida-code.html').read_text(encoding='utf8').split(tag)[1].split(end)[0]==(rc/'index.html').read_text(encoding='utf8').split(tag)[1].split(end)[0]
    run('apps/ida-lab/Choice/check.py')
    run('apps/ida-lab/Choice/oracle.py')
    for k in ('Study/check','Study/prior','Mechanism/check','Mechanism/audit'):
        path = R/'apps/ida-lab/NextStep'/k
        result = subprocess.check_output([sys.executable,'-B',str(path)+'.py'], encoding='utf8')
        assert result.strip()==path.with_suffix('.txt').read_text(encoding='utf8').strip(),k
    run('apps/ida-lab/TwoWays/check.py')
    run('apps/ida-lab/Match/check.py')
    run('apps/ida-lab/Match/exact.py')
    run('branches/ida/verify.py')
    run('observatory/ida/verify_model.py')
    run('observatory/ida/transfer.py')
    run('observatory/ida/optimal.py')
    run('-m','unittest','discover','-s','observatory/ida')
    run('registry/validate_programme.py')
    run('registry/validate_claims.py','--check')
    run('registry/legacy/validate_inventory.py')
    run('experiments/2026-12-18-records/verify.py')
    run('papers/records-2026-12-20/verify.py')
    run('papers/inside-2026-12-20/check_release.py')
    run('papers/clock-control-2026-12-20/verify.py','--portable')
    run('proofs/build_index.py','--check')
    run('site/build_observation.py','--check')
    run('.github/scripts/formulas.py','--check')
    run('docs/link_theorems.py','--check')
    run('site/build_programme.py','--check')
    run('site/build_reading.py','--check')
    run('site/build_discovery.py','--check')
    run('papers/records-2026-12-22/catalogue.py','--check')
    for pdf in (R/'papers/records-2026-12-22/collection').rglob('*.pdf'):
        assert pdf.read_bytes()==(R/'site/records'/pdf.relative_to(R/'papers/records-2026-12-22/collection')).read_bytes(),pdf
    run('papers/witness-2026-12-22/verify.py','--portable')
    run('papers/window-2026-12-22/verify.py','--portable')
    assert (R/'papers/window-2026-12-22/Which-law.pdf').read_bytes()==(R/'site/records/Window/Which-law.pdf').read_bytes()
    run('papers/return-2026-12-24/verify.py','--portable')
    run('papers/observation-2026-12-24/verify.py','--portable')
    run('papers/signal-2026-12-25/verify.py','--portable')
    run('papers/records-2026-12-25/verify.py','--portable')
    measure='papers/measure-2026-12-24'
    run(measure+'/verify.py','--portable')
    for pdf in (R/measure).rglob('*.pdf'):
        assert pdf.read_bytes()==(R/'site/records'/pdf.relative_to(R/measure)).read_bytes(),pdf
    motion='papers/motion-2026-12-23'
    run(motion+'/verify.py','--portable')
    for study in read(motion+'/order.json'):
        if study['pdf']:
            pdf=Path(study['folder'])/study['pdf']
            assert (R/motion/pdf).read_bytes()==(R/'site/records'/pdf).read_bytes(),pdf
    renewal='papers/renewal-2026-12-23'
    run(renewal+'/verify.py','--portable')
    for study in read(renewal+'/order.json'):
        if study['pdf']:
            pdf=Path(study['folder'])/study['pdf']
            assert (R/renewal/pdf).read_bytes()==(R/'site/records'/pdf).read_bytes(),pdf
    supplement=R/'papers/memory-2026-12-23'
    for folder in ('Inside-Protocol','Inside-Pace','Inside-Store','Inside-Delay','Inside-Absorption'):
        run(str(supplement/folder/'verify.py'),'--portable')
    for line in (supplement/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        digest,name=line.split('  ',1)
        assert hashlib.sha256((supplement/name).read_bytes()).hexdigest()==digest,name
    assert (supplement/'Inside-Pace/Invisible-swap.pdf').read_bytes()==(R/'site/records/Inside-Pace/Invisible-swap.pdf').read_bytes()
    source=supplement/'Inside-Absorption'
    assert (source/'Internal-record.pdf').read_bytes()==(R/'site/records/Inside-Absorption/Internal-record.pdf').read_bytes()
    import zipfile
    with zipfile.ZipFile(supplement/'downloads/Bounded-Observer-Inside-Absorption.zip') as archive:
        expected={p.relative_to(supplement).as_posix() for p in source.rglob('*') if p.is_file()}
        assert set(archive.namelist())==expected and len(archive.namelist())==len(expected)
        for path in expected:
            assert archive.read(path)==(supplement/path).read_bytes(),path
    run('site/check_links.py')
    print('Release checks passed. Lean kernel builds and hosted deployment are separate workflows.')
if __name__=='__main__':validate()
