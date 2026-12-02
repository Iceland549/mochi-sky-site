"""Generate the committed, dependency-free HTML. Run from any directory."""
from pathlib import Path
import json
from html import escape

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ['fr', 'en', 'ja', 'ko', 'de', 'es-419', 'pt-BR', 'id', 'vi', 'hi', 'th']
AUTONYMS = ['Français', 'English', '日本語', '한국어', 'Deutsch', 'Español (Latinoamérica)', 'Português (Brasil)', 'Bahasa Indonesia', 'Tiếng Việt', 'हिन्दी', 'ไทย']
PAGES = ['index', 'privacy', 'terms', 'support']
SECTION_IDS = {
    'privacy': ['publisher', 'cities', 'weather', 'local', 'notifications', 'widgets', 'ads', 'universe', 'website-support', 'retention', 'rights', 'children-security'],
    'terms': ['scope', 'weather-limits', 'availability', 'acceptable-use', 'rights-licenses', 'ads-events', 'consumer-rights', 'changes-contact'],
    'support': ['contact', 'location', 'weather', 'notifications', 'widgets', 'language-units', 'events', 'ads', 'data'],
}
SOURCES = [
    ('MET Norway', 'https://api.met.no/'),
    ('MET Norway · CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/'),
    ('GeoNames', 'https://www.geonames.org/export/'),
    ('Google', 'https://policies.google.com/privacy'),
    ('GitHub', 'https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement'),
]


def render(locale, page, root):
    copy = json.loads((ROOT / 'content' / f'{locale}.json').read_text(encoding='utf-8'))
    ui = copy['ui']
    link = lambda kind, lang=locale: f'{root}locales/{lang}/{kind}.html?lang={lang}'
    nav = '\n'.join(f'<a href="{link(kind)}"' + (' aria-current="page"' if kind == page else '') + f'>{escape(ui[kind])}</a>' for kind in PAGES)
    languages = '\n'.join(f'<a href="{link(page, lang)}" lang="{lang}" hreflang="{lang}"' + (' aria-current="true"' if lang == locale else '') + f'>{escape(name)}</a>' for lang, name in zip(LOCALES, AUTONYMS))
    if page == 'index':
        body = f'<section class="hero"><h1>{escape(copy["home"][0])}</h1><p>{escape(copy["home"][1])}</p><div class="actions">' + ''.join(f'<a class="button button-secondary" href="{link(kind)}">{escape(ui[kind])}</a>' for kind in PAGES[1:]) + '</div></section>'
    else:
        sections = '\n'.join(f'<section id="{sid}"><h2>{i}. {escape(title)}</h2><p>{escape(paragraph)}</p></section>' for i, (sid, (title, paragraph)) in enumerate(zip(SECTION_IDS[page], copy[page]), 1))
        sources = '<ul class="sources">' + ''.join(f'<li><a href="{url}" rel="noopener noreferrer">{escape(label)}</a></li>' for label, url in SOURCES) + '</ul>' if page in ('privacy', 'terms') else ''
        body = f'<article><h1>{escape(ui[page])}</h1><p class="document-version">{escape(ui["updated"])} <time datetime="2026-12-02">2026-12-02</time> · MU-P03 V1</p>{sections}{sources}<p class="contact-box"><a href="mailto:iceland549@gmail.com">iceland549@gmail.com</a></p></article>'
    return f'''<!doctype html>
<html lang="{locale}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light">
  <meta name="referrer" content="no-referrer">
  <meta name="description" content="{escape(ui[page])} — Mochi Sky">
  <title>{escape(ui[page])} — Mochi Sky</title>
  <link rel="stylesheet" href="{root}style.css">
  <script src="{root}language.js" defer></script>
</head>
<body data-locale="{locale}" data-page="{page}" data-root="{root}">
  <a class="skip-link" href="#main">{escape(ui['skip'])}</a>
  <header class="site-header"><div class="container">
    <p class="brand">Mochi Sky</p>
    <nav aria-label="{escape(ui['navigation'])}">{nav}</nav>
  </div></header>
  <div class="container language-picker"><details>
    <summary>{escape(ui['language'])} · {escape(AUTONYMS[LOCALES.index(locale)])}</summary>
    <nav aria-label="{escape(ui['language'])}" class="language-links">{languages}</nav>
  </details></div>
  <main id="main" tabindex="-1" class="container page {'legal-page' if page != 'index' else ''}">{body}</main>
  <footer class="site-footer"><div class="container"><p>© 2026 Denis Chau — Mochi Sky</p></div></footer>
</body>
</html>
'''


def outputs():
    for locale in LOCALES:
        for page in PAGES:
            yield ROOT / 'locales' / locale / f'{page}.html', render(locale, page, '../../')
    for page in PAGES:
        yield ROOT / f'{page}.html', render('fr', page, './')


if __name__ == '__main__':
    for path, html in outputs():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding='utf-8', newline='\n')
    print('Generated 44 localized pages and 4 French legacy URLs.')
