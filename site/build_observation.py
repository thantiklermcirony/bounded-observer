"""Refresh marked reading panels after importing the release and rebuilding proofs.

    python site/build_observation.py
    python site/build_observation.py --check
    python site/build_observation.py --profile ../profile/README.md

The optional profile is a separate repository. No network access or Git operations.
"""
import argparse
import posixpath
import runpy
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
import discovery as d
import observation as obs

START = '<!-- observation:begin -->'
END = '<!-- observation:end -->'


def panel(profile, total):
    src = d.PAGE_OF if profile else ''
    root = src + obs.READ
    original = src + obs.ROOT
    site = d.BASE
    chart = (d.RAW if profile else '')+'site/media/r112-ranges.svg'
    page = site+'records/Inside-R112/index.html'
    proof = src+'proofs/observation.md'
    proof_label = f'{total:,} Lean statements' if total is not None else 'Lean statements'
    short = f'''## Do both waves slow down?

**R116** compares two laws that give the same speed for one signal in every direction. Bring in a second signal. In one law the two stay together. In the other the relationship between them can change. A yes-or-no comparison on two copies reveals the difference.

In three spatial dimensions, **six directions suffice** to test whether all the wave modes in the model share a propagation cone at one background. Five can miss a difference. If the test passes across an open range of gradients, a regular first-gradient action for two or more scalar fields is locally determined by its response through order four. The argument allows a nonlinear law in which the signals slow together.

Lean checks the central fifth-order calculation. The full classification has a written proof. The need for this particular record to survive perfectly remains an assumption.

[**Try R116**]({site}records/Inside-R116/index.html) · [Guide]({root}R116.md) · [Six directions]({root}Inside-R116/Six/README.md) · [Classification]({root}Inside-R116/Material/README.md) · [What Lean checked]({root}Inside-R116/Material/Kernel.md) · [Replay]({original}Inside-R116/Checks.md)

### Can a different world give the same answers?

**R115** asks whether a perfect record of expansion could identify the force behind a wave. In the model an elastic material can change its response so that all three dimensions of the room stretch in exactly the same way under two different interactions.

Repeat the experiment with the **same material and energy** but different wavelengths. The difference between the two histories reveals the interaction under the specified launch conditions. A second test uses the wave equation directly. In the simulation, leaving a mass term out gives a strength of 3.31563. Including it recovers 6 and predicts a measurement reserved for checking the answer.

[**Try R115**]({site}records/Inside-R115/index.html) · [Plain-language guide]({root}R115.md) · [One history]({root}Inside-R115/Elastic/README.md) · [Two launches]({root}Inside-R115/Twins/README.md) · [Local test]({root}Inside-R115/Weak/README.md) · [Verification]({original}Inside-R115/Checks.md)

### What changed from the earlier model?

[**R114**]({site}records/Inside-R114/index.html) counted the early readings needed to distinguish competing wave spectra with a calibrated family of materials. [**R113**]({site}records/Inside-R113/index.html) showed how splitting a clock can reveal its own influence while preserving mean stress. R115 allows the pressure law itself to be unknown. In that wider family, any fixed finite set of the direct volume and stretch readings can have an exact rival.

**R111** studies two laws of matter. When fields vary only in time and along one spatial axis, the extra interaction drops out of the equations. Repeat any of those experiments with a better clock and the laws still agree. [Send a wave across that axis]({root}Inside-R111/Across/README.md) and the predicted speeds separate.

**R112** shows how even a perfect measurement can give the right number for the wrong reason. Two different laws give exactly the same final separation of two marks if we change how fast the expansion started. [Measure the same marks once earlier]({site}records/Inside-R112/Meter/index.html) and the two measurements together identify both unknowns throughout the specified model family.

A separate calculation includes a gravitating receiver that reads the wave itself. During the chosen interval, even a measurement offset of ±0.0004 leaves one reading above 0.0103 and the other below.

[![R112 · Model field with offset. At coupling 12 the range is 0.0076 to 0.0098. At coupling zero the range is 0.0108 to 0.0130.]({chart})]({page})

The detector uses these conservative bounds over proper times 0.555 to 0.565 in model units. The interactive plot uses tighter bounds. They assume a prescribed wave train, classical gravity and an ideal receiver whose mean energy enters the equations. Choosing between the laws in nature still requires an experiment.

[**Try R112**]({page}) · [Two ruler readings]({site}records/Inside-R112/Meter/index.html) · [Inverse proof]({root}Inside-R112/Meter/README.md) · [Short guide]({root}R112.md) · [Full study]({root}Inside-R112/README.md) · [Receiver]({root}Inside-R112/Receiver/README.md) · [R112 source]({original}Inside-R112/README.md) · [R111 blind spot]({root}Inside-R111/README.md) · [Directional test]({site}records/Inside-R111/index.html)

[**{obs.SPAN} in order**]({root}README.md) · [All demonstrations]({site}records.html#observation) · [{proof_label}]({proof}) · [Reproduce the checks]({original}CHECKS.md) · [Download the collection]({obs.DOWNLOAD})'''
    if profile:
        return short
    lines = [short, '', '<details>', f'<summary>Open the guide, mathematics and demonstration for each study from R102 through R{obs.LAST}</summary>',
             '', '| Guide | Question | Explore |', '|---|---|---|']
    for study in obs.ENTRIES:
        code, folder = study['code'], study['folder']
        lines.append(f"| [{code}]({root}{code}.md) | [{study['title']}]({root}{folder}/README.md) | [Try it]({site}records/{folder}/index.html) · [Files]({original}{folder}/) |")
        if code=='R110':
            lines.append(f'| After R110 | [Can two readings replace a prediction?]({root}Next-observation/README.md) | [Lean]({original}Next-observation/Window.lean) |')
    lines.extend(['', 'The Lean statements cover individual steps. Each paper identifies its written arguments, computational checks and remaining assumptions.', '', '</details>'])
    return '\n'.join(lines)


def update(target, profile, total, check):
    raw = target.read_text(encoding='utf8')
    if raw.count(START)!=1 or raw.count(END)!=1 or raw.index(START)>raw.index(END):
        raise ValueError(f'Expected exactly one observation panel in {target}')
    before, after = raw.split(START)[0], raw.split(END)[1]
    before, count = re.subn(r'Ongoing research through R[0-9]+',f'Ongoing research through R{obs.LAST}',before)
    if count!=1:
        raise ValueError(f'Check edition heading in {target}')
    text = before + START + '\n' + panel(profile,total) + '\n' + END + after
    if text!=raw:
        if check:
            raise SystemExit(f'Refresh the observation links in {target}')
        target.write_text(text, encoding='utf8', newline='\n')
        print(f'Updated {target}')


def readings(check):
    """Render GitHub math without changing the checksummed paper files."""
    source = d.ROOT/obs.ROOT
    live = d.ROOT/obs.READ
    render = runpy.run_path(str(d.ROOT/'.github/scripts/formulas.py'))['to_github']
    def view(part):
        return 'Series.md' if re.fullmatch(r'R102-R[0-9]+\.md',part) else obs.original(part)
    expected = set()
    for path in sorted(source.rglob('*.md')):
        part = path.relative_to(source).as_posix()
        if obs.original(part)!=part:
            if (source/obs.original(part)).read_bytes()!=path.read_bytes():
                raise ValueError('Reused text changed '+part)
            continue
        target = live/view(part)
        if target in expected:
            raise ValueError('Conflicting reading copies for '+part)
        expected.add(target)
        folder = posixpath.dirname(obs.READ+part)

        def relative(entry):
            return posixpath.relpath(entry,folder)

        def link(m):
            url=m[1]
            if url.startswith(('#','http:','https:','mailto:')) or '\\' in url:
                return m[0]
            name,sep,anchor=url.partition('#')
            entry=posixpath.normpath(posixpath.join(posixpath.dirname(part),name))
            if not (source/entry).exists():
                raise ValueError('Missing link '+part+' '+entry)
            if entry.endswith('.md'):
                dest=relative(obs.READ+view(entry))
            elif entry.endswith('.html') and entry.startswith('Inside-R'):
                dest=d.BASE+'records/'+obs.original(entry)
            else:
                dest=relative(obs.ROOT+entry)
            return ']('+dest+sep+anchor+')'

        text=re.sub(r'\]\(([^)\s]+)\)',link,path.read_text('utf-8-sig'))
        guide=relative(obs.READ+'README.md')
        research=relative(obs.ROOT+part)
        head='' if part=='README.md' else f'[All studies]({guide}) · '
        text=head+f'[Original source]({research}) · [Interactive collection]({d.BASE}records.html#observation)\n\n'+text
        for _ in range(3):
            converted=render(text)
            if text==converted:
                break
            text=converted
        if text!=render(text):
            raise ValueError('Unstable math formatting '+part)
        if not target.is_file() or target.read_text('utf8')!=text:
            if check:
                raise ValueError('Rebuild reading copy '+part)
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(text,encoding='utf8',newline='\n')
    extra=set(live.rglob('*.md'))-expected
    if extra:
        raise ValueError('Review stale reading copies '+str(sorted(extra)))
    print(len(expected),'GitHub formula views matched to the observation release.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--profile',type=Path)
    args=parser.parse_args()
    obs.check()
    readings(args.check)
    index=json.loads((d.ROOT/'proofs/index.json').read_text('utf8'))
    proofs=[t for t in index['theorems'] if t['library']=='observation' and not t['private']]
    if not all(any('/'+s['folder']+'/' in t['path'] for t in proofs) for s in obs.ENTRIES+[obs.NEXT]):
        raise ValueError('Missing observation proof sources. Rebuild proofs/build_index.py first.')
    update(d.ROOT/'README.md',False,len(proofs),args.check)
    if args.profile:
        update(args.profile,True,len(proofs),args.check)


if __name__=='__main__':
    main()
