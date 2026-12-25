# Relecture expert — 0.2 / `awk`

**Dossier relu :** `00-fondations/02-outils/02-traiter-du-texte-au-terminal/awk/` (`lecon.mdx`, `sources.yaml`, `plan.yaml`, `journal.md`, `audits/tableau-faits.md`, `assets/awk-schema.svg`).
**Date :** 23 décembre 2026.
**Contrôles exécutés :**
- `python outils/contenu.py --lecon 0.2 awk ..\ai-engineer-fabrication\00-fondations\02-outils\02-traiter-du-texte-au-terminal\awk\lecon.mdx --executer` → `0 bloquant(s), 0 alerte(s)`.
- Exécution de tous les exemples, erreurs et mini-exercices sous Git Bash (`GNU Awk 5.0.0`) : toutes les sorties relevées correspondent exactement aux blocs `text` de la leçon.
- Comptage prose (hors code, notes et `<Vocabulaire>`) : 1 471 mots (cible : 1 200 à 2 000 mots).

## Défauts bloquants

Aucun.

## Défauts majeurs

- [majeur] `lecon.mdx:166` (et `sources.yaml` / `audits/tableau-faits.md` ligne 31) — **Fait non extrait dans `sources.yaml` et formulation trop générale** (« Quand `awk` compare une chaîne et un nombre, il compare deux textes dans l'ordre alphabétique (`"montant_fcfa"` après `"5000"`). ») — Aucun fait `f1`–`f13` de `sources.yaml` ne couvre la comparaison chaîne/nombre (le tableau des faits rapproche la phrase de `f10` à 11 % et `f1` à 0 %). Dans la page en cache `man-mawk` (`pages/cbc3684f33a78483.txt`, lignes 350–354), la règle exacte est : si les deux opérandes sont numériques ou *number and string*, la comparaison est numérique ; ce n'est que lorsqu'un opérande est purement chaîne (non numérique, comme `"montant_fcfa"`) que la comparaison devient une comparaison de chaînes. En testant `echo "600" | awk '$1 > 5000 { print "TRUE" }'` sous GNU Awk 5.0.0, rien ne s'affiche (comparaison numérique), contrairement à ce que laisserait croire la phrase actuelle — Ajouter un fait `f14` dans `sources.yaml` avec la citation exacte de `man-mawk` (lignes 350–354) et préciser dans `lecon.mdx` qu'il s'agit d'une chaîne **non numérique** comparée caractère par caractère (ou selon l'ordre des caractères / ASCII).
- [majeur] `lecon.mdx:152` — **Explication trompeuse sur les guillemets doubles avec `print $1, $3`** (« Le même souci arrive avec des guillemets doubles `"..."` autour du programme. Le shell remplace alors `$1` et `$3` par du vide avant même de lancer `awk`. ») — L'encadré porte sur `awk '{ print $1, $3 }' ventes.csv`. Or, exécuter `awk "{ print $1, $3 }" ventes.csv` en bash remplace `$1` et `$3` par du vide et passe `{ print ,  }` à `awk`, ce qui provoque une **erreur de syntaxe** (`awk: cmd. line:1: { print ,  } ^ syntax error`), et non l'affichage de toute la ligne suivi d'un espace (qui ne se produit qu'avec un seul champ, par exemple `awk "{ print $1 }"`) — Préciser que `awk "{ print $1, $3 }"` déclenche une `syntax error`, ou prendre `awk "{ print $1 }"` pour illustrer l'affichage de la ligne entière.
- [majeur] `assets/awk-schema.svg:11,18,25,32` — **Taille de police trop petite sur mobile** — Les sous-titres utilisent `font-size="14"` dans un `viewBox="0 0 400 380"`. Une fois réduit à 360 px de large (`docs/guide-pedagogique.md` § 1.7), ce texte mesure 12,6 px, en dessous du minimum exigé de 14 px — Passer les sous-titres à `font-size="16"` (et ajuster la hauteur des boîtes/du `viewBox` si nécessaire).
- [majeur] `lecon.mdx:9,17,26,216-224` (et `audits/tableau-faits.md` lignes 75–79) — **Termes en gras absents du glossaire** — `enregistrement` (*record*, catégorie B) et `séparateur de champs` (*field separator*, catégorie B) sont absents de `docs/glossaire.md` ; `champ` (*field*, catégorie B) n'y figure que pour `@dataclass` (module `0.1`) — Ajouter ces entrées dans `docs/glossaire.md` avant publication (hors périmètre de cette relecture).

## Défauts mineurs

- [mineur] `lecon.mdx:26` — **Renvoi incomplet** (« alors que `-f` indique un fichier de script[^gawk-fs] ») — La citation `f9` de `gawk-fs` signale seulement que `-F` est en majuscule et non `-f` en minuscule, sans indiquer le rôle de `-f` ; cette information vient de `man-mawk` (`f1` : `Longer programs can be read in from a file with the -f option`) — Ajouter `[^man-mawk]` à la fin de la phrase.
- [mineur] `lecon.mdx:30` — **Opérateur `&&` non sourcé dans `sources.yaml`** (« Tu peux combiner deux conditions avec `&&` (et logique). ») — L'opérateur `&&` est exact en `awk` POSIX, mais ne figure dans aucun fait de `sources.yaml` — Ajouter un fait ou un renvoi `[^man-mawk]` (ou laisser tel quel si considéré comme acquis syntaxique, mais un renvoi est préférable selon `docs/format-contenu.md` § 3.1).
- [mineur] `lecon.mdx:38` — **Valeur par défaut d'`OFS` non citée dans `f13`** (« Quand tu sépares deux valeurs par une virgule (`print $1, $3`), `awk` insère un espace entre elles[^man-mawk]. ») — `f13` mentionne `OFS`, pas le fait qu'`OFS` vaut un espace par défaut — Compléter la citation de `f13` dans `sources.yaml` si besoin.
- [mineur] `lecon.mdx:36,143,186,201,212` — **Phrases dépassant 20 mots** (`docs/guide-pedagogique.md` § 2) — Cinq phrases font entre 23 et 27 mots (L36 : 23, L143 : 25, L186 : 26, L201 : 27, L212 : 24) — Scinder ces phrases en deux phrases courtes lorsque c'est naturel.
- [mineur] `lecon.mdx:3` — **Notation du sigle `CSV`** (« un export **CSV** (*Comma-Separated Values*) ») — `CSV` est déjà défini en `0.1` en catégorie A dans `docs/glossaire.md` ; la parenthèse en italique suit plutôt la convention des mots transparents (catégorie B) — Acceptable pour développer le sigle, ou écrire simplement `**CSV** (fichier texte à colonnes)`.
- [mineur] `assets/awk-schema.svg:34-37` — **Lisibilité de la boucle dans le schéma** — La flèche de boucle vers l'étape 1 et la flèche vers l'étape 5 (`END`) partent toutes deux du bloc 4 (`Si vrai : exécuter { action }`), ce qui peut laisser croire qu'on ne passe à la ligne suivante ou à `END` que lorsque le motif est vrai — Faire partir la flèche de retour ou ajouter une courte mention « ligne suivante (vrai ou faux) ».

## Faits non vérifiés

- Aucun : tous les faits techniques, citations et sorties de commandes ont été vérifiés dans les sources en cache (`pages/`) et par exécution directe sous Git Bash (`GNU Awk 5.0.0`).
