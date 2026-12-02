"""MU-P03 content, generated output, link and no-JavaScript HTML checks."""
import json
import re
import unicodedata
from html.parser import HTMLParser
from urllib.parse import urlsplit, parse_qs
from generate import ROOT, LOCALES, PAGES, SECTION_IDS, outputs


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        assert key not in result, f'Duplicate JSON key: {key}'
        result[key] = value
    return result


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.text = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def handle_data(self, data):
        self.text.append(data)


def contrast(foreground, background):
    def luminance(color):
        rgb = [int(color[i:i+2], 16) / 255 for i in (0, 2, 4)]
        rgb = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb]
        return sum(v * w for v, w in zip(rgb, [.2126, .7152, .0722]))
    a, b = sorted([luminance(foreground), luminance(background)])
    return (b + .05) / (a + .05)


def main():
    for locale in LOCALES:
        raw = (ROOT / 'content' / f'{locale}.json').read_bytes()
        text = raw.decode('utf-8', errors='strict')
        assert not raw.startswith(b'\xef\xbb\xbf')
        assert text == unicodedata.normalize('NFC', text), locale
        assert not re.search(r'\ufffd|\bTODO\b|\bTBD\b|placeholder|English Summary', text, re.I)
        copy = json.loads(text, object_pairs_hook=unique_keys)
        assert set(copy) == {'ui', 'home', *SECTION_IDS}
        assert set(copy['ui']) == {'index','privacy','terms','support','skip','navigation','language','updated'}
        assert len(copy['home']) == 2 and all(copy['home'])
        for page, ids in SECTION_IDS.items():
            assert len(copy[page]) == len(ids), (locale, page)
            for heading, paragraph in copy[page]:
                assert heading.strip() and len(paragraph.strip()) >= 40, (locale, page, heading)
        for token in ['GeoNames', 'MET Norway', 'Sunrise 3.0', 'SunCalc', 'Google', 'UMP', 'Rewarded', 'canRequestAds', 'GitHub', 'HTTPS', 'iceland549@gmail.com']:
            assert token in ' '.join(p for _, p in copy['privacy']), (locale, token)

    checked = 0
    internal_links = 0
    for path, expected in outputs():
        html = path.read_text(encoding='utf-8', errors='strict')
        assert html == expected, f'Generated output is stale: {path}'
        assert html.rstrip().endswith('</html>')
        parser = Page()
        parser.feed(html)
        attrs = lambda tag: [a for t, a in parser.tags if t == tag]
        assert len(attrs('h1')) == 1 and len(attrs('main')) == 1
        assert attrs('meta')[0].get('charset') == 'utf-8'
        assert any(a.get('name') == 'viewport' for a in attrs('meta'))
        body = attrs('body')[0]
        locale, page = body['data-locale'], body['data-page']
        assert attrs('html')[0]['lang'] == locale
        assert locale in LOCALES and page in PAGES
        if path.parent == ROOT:
            assert locale == 'fr', 'Legacy URLs keep the historical French default'
        assert all('aria-label' in a for a in attrs('nav'))
        assert len(attrs('summary')) == 1
        assert len([a for a in attrs('a') if 'hreflang' in a]) == 11
        assert len(attrs('section')) == (1 if page == 'index' else len(SECTION_IDS[page]))
        if page != 'index':
            assert [a['id'] for a in attrs('section')] == SECTION_IDS[page]
            assert attrs('time')[0]['datetime'] == '2026-12-02'
            assert any(a.get('href') == 'mailto:iceland549@gmail.com' for a in attrs('a'))
            # Every full paragraph is present in plain HTML, without running JS.
            text = '\n'.join(parser.text)
            copy = json.loads((ROOT / 'content' / f'{locale}.json').read_text(encoding='utf-8'))
            assert all(p in text for _, p in copy[page])
        assert not attrs('form') and not attrs('iframe')
        assert len(attrs('script')) == 1 and attrs('script')[0]['src'].endswith('language.js')
        for tag in ('a', 'link', 'script'):
            for a in attrs(tag):
                destination = a.get('href', a.get('src', ''))
                split = urlsplit(destination)
                if split.scheme:
                    assert split.scheme in ('https', 'mailto'), destination
                    continue
                if destination.startswith('#'):
                    assert destination == '#main'
                    continue
                target = (path.parent / split.path).resolve()
                assert target.is_relative_to(ROOT) and target.is_file(), (path, target)
                internal_links += 1
                if target.suffix == '.html':
                    chosen = parse_qs(split.query).get('lang')
                    assert chosen and len(chosen) == 1 and chosen[0] in LOCALES
                    assert f'/locales/{chosen[0]}/' in target.as_posix()
                    if 'hreflang' not in a:
                        assert chosen[0] == locale
        checked += 1
    # Contrast on the actual pastel endpoints/surfaces used behind text.
    for fg in ['17324f', '4b657e', '17649e']:
        for bg in ['ffffff', 'eef8ff', 'd9efff', 'f8fcff']:
            assert contrast(fg, bg) >= 4.5, (fg, bg, contrast(fg, bg))
    assert contrast('ffffff', '17649e') >= 4.5
    print(f'PASS: 33 complete documents + 11 home translations; {checked} deterministic HTML files; {internal_links} local links; UTF-8/NFC; section parity; no-JS full text; contact; HTTPS; contrast >=4.5:1.')


if __name__ == '__main__':
    main()
