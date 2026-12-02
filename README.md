# Mochi Sky — site Web MU-P03

Site statique, sans dépendance, backend, tracker, cookie ajouté ni ressource distante chargée automatiquement. Textes éditoriaux du 2 décembre 2026 à valider juridiquement et linguistiquement avant publication. Aucun déploiement n’a été réalisé par Codex.

Les anciennes URL `index.html`, `privacy.html`, `support.html` restent en français. `terms.html` est ajouté. Le contrat APP est `https://iceland549.github.io/mochi-sky-site/{privacy|terms|support}.html?lang=<locale>`.

Langues : `fr`, `en`, `ja`, `ko`, `de`, `es-419`, `pt-BR`, `id`, `vi`, `hi`, `th`. Les sources complètes sont dans `content/<locale>.json`. Chaque document a les mêmes identifiants de section, version et date. Modifier la copie FR et réconcilier toutes les traductions avant de régénérer.

```powershell
python scripts/generate.py
python scripts/check.py
node scripts/check-language.cjs
node --check language.js
git diff --check
python -m http.server 8766 --bind 127.0.0.1
```

Le générateur fonctionne depuis n’importe quel répertoire. Les 44 HTML de `locales/` et les quatre pages racine sont committés par le propriétaire ; GitHub Pages n’a aucun générateur à exécuter. Ne pas modifier les HTML générés à la main. Python et Node sont uniquement des outils de maintenance, pas des dépendances du site.

`language.js` améliore les URL avec `?lang=` : onze valeurs exactes autorisées, inconnue ou vide vers EN, aucune détection automatique ni persistance. L’URL nue conserve FR. Chaque variante `locales/<locale>/<page>.html` est complète sans JavaScript. Si le script échoue sur une URL racine paramétrée, le document FR intégral reste lisible et le sélecteur natif propose de vrais liens vers toutes les variantes. Les liens de navigation conservent la langue. Les doublons `lang` utilisent la première valeur, suivant URLSearchParams.

Le sélecteur est un élément natif `details/summary`, utilisable au clavier et sans JS. UTF-8, balise `lang`, lien d’évitement, focus visible, retour à la ligne et police système sont conservés. Une vérification humaine au zoom navigateur réel 200 %, avec lecteur d’écran et sur appareils, reste dans la checklist du RESULT.

Avant commit/push : approuver les textes, confirmer identité/contact, bases juridiques, durées et transferts, audience, messages UMP et versions publiques. Le RESULT unique, la matrice factuelle et le dossier de revue par langue sont dans le dépôt APP, sous `docs/qa/` et `docs/privacy/`.

Confirmer **Settings > Pages**, la branche et le dossier réellement publiés ou le workflow Actions. `main` local et les URL publiques ne prouvent pas cette configuration. Ne modifier ni configuration GitHub Pages ni CI automatiquement. Publier le WEB puis vérifier en HTTPS les trois URL nues et leurs 33 variantes, et les pages statiques sans JS, avant de distribuer les liens APP. Le fichier `https://iceland549.github.io/app-ads.txt` reste à la racine du site développeur, hors de ce dépôt ; ne pas le déplacer ou le recopier comme substitut.

REMOTE WRITE: NONE — USER PUSH REQUIRED
