'use strict';

// HTML is complete without this enhancement. No browser-language guessing,
// third-party calls, cookies or persistence. Only fixed same-origin paths.
(() => {
  const locales = ['fr', 'en', 'ja', 'ko', 'de', 'es-419', 'pt-BR', 'id', 'vi', 'hi', 'th'];
  const pages = ['index', 'privacy', 'terms', 'support'];
  const params = new URLSearchParams(window.location.search);
  if (!params.has('lang')) return;
  const requested = params.get('lang');
  const locale = locales.includes(requested) ? requested : 'en';
  const { page, root, locale: currentLocale } = document.body.dataset;
  if (!pages.includes(page) || !['./', '../../'].includes(root) || locale === currentLocale) return;
  const target = new URL(`${root}locales/${locale}/${page}.html`, window.location.href);
  target.searchParams.set('lang', locale);
  window.location.replace(target.href);
})();
