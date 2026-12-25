# Relecture expert — `tr-head-tail` (module 0.2)

Date : 23 décembre 2026

## Résumé des contrôles exécutés
- `python outils/contenu.py --lecon 0.2 tr-head-tail ... --executer` : **RÉUSSI** (0 bloquant, 0 alerte).
- `python outils/production/sources.py ...` : **RÉUSSI** (0 bloquant, 6 alertes `fait-sans-renvoi` qui sont des faux positifs sur les mentions « Sortie relevée le 18 décembre 2026 »).
- Exécution réelle des commandes bash (`tr`, `head`, `tail`) via Git Bash : toutes les sorties et messages d'erreur (`tr: extra operand 'ventes.csv'`, comportement UTF-8 sur `é`/`à`) correspondent exactement à `lecon.mdx`.
- Longueur : 1 321 mots (hors code, balises, images et notes de bas de page), dans la cible 1 200–2 000 mots (`docs/guide-pedagogique.md` § 2).

## Défauts relevés

- [majeur] `lecon.mdx:9,202-210` — Non-conformité au glossaire (`stdin`, `stdout`, `pipe`, `redirection`) et absence de `stdout` dans `<Vocabulaire>` — Dans `docs/glossaire.md` (lignes 414-415), `stdin` et `stdout` sont de catégorie **A** (terme anglais en gras, suivi de la définition en français). Or `lecon.mdx:9` écrit `l'entrée standard (**stdin**)` et `la sortie standard (**stdout**)` (format de catégorie B). De plus, `<Vocabulaire>` (lignes 202-210) inclut `**stdin**`, `**en-tête**` et `**log**`, mais omet `**stdout**` (et `**pipe**`, `**redirection**`, pourtant mis en gras à la ligne 9). — Écrire `**stdin** (entrée standard)` et `**stdout** (sortie standard)` à la ligne 9, uniformiser `**pipe**` (cat. A) et `**redirection**` (*redirection*, cat. B), et ajouter `**stdout**` (ainsi que `**pipe**` et `**redirection**` s'ils restent introduits en gras ici) dans `<Vocabulaire>`.

- [majeur] `lecon.mdx:31` — Format de catégorie B non respecté pour `en-tête` — `lecon.mdx:31` écrit `un **en-tête**` sans l'équivalent anglais en italique entre parenthèses à sa première apparition (`docs/glossaire.md:198` : catégorie B, *header* ; `docs/guide-pedagogique.md` § 3.1). — Écrire `un **en-tête** (*header*)` à la ligne 31.

- [majeur] `lecon.mdx:13,31,46` — Termes techniques non définis à leur apparition — Plusieurs termes techniques apparaissent sans définition pour une débutante de l'étape 0 (`docs/guide-pedagogique.md` § 3 : « Pas de jargon non défini ») : `ASCII` (ligne 13), `pipeline` (ligne 31, terme introduit officiellement au module `1.7` dans `docs/glossaire.md:490`), `descripteur interne` et `outil de rotation` (ligne 46). — Définir brièvement `ASCII` (les caractères de base sans accent), remplacer ou définir `pipeline` (enchaînement de commandes avec `|`), et expliquer en une phrase simple « descripteur interne » (le lien interne maintenu par le système vers le fichier ouvert) et « outil de rotation » (programme qui archive automatiquement un log devenu trop grand).

- [mineur] `lecon.mdx:56-136` — Exemples non autonomes (`ventes.csv`, `sync.log`) — Les exemples 1, 2 et 3 supposent que `ventes.csv` et `sync.log` existent déjà sans montrer comment les créer (`docs/guide-pedagogique.md` § 1.4 : code « exécutable tel quel »). Une apprenante seule qui tape la commande aura `No such file or directory`. — Ajouter en début d'exemple une commande courte pour créer `ventes.csv` / `sync.log` (ou préciser explicitement quel fichier d'exercice du chapitre utiliser).

- [mineur] `lecon.mdx:23` — Précision sur le découpage multi-octet par `tr` — La phrase « Pire, une suppression ciblée peut découper un caractère multi-octet[^man-tr] » va légèrement au-delà de la formulation exacte de `man-tr` (*« Full support is available only for safe single-byte locales, in which every possible input byte represents a single character »*, `266ee7fb8b8eed56.txt:255-256`). Bien que techniquement vraie (car `tr` agit octet par octet), cette conséquence n'est pas nommée telle quelle dans la source. — Reformuler pour coller à la source ou expliquer brièvement que `tr` traite chaque octet séparément, ce qui peut corrompre un caractère UTF-8 codé sur plusieurs octets.

- [mineur] `assets/tr-head-tail-schema.svg:14,20,30,36,39` — Taille de police sous 14 px sur écran mobile (360 px) — Avec `viewBox="0 0 560 250"`, sur un écran de 360 px de large (facteur `0,643`), les textes en `font-size="18"`, `20` et `21` s'affichent à `11,6 px`, `12,9 px` et `13,5 px`, en dessous du minimum de `14 px` recommandé par `docs/guide-pedagogique.md` § 1.7. — Augmenter ces `font-size` à `22` au moins (ou réduire la largeur du `viewBox`).

- [mineur] `lecon.mdx:9,11,142,195` — Incohérence de genre pour `tr` — `tr` est tantôt féminin (« Elle écrit », « Elle attend »), tantôt masculin (« il le remplace », « évite-le »). — Uniformiser (par exemple au féminin pour « la commande `tr` » partout, ou au masculin pour « l'outil `tr` »).

## Faits non vérifiés
- Le comportement en direct de `tail -f` et `--follow=name` / `-F` lors d'une rotation/renommage de fichier n'a pas été simulé en exécution réelle ; il a été vérifié uniquement contre la page de manuel `tail.1.html` en cache (`bf54e8e140c455ac.txt:123-132,190-196`).
- Le rendu visuel final sur la plateforme Next.js (`outils/production/visuel.py`) n'a pas été exécuté (hors périmètre d'une leçon isolée avant assemblage du chapitre).
