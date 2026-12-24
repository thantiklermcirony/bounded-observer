"""Verify the research register, internal destinations and current public companions."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

B = Path(__file__).resolve().parent
R = B.parents[1]
S = R / 'site'
WEB = 'https://thantiklermcirony.github.io/bounded-observer/'
REPO = 'https://github.com/thantiklermcirony/bounded-observer/blob/main/'


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links = []
        self.ids = []
        self.feed(text)

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        self.links.extend(attrs[key] for key in ('href', 'src') if key in attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])


def destination(link, parent):
    if link.startswith(REPO):
        parent, link = R, link[len(REPO):]
    elif link.startswith(WEB):
        parent, link = S, link[len(WEB):]
    elif urlsplit(link).scheme or link.startswith(('#', '//')):
        return
    path = urlsplit(link)
    dest = (parent / unquote(path.path)).resolve()
    assert dest.is_relative_to(R) and dest.exists(), (parent, link)
    if dest.suffix == '.html' and path.fragment:
        assert unquote(path.fragment) in Page(dest.read_text(encoding='utf8')).ids, link


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sync', action='store_true', help='Refresh the public JSON before checking.')
    args = parser.parse_args()
    raw = (B / 'questions.json').read_text(encoding='utf8')
    data = json.loads(raw)
    mirror = S / 'ida-research.json'
    if args.sync:
        mirror.write_text(raw, encoding='utf8', newline='\n')
    assert mirror.read_text(encoding='utf8') == raw, 'Run with --sync, then commit both copies'
    ids = set()
    for item in data['questions']:
        assert re.fullmatch(r'IDA-[A-Z]+', item['id']) and item['id'] not in ids
        ids.add(item['id'])
        for key in ('status', 'question', 'available_record', 'comparison', 'outcome', 'interpretation', 'sources'):
            assert item[key], (item['id'], key)
        assert item['status'] in {'untested hypothesis', 'conditional theorem', 'simulation only',
                                  'exact counterexample', 'software counterexample'}
        for link in item['sources']:
            assert link.startswith(REPO)
            destination(link, B)
    edition = json.loads((B / 'releases' / (data['edition'] + '.json')).read_text(encoding='utf8'))
    for key in ('entry', 'registry', 'methods', 'proofs', 'evidence', 'brief'):
        destination(edition[key], R)
    for key in ('page', 'brief', 'replication', 'source', 'proofs', 'negative_results'):
        destination(data[key], B)
    for doc in [*B.glob('*.md'), *(R / 'observatory/ida').glob('*.md'), R / 'proofs/ida/README.md']:
        for link in re.findall(r'\]\(([^)\s]+)\)', doc.read_text(encoding='utf8')):
            destination(link, doc.parent)
    for name in ('ida.html', 'ida-return.html', 'ida-lab.html'):
        text = (S / name).read_text(encoding='utf8')
        html = Page(text)
        assert len(html.ids) == len(set(html.ids)), name
        assert not re.search('@(?:web|repo|doc)', text)
        for link in html.links:
            if link.startswith('#'):
                assert link[1:] in html.ids, link
            else:
                destination(link, S)
    assert (S / 'ida-brief.pdf').read_bytes().startswith(b'%PDF-')
    print(f'IDA checked {len(ids)} research questions, supporting files and three pages.')


if __name__ == '__main__':
    main()
