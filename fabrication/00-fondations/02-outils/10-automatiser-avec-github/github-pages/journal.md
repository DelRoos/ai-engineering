# Journal — 0.2/github-pages

## Recherche — 2026-12-26

### Décisions
- Quatre pages de la doc de GitHub (présentation, création, source de publication, limites) étaient déjà dans `fabrication/pages/` : relues en entier. Ajoutées : dépannage 404, Jekyll, erreurs de construction, dépublication, historique des exécutions, README de `jekyll-relative-links` et `jekyll-readme-index`, MDN « What is a URL? », `urllib.parse` de Python.
- Docs de GitHub en anglais seulement (règle 18).
- Recherches lancées (WebSearch) : « GitHub Pages project site relative links base path… » et « publier un site statique avec GitHub Pages index.md déployer depuis une branche ».

### Écarté
- Forums (Jekyll Talk, discussions GitHub), dev.to, Pluralsight, Kinsta : sources secondaires, moins sûres que la doc.
- Billet « Relative links for GitHub Pages » (GitHub Blog, 2016) : lu, redondant avec le README du plugin, plus récent.
- Pages « Quickstart », HTTPS, thèmes, suppression du site, `http.server` : lues, non utilisées (hors périmètre ou inutiles à l'objectif).

### Doutes
- Contradiction dans la doc : « The source branch can be any branch » (source de publication) contre « must be the main or default branch » (dépannage 404, f38). La leçon n'utilise que `main`, valable dans les deux cas.
- La page 404 ne cite que `index.html` comme fichier d'entrée ; la page de création cite aussi `index.md` et `README.md` (f9), confirmés par `jekyll-readme-index` (f47). La leçon suit la page de création.

## Plan — 2026-12-26

### Décisions
- Ordre : site statique, chaîne push → workflow → site, adresse, publication (exemple 1), liens (exemple 2), limites et sécurité, deux erreurs 404.
- Exemple 1 fait par Awa avec `ton-pseudo` : le bloc peut être tapé sans viser le dépôt de Koffi (défaut 20).
- Exemple 2 en Python (`urljoin`) : montre le piège du `/` sans réseau, et le contrôle l'exécute.

### Écarté
- Aperçu local avec Jekyll : installation lourde (Ruby), hors du périmètre.
- Domaine personnalisé et workflow de publication personnalisé : une phrase pour le second, rien pour le premier (périmètre).

### Doutes
- aucun

## Rédaction — 2026-12-26

### Décisions
- Relevés : Git 2.54.0, 26 décembre 2026, pseudo-terminal (`script -q /dev/null`), dépôt nu local à la place de GitHub (règle 20). Chemin local remplacé par `github.com:ton-pseudo/kara-github-pages.git` dans la leçon et par `/home/awa/releve` dans `audits/releves/`. Scripts gardés dans `audits/releves/scripts/`.
- Rien n'a été publié sur GitHub (règle 19) : aucun écran, durée ni journal d'exécution n'est montré ; l'interface suit la doc.
- L'erreur montre `/contact.html`, pas `/contact.md` : le plugin ne documente que les liens relatifs vers des `.md` ; son effet sur `/contact.md` n'est pas dit dans le README. « À retenir » interdit simplement tout `/` au début.
- Jekyll reste sans gras (défini en une phrase) : deux termes nouveaux suffisent.
- Boutique en ligne : interdiction citée ; « présenter la coopérative… nous semble rester dans la règle » est notre lecture, écrite comme telle.

### Écarté
- La limite souple de 10 constructions par heure, le HTTPS automatique, les thèmes : pas nécessaires à l'objectif.
- Le nom exact du workflow de publication dans l'onglet « Actions » : aucune page lue ne le donne.

### Doutes
- Aspect réel du site (thème par défaut) non vérifié : la leçon n'en dit rien.
- Icône du menu près de « Your site is live at » absente du texte lu : la leçon dit « le menu à côté de ».
- La doc ne dit pas si « Save » lance tout de suite la première publication quand le push est antérieur. La leçon dit d'attendre, et l'erreur 404 donne la sortie (refaire un push s'il n'y a aucune exécution).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « GitHub en offre un, gratuit, pour tout dépôt public » | f2 |
| « Il prend les fichiers d'un dépôt et les publie… » | f1 |
| « GitHub Pages n'exécute pas Python… » | f15 |
| « Le script `commande.py` ne calculera donc… » | déduction de f15 |
| « Le dossier est soit la racine… soit `/docs` » | f22 |
| « Avec `/`, tous les fichiers statiques que tu pousses… » | f20 |
| « seul ce dossier devient le site » | déduction de f22 et f23 |
| « chaque push sur cette branche publie… » | f23 |
| « C'est un workflow GitHub Actions… » | f11 |
| « Il utilise Jekyll… » | f39, f14 |
| « Un fichier `prix.md` devient ainsi `prix.html` » | f17 (exemple transposé) |
| « Pour un site qui demande un autre outil que Jekyll… » | f30 |
| « GitHub Pages cherche `index.html`… premier niveau » | f9, f10 |
| « Le `README.md` sert d'accueil seulement si… » | f47 |
| « L'adresse d'un site de projet… » | f4 |
| « les pages gardent l'organisation de tes dossiers » | f16 |
| « Un dépôt nommé `<compte>.github.io`, en minuscules… » | f18 (et f3) |
| « Son adresse est alors… » | f52 |
| « Avec un compte gratuit, le dépôt du site doit être public » | f51 |
| « Si un dépôt doit rester privé, crée un second dépôt… » | conseil, déduction de f51 |
| Étapes « Settings » à « Save » | f24, f25, f26, f27, f28 |
| « jusqu'à 10 minutes après un push » | f13 |
| « le bouton « Visit site » ouvre ton site » | f12 |
| « L'onglet « Actions » montre l'exécution… » | f45 (onglet), f42 (exécution du site) |
| « GitHub t'envoie aussi un e-mail » | f41 |
| « remplace `.md` par `.html` dans les liens relatifs » | f46 |
| « Ce réglage est toujours actif » | f40 |
| « Le navigateur ajoute la partie qui manque… sommet du serveur » | f49, f48 |
| « `urljoin` reçoit l'adresse d'une page et un lien… » | f50 |
| « lisible par tout Internet » | f7 |
| « GitHub enregistre aussi l'adresse IP… » | f5 |
| « Une boutique en ligne n'est pas permise… carte » | f31, f32 |
| « Présenter la coopérative… nous semble… » | déduction, dite comme telle |
| « 1 Go au plus… 100 Go par mois » | f33, f34 |
| « « Unpublish site »… Tes fichiers restent » | f44, f43 |
| « La documentation ne dit pas si « Save »… » | constat sur les pages lues, dit comme tel |
| « Ce retrait n'est pas définitif… » | f53, f54 (« peut » : la doc ne dit pas si la source reste réglée) |
| « `git push` n'envoie rien : `Everything up-to-date` » | relevé du 26 décembre 2026 |
| « l'adresse e-mail de ton compte est confirmée » | f19 |
| « GitHub a peut-être une panne : regarde sa page d'état » | f37 |
| « `Index.html` ne marche pas » | f35 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| GitHub Pages | A | Pages | Service de GitHub qui publie en site statique les fichiers d'un dépôt, à l'adresse `https://<compte>.github.io/<depot>/` | « guit-heub pè-djiz » | 0.2 |
| site statique (le) | B | *static site* | Site fait de fichiers prêts d'avance (HTML, images), envoyés tels quels à tous les visiteurs, sans programme exécuté à chaque visite | « sta-tik saït » | 0.2 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`.

### Majeurs (tous appliqués)
- **« Aucune exécution ? »** : contrôle du réglage d'abord (source, branche, dossier, « Save »), puis un changement, un commit et un push ; l'e-mail vient en dernier. La leçon dit, après les clics de l'exemple 1, que la doc ne précise pas si « Save » lance la première publication. `Everything up-to-date` relevé.
- **Retrait du site** : ce n'est pas une suppression définitive, un nouveau commit poussé peut le remettre en ligne (f53, f54 ajoutés). Consigne ajoutée : enlever d'abord du dépôt ce qui ne doit plus être lu ; l'historique garde les anciennes versions (chapitre 6).
- **Renvois** ajoutés : `gh-pages-presentation` (hébergement gratuit) et `gh-pages-creer` (`prix.html`).

### Mineurs (tous appliqués, sauf le glossaire, pris par l'intégrateur)
- Mini-exercice 2 : la ligne du lien s'ajoute dans nano, plus avec `echo >>`. Le relevé garde `echo` (nano n'est pas scriptable), le contenu final est le même.
- `gh-pages-erreurs-build` ajouté sur l'onglet « Actions ».
- `grep -rn --include="*.md" "](/" .` remplace `grep -n "](/" *.md` : il lit aussi les sous-dossiers. Relevé refait (sortie `./index.md:6:…`), `tout.sh` et `releve-complet.txt` à jour.
- Page d'état de GitHub en dernier recours (f37) ; adresse `https://www.githubstatus.com/` lue le 26 décembre 2026. L'expert la voulait en dernier, la doc la met en premier : gardée en dernier, car la cause est rarement là.
- Exemple 2 : commande `python3 liens.py` et date du relevé.
- « portfolio » défini à sa première apparition.

### Renvois vers la leçon 10.1
- `../github-actions/lecon.mdx` existe : elle définit workflow et YAML, et montre l'onglet « Actions », la coche verte, la croix rouge et les steps en échec. Renvois exacts ; vocabulaire aligné (« coche verte », « croix rouge »).

### Coupes
- « Tu n'en as pas besoin ici » ; « Tes pages de texte en sont très loin ».

### Refusé
- Aucune correction refusée.

## Retouche de l'intégrateur (cohérence du chapitre) — 2026-12-26

- une phrase dit ce qui se fait sans compte GitHub. Version d'avant : `brouillons/v2.mdx`.

## Corrections après la relecture élève (intégrateur) — 2026-12-26

- mineur 6 : où écrire `liens.py`. Version d'avant : `brouillons/v3.mdx`.
