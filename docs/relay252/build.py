"""Render and verify GitHub reading copies of the R298–R308 Markdown sources.

Run python -B docs/relay252/build.py to regenerate or add --check to compare.
The archived release is read only. Only the standard library is needed.
"""
from hashlib import sha256
from pathlib import Path
import argparse
import posixpath
import re
import runpy


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = ROOT / 'papers/relay-2026-12-28'
SITE = 'https://thantiklermcirony.github.io/bounded-observer/records/'
NUMBERS = range(298, 309)
LINK = re.compile(r'\]\(([^)\s]+)\)')


def relative(path, directory):
    return posixpath.relpath(path.relative_to(ROOT).as_posix(),
                             directory.relative_to(ROOT).as_posix())


def inventory():
    """Check the precise scope against the release inventory before routing."""
    manifest = {}
    for line in (SOURCE / 'COLLECTION-SHA256SUMS.txt').read_text('ascii').splitlines():
        digest, path = line.split('  ', 1)
        if path in manifest:
            raise ValueError('Duplicate source entry ' + path)
        manifest[path] = digest
    pages = set()
    for n in NUMBERS:
        prefix = f'Inside-R{n}/'
        originals = {name for name in manifest if name.startswith(prefix) and name.endswith('.md')}
        actual = {p.relative_to(SOURCE).as_posix() for p in (SOURCE / prefix).rglob('*.md')}
        if originals != actual or prefix+'README.md' not in originals:
            raise ValueError(f'Unexpected Markdown source set for R{n}')
        pages.update(originals)
        pages.add(f'R{n}.md')
    if len(pages) != 111:
        raise ValueError('Unexpected R298–R308 reading inventory')
    for part in sorted(pages):
        path = SOURCE / part
        if path.is_symlink() or sha256(path.read_bytes()).hexdigest() != manifest.get(part):
            raise ValueError('Archived source mismatch ' + part)
    return manifest, pages


def render(part, pages, manifest):
    original = SOURCE / part
    folder = (HERE / part).parent
    def link(match):
        url = match[1]
        if url.startswith(('https://', 'http://', '#', 'mailto:')):
            return match[0]
        path, sep, anchor = url.partition('#')
        source = posixpath.normpath(posixpath.join(posixpath.dirname(part), path))
        if source not in manifest or not (SOURCE / source).is_file():
            raise ValueError(f'Missing source link in {part} to {url}')
        if source in pages:
            target = relative(HERE / source, folder)
        elif source.endswith('/index.html'):
            target = SITE + source
        else:
            target = relative(SOURCE / source, folder)
        return '](' + target + sep + anchor + ')'

    text = LINK.sub(link, original.read_text('utf-8-sig'))
    number = re.match(r'(?:Inside-)?R(\d+)', part)[1]
    menu = [f'[Reading edition]({relative(HERE / "README.md", folder)})']
    if '/' in part:
        menu.append(f'[R{number} overview](../R{number}.md)')
    menu.extend([f'[Original source]({relative(original, folder)})',
                 f'[Experiment]({SITE}Inside-R{number}/index.html)'])
    return ' · '.join(menu) + '\n\n' + text


def index():
    lines = [
        '# R298–R308 · Reading the mathematics on GitHub', '',
        'Daniel John Murray · Bounded Observer · Research in progress', '',
        '[All 57 studies](../../papers/relay-2026-12-28/README.md) · '
        '[Archive checks](../../papers/relay-2026-12-28/CHECKS.md) · [Generator](build.py)', '',
        'These reading copies format the equations for GitHub. Each page links back to its archived source. '
        'The code, proofs, data and replay logs remain in the dated collection.', '',
        '| Study | Question | Papers and evidence |', '|---|---|---|'
    ]
    for n in NUMBERS:
        heading = (SOURCE / f'R{n}.md').read_text('utf-8-sig').splitlines()[0]
        title = re.sub(r'^# (?:R\d+ · )?', '', heading)
        lines.append(f'| [R{n}](R{n}.md) | {title} | [Papers](Inside-R{n}/README.md) · '
                     f'[Checks](Inside-R{n}/Checks.md) · [Experiment]({SITE}Inside-R{n}/index.html) |')
    return '\n'.join(lines) + '\n'


def build(convert, write=False):
    """Return an exact source-to-view map only after verifying every view."""
    manifest, pages = inventory()
    expected = {part: render(part, pages, manifest) for part in sorted(pages)}
    expected['README.md'] = index()
    actual = {p.relative_to(HERE).as_posix() for p in HERE.rglob('*.md')}
    if actual - expected.keys():
        raise ValueError('Unexpected reading pages ' + str(sorted(actual - expected.keys())))
    changed = []
    for part, raw in expected.items():
        target = HERE / part
        if target.resolve() != target:
            raise ValueError('Unsafe reading path ' + part)
        text = convert(raw)
        if text != convert(text):
            raise ValueError('Unstable formula conversion ' + part)
        for url in LINK.findall(text):
            if url.startswith(('https://', 'http://', '#', 'mailto:')):
                continue
            dest = (target.parent / url.split('#')[0]).resolve()
            if dest == HERE / 'build.py' and dest.is_file():
                continue
            if (dest.is_relative_to(HERE) and dest.relative_to(HERE).as_posix() in expected):
                continue
            if not dest.is_relative_to(SOURCE) or not dest.is_file():
                raise ValueError(f'Broken reading link in {part} to {url}')
        if not target.is_file() or target.read_text('utf8') != text:
            if write:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(text.encode('utf8'))
            else:
                changed.append(part)
    if changed:
        raise SystemExit('Run python -B docs/relay252/build.py to refresh ' + ', '.join(changed))
    print(f'R298–R308 reading edition verified. {len(pages)} archived pages and one index.')
    return {(SOURCE / p).relative_to(ROOT).as_posix(): (HERE / p).relative_to(ROOT).as_posix()
            for p in pages}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    formatter = runpy.run_path(str(ROOT / '.github/scripts/formulas.py'))['to_github']
    build(formatter, write=not args.check)
