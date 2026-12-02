/* Test the actual browser enhancement with fixed datasets and URL inputs. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const script = fs.readFileSync(path.join(__dirname, '..', 'language.js'), 'utf8');
const locales = ['fr', 'en', 'ja', 'ko', 'de', 'es-419', 'pt-BR', 'id', 'vi', 'hi', 'th'];
let cases = 0;
function navigate(page, query, current = 'fr', nested = false) {
  let destination;
  const href = `https://iceland549.github.io/mochi-sky-site/${nested ? `locales/${current}/` : ''}${page}.html${query}`;
  vm.runInNewContext(script, {
    URL, URLSearchParams,
    window: { location: { search: query, href, replace: value => { destination = value; } } },
    document: { body: { dataset: { page, root: nested ? '../../' : './', locale: current } } },
  });
  cases++;
  return destination ?? href;
}
for (const page of ['index', 'privacy', 'terms', 'support']) {
  assert.equal(navigate(page, ''), `https://iceland549.github.io/mochi-sky-site/${page}.html`);
  for (const locale of locales) {
    const url = new URL(navigate(page, `?lang=${encodeURIComponent(locale)}`));
    assert.equal(url.origin, 'https://iceland549.github.io');
    assert.equal(url.search, `?lang=${locale}`);
    assert.equal(url.pathname, locale === 'fr' ? `/mochi-sky-site/${page}.html` : `/mochi-sky-site/locales/${locale}/${page}.html`);
    assert.equal(navigate(page, `?lang=${locale}`, locale, true), `https://iceland549.github.io/mochi-sky-site/locales/${locale}/${page}.html?lang=${locale}`);
  }
  for (const invalid of ['', 'auto', 'FR', 'es-MX', 'pt-br', 'zh', '../../privacy', 'fr&next=https://evil.example', '<script>alert(1)</script>', 'https://evil.example']) {
    const url = new URL(navigate(page, `?lang=${encodeURIComponent(invalid)}`));
    assert.equal(url.href, `https://iceland549.github.io/mochi-sky-site/locales/en/${page}.html?lang=en`);
  }
  assert.equal(navigate(page, '?lang=ja&lang=ko'), `https://iceland549.github.io/mochi-sky-site/locales/ja/${page}.html?lang=ja`);
  assert.equal(navigate(page, '?lang=th', 'ja', true), `https://iceland549.github.io/mochi-sky-site/locales/th/${page}.html?lang=th`);
}
console.log(`PASS: ${cases} language routing cases; bare French; 11 locales; unknown English; nested navigation; no open redirect or parameter injection.`);
