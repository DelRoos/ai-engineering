# Relecture 1 (expert) — 0.2/github-pages — 26 décembre 2026

Bilan : 0 bloquant, 3 majeurs, 7 mineurs. La leçon est juste sur le fond, et son mécanisme est expliqué.

## Majeurs

- [majeur] lecon.mdx:168 — Dépannage « Aucune exécution ? » : la seule cause proposée est presque impossible pour Awa, et la plus probable manque.
  - Preuve : la leçon 9.1 (`cours/09-github.mdx:106`) dit que « sans adresse vérifiée, tu ne peux créer ni dépôt, ni fork ». Awa vient de créer `kara-github-pages`, donc son adresse est vérifiée. En revanche, la leçon ne fait jamais recontrôler le réglage (« Save » oublié, mauvaise branche ou mauvais dossier). C'est pourtant l'étape 4 de `configuring-a-publishing-source…`. Le journal note aussi un doute : la doc ne dit pas si « Save » lance la première publication quand le push est antérieur. C'est exactement l'ordre de l'exemple 1 (push, puis « Save »), et le doute n'est pas dans la leçon (défaut 4).
  - Attendu : faire d'abord vérifier « Settings » > « Pages » (« Deploy from a branch », `main`, bon dossier, « Save »), puis refaire un commit et un push. Garder l'e-mail en dernier. Dire en une phrase que la doc ne précise pas si « Save » suffit pour la première publication. Un push sans nouveau commit n'envoie rien (« Everything up-to-date ») : écrire « un commit, puis un push », pas « refais un push ».

- [majeur] lecon.mdx:157 — Retirer le site : la condition de retour en ligne est perdue.
  - Preuve : la page citée (`a31b3d3e68db3c5e`) dit « Unpublishing a site does not permanently delete the site ». Pour le remettre en ligne depuis une branche, elle demande de configurer la source, puis « Commit to your publishing source to create a new deployment ». Une lectrice qui retire son site (photo publiée sans accord, par exemple) puis continue à pousser doit savoir qu'un nouveau push peut le republier.
  - Attendu : ajouter une phrase : ce retrait n'est pas une suppression définitive ; si la source reste réglée, un nouveau push peut remettre le site en ligne ; retire donc d'abord du dépôt ce qui ne doit plus être lu. La doc ne dit pas si la source reste réglée après le retrait : garder le « peut ».

- [majeur] lecon.mdx:5 et 29 — Deux faits vérifiables sans renvoi.
  - Preuve : ligne 5, « GitHub en offre un, gratuit, pour tout dépôt public » est f2 (le journal reconnaît « sans renvoi à cet endroit »). Ligne 29, « Un fichier `prix.md` devient ainsi la page `prix.html` » est f17, d'une autre page que le renvoi voisin `gh-pages-jekyll`.
  - Attendu : ajouter `[^gh-pages-presentation]` ligne 5 et `[^gh-pages-creer]` ligne 29.

## Mineurs

- [mineur] lecon.mdx:224 (et 67) — `echo "- […]" >> index.md` colle le lien à la ligne précédente si `index.md` ne finit pas par un retour à la ligne. La leçon permet VS Code, qui n'en ajoute pas par défaut.
  - Preuve : essai du 26 décembre 2026, fichier sans retour final : `- [Nos prix](prix.md)- [Le marché de Kara](marches/kara.md)`. Les deux liens marchent, mais la liste est abîmée.
  - Attendu : faire ajouter la ligne dans l'éditeur, ou faire vérifier avec `cat index.md` avant le commit.

- [mineur] lecon.mdx:117 — Le renvoi `gh-runs` prouve seulement où se trouve l'onglet, pas que l'exécution du site y apparaît.
  - Preuve : f45 est « Under your repository name, click Actions. » ; le bon fait est f42 (`gh-pages-erreurs-build`).
  - Attendu : citer aussi `[^gh-pages-erreurs-build]` sur cette phrase.

- [mineur] lecon.mdx:178-190 — `grep -n "](/" *.md` ne lit que le premier niveau. Un lien fautif dans `marches/` ou `docs/` passe inaperçu, et « il n'affiche plus rien » rassure à tort.
  - Attendu : dire que la commande ne lit que le dossier courant, ou donner `grep -rn --include="*.md" "](/" .`.

- [mineur] lecon.mdx:165-170 — La doc demande de regarder d'abord la page d'état de GitHub (f37, extrait mais non utilisé).
  - Attendu : l'ajouter en dernier recours, si la place le permet.

- [mineur] lecon.mdx:127-141 — La sortie de `liens.py` n'a pas de date de relevé (défaut 11), et la leçon ne dit pas comment lancer le script.
  - Preuve : sortie rejouée, identique.
  - Attendu : « Lance `python3 liens.py`. Sortie relevée le 26 décembre 2026 : ».

- [mineur] lecon.mdx:11 et 55 — « portfolio » n'est pas défini, ni ici ni dans le chapitre 9, ni au glossaire.
  - Attendu : une courte définition ligne 11 (page qui présente tes projets).

- [mineur] docs/glossaire.md — « GitHub Pages » et « site statique » sont en gras mais absents du glossaire. Les entrées proposées au journal sont correctes et de la bonne catégorie (A et B).
  - Attendu : les ajouter à l'intégration.

Longueur : environ 1 965 mots selon mon comptage (tableaux et solutions compris). Les ajouts demandés doivent être compensés par des coupes, par exemple lignes 31 et 155.

## Vérifié, rien à signaler

- Les 52 citations de `sources.yaml` sont mot pour mot dans les pages gardées.
- Les pages de GitHub ont été relues en ligne le 26 décembre 2026 : libellés (« Code, planning, and automation », « Visit site », « Your site is live at »), 10 minutes, 1 Go, 100 Go par mois et interdiction des boutiques sont inchangés.
- `tout.sh` rejoué avec un dépôt nu local : sorties identiques, hash mis à part.
- `../index.md` et les liens entre dossiers sont bien résolus par `jekyll-relative-links` (code de `resolver.rb` lu ; Jekyll non exécuté). Le plugin accepte aussi `/contact.md`. La règle « jamais de `/` » reste un bon conseil, car `/contact.html` n'est pas converti.
- Les `.md` sans front matter sont bien convertis (`jekyll-optional-front-matter`, actif par défaut).
- Schéma : rendu, lisible, conforme au texte et au texte alternatif.
- Sécurité (site public, adresse IP, données personnelles, paiements), licences, comptes fictifs, règles 19 et 31, périmètre : respectés. Les mini-exercices ont une seule réponse défendable.
- `contenu.py` : ses 16 bloquants viennent du front matter et des sections du chapitre, normaux avant assemblage.

## Non vérifié

- L'effet réel de « Save » quand le push est antérieur, et l'état de la source après « Unpublish site » : la doc ne le dit pas, et aucune action n'est permise sur GitHub.
- L'aspect du site et la conversion réelle par Jekyll (non installé).
- Le libellé exact du dossier `/` dans le menu.
- Le renvoi à « la leçon précédente » pour lire une exécution rouge (lignes 27 et 167) : `github-actions/lecon.mdx` n'existait pas pendant la relecture.
