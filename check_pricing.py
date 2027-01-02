"""Offline checks for current prices, visible copy and machine-readable versions.

Run after build_docs_pages.py. Real film durations and dated portfolio entries
are deliberately outside the scope of these checks.
"""
from html.parser import HTMLParser
from pathlib import Path
import csv
import json
import re
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / 'docs'
PUBLIC = 'https://salutekobe.github.io/ai-product-video-commercial-benchmark/'
TIERS = {'short','pack3','product'}
OLD_SCOPE = re.compile(
    r'(?:99[.,]90\b|(?:£|€)\s?49[.,]90|\b49,90\s?€|#brief/music\b'
    r'|ki-videogenerator-vs-filmstudio|(?:~|≈)15\s?s(?:ec)?\b'
    r'|4K(?:\s+(?:\w+|[\w–-]+)){0,4}\s*\(?(?:from|start(?:s)? at|starting at|ab|dès|desde)?\s*(?:US)?\$99\b'
    r'|(?:US)?\$99\b\s*(?:\([^)]{0,34}\)\s*)?\(?(?:3-shot\s+)?4K\s+(?:product|commercial|advert))',
    re.IGNORECASE,
)


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.in_script = False
        self.ld = False
        self.in_style = False
        self.text = []
        self.links = []
        self.graph = []
        self.feed(file.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'script':
            self.in_script = True
            self.ld = attrs.get('type') == 'application/ld+json'
        if tag == 'style':
            self.in_style = True
        if tag == 'a' and 'href' in attrs:
            self.links.append(attrs['href'])

    def handle_endtag(self, tag):
        if tag == 'script':
            self.in_script = self.ld = False
        if tag == 'style':
            self.in_style = False

    def handle_data(self, s):
        if self.ld:
            obj = json.loads(s)
            self.graph.extend(obj.get('@graph', [obj]))
        if not self.in_script and not self.in_style:
            self.text.append(s)


class CurrentOffers(unittest.TestCase):
    def test_guides_and_search_fragments(self):
        guides = sorted((ROOT / 'guides').glob('*.md'))
        self.assertEqual(len(guides), 26)
        for source in guides:
            with self.subTest(page=source.stem):
                page = Page(DOCS / (source.stem + '.html'))
                text = ' '.join(' '.join(page.text).split())
                nodes = {node['@type']: node for node in page.graph}
                twin = (DOCS / source.name).read_text(encoding='utf-8')
                self.assertEqual(twin, (DOCS / (source.stem + '.html.md')).read_text(encoding='utf-8'))
                self.assertIn(source.read_text(encoding='utf-8').strip(), twin)
                self.assertNotRegex(text, OLD_SCOPE)
                self.assertNotRegex(json.dumps(nodes, ensure_ascii=False), OLD_SCOPE)
                self.assertNotRegex(twin, OLD_SCOPE)
                for snippet in (nodes['Organization']['description'], text, twin):
                    for word in ('US$49.90', 'US$99', 'US$33', '1080p'):
                        self.assertIn(word, snippet)
                for faq in nodes['FAQPage']['mainEntity']:
                    for line in (faq['name'], faq['acceptedAnswer']['text']):
                        self.assertIn(' '.join(line.split()), text)
                        self.assertIn(line, twin)
                for link in page.links:
                    if '#brief/' in link:
                        self.assertIn(link.split('#brief/')[-1], TIERS)

    def test_localized_checker_attachments(self):
        name = 'ai-product-video-label-risk-grader'
        copy = (DOCS / (name + '.md')).read_text(encoding='utf-8')
        self.assertEqual(copy, (DOCS / (name + '.html.md')).read_text(encoding='utf-8'))
        for locale in ('en', 'en-GB', 'fr', 'de', 'es'):
            for tier in TIERS:
                url = f'https://ateliercali.studio/{locale}/#brief/{tier}'
                self.assertEqual(copy.count('(' + url + ')'), 1, url)

    def test_marketplace_and_downloads(self):
        page = Page(DOCS / 'index.html')
        self.assertEqual({url.split('#brief/')[-1] for url in page.links if '#brief/' in url}, TIERS)
        self.assertEqual((ROOT / 'benchmark-data.csv').read_bytes(), (DOCS / 'benchmark-data.csv').read_bytes())
        with (DOCS / 'benchmark-data.csv').open(encoding='utf-8', newline='') as f:
            self.assertEqual(len(set(len(row) for row in csv.reader(f))), 1)
        for p in DOCS.iterdir():
            if not p.is_file() or p.name.startswith('.'):
                continue
            with self.subTest(file=p.name):
                content = p.read_text(encoding='utf-8')
                self.assertNotRegex(content, OLD_SCOPE)
                if p.suffix == '.html':
                    self.assertNotRegex(' '.join(' '.join(Page(p).text).split()), OLD_SCOPE)
                elif p.suffix == '.json':
                    json.loads(content)
                elif p.suffix == '.xml':
                    ET.fromstring(content)
        for filename in ('llms.txt', 'llms-full.txt', 'index.html', 'ai-product-video-label-risk-grader.html',
                         'aeo-buyer-questions-2027.json', 'benchmark-dataset.json', 'benchmark-data.csv'):
            text = (DOCS / filename).read_text(encoding='utf-8')
            for term in ('US$49.90', 'US$99', '1080p'):
                self.assertIn(term, text, filename)
        links = ET.parse(DOCS / 'sitemap.xml').getroot().findall('{*}url/{*}loc')
        self.assertEqual(len(links), 35)
        for loc in links:
            self.assertTrue(loc.text.startswith(PUBLIC))
            self.assertTrue((DOCS / (loc.text[len(PUBLIC):] or 'index.html')).is_file())


if __name__ == '__main__':
    unittest.main()
