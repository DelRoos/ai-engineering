# Relecture élève (Awa) — Chapitre 2 : Traiter du texte au terminal

**Fichier relu** : `00-fondations/02-outils/cours/02-traiter-du-texte-au-terminal.mdx`
**Date** : 23 décembre 2026
**Statut** : Relu de bout en bout (0 bloquant, 2 gênants, 4 confort)

## Vérifications préalables

- **Images SVG** : Les 6 schémas référencés existent bien dans `00-fondations/02-outils/assets/` (`compter-trier-schema.svg`, `couper-colonnes-schema.svg`, `sed-schema.svg`, `awk-schema.svg`, `tr-head-tail-schema.svg`, `jq-schema.svg`).
- **Exécution des commandes** : `wsl` ne répondant pas dans cet environnement, toutes les commandes des leçons 1 à 5 (`wc`, `sort`, `uniq`, `cut`, `sed`, `awk`, `tr`, `head`, `tail`) ont été testées dans un dossier temporaire via Git Bash (`bash.exe`) : toutes les sorties obtenues correspondent exactement à celles affichées dans le cours. `jq` n'étant pas installé dans Git Bash, ses sorties n'ont pas pu être exécutées localement.

## Liste des blocages et points relevés

- [gênant] `02-traiter-du-texte-au-terminal.mdx:1440-1454` — Dans le mini-exercice `jq-2`, la solution utilise `select(.ville == "Kara" and .poids_kg > 20)`. Or l'opérateur logique `and` en `jq` n'est jamais mentionné dans la leçon (qui ne montre qu'une seule condition dans `select(...)`, juste après avoir enseigné `&&` dans la leçon `awk`). En tant que débutante, si j'essaie `&&` par analogie avec `awk`, `jq` renvoie une erreur de syntaxe. — Ajouter un exemple ou une phrase expliquant comment combiner deux conditions avec `and` (et `or`) dans `select(...)` autour de la ligne 1286.
- [gênant] `02-traiter-du-texte-au-terminal.mdx:1022-1035` — Dans le mini-exercice `awk-2`, il faut filtrer sur une chaîne de texte (`$1 == "beurre_karite"`). La leçon indique ligne 861 que le motif « peut être une comparaison numérique ou textuelle », mais aucun exemple ne montre la syntaxe `== "..."` (on ne sait donc pas si c'est `=` ou `==`, ni s'il faut des guillemets doubles). — Montrer un exemple court de comparaison textuelle (comme `$1 == "beurre_karite"`) dans la leçon `awk`.
- [confort] `02-traiter-du-texte-au-terminal.mdx:133, 189` — Les commandes utilisent `printf 'karité\n'` et le préfixe `LC_ALL=C.UTF-8 wc -c` / `LC_ALL=en_US.UTF-8 sort` sans expliquer `printf` (non vu au chapitre 1) ni le fait de placer une variable d'environnement juste devant une commande. — Préciser en une phrase à quoi sert `printf` (interpréter `\n`) et comment fonctionne `LC_ALL=...` devant une commande.
- [confort] `02-traiter-du-texte-au-terminal.mdx:625` — Le titre de l'exemple 1 de `sed` indique « remplacer avec g et i », alors que la commande juste en dessous utilise `gI` (car sous Linux/WSL en GNU `sed`, `i` en minuscule ne rend pas insensible à la casse). — Écrire `g et I` dans le titre de l'exemple pour éviter la confusion.
- [confort] `02-traiter-du-texte-au-terminal.mdx:611` — Le texte compare `sed` à `tr` (« Contrairement à `tr` qui remplace caractère par caractère… ») alors que `tr` n'est enseigné qu'à la leçon 5 (ligne 1047). — Préciser « que tu verras dans la leçon suivante » ou déplacer la comparaison dans la leçon 5.
- [confort] `02-traiter-du-texte-au-terminal.mdx:1129, 1146, 1158` — Quelques sorties de la leçon 5 mentionnent « 18 décembre 2026 » au lieu de « 23 décembre 2026 » utilisé partout ailleurs dans le chapitre.

*(Aucun point bloquant : le cours est très clair, progressif, bien illustré par les analogies et les erreurs fréquentes.)*

## Bilan des mini-exercices (12 au total)

- **Réussis du premier coup (10/12)** : `compter-trier-1`, `compter-trier-2`, `couper-colonnes-1`, `couper-colonnes-2`, `sed-1`, `sed-2`, `awk-1`, `tr-head-tail-1`, `tr-head-tail-2`, `jq-1`.
- **Hésitation / syntaxe non enseignée (2/12)** :
  - `awk-2` (comparaison textuelle `$1 == "beurre_karite"` non illustrée dans la leçon, devinée par analogie avec Python).
  - `jq-2` (opérateur `and` dans `select(...)` non enseigné dans la leçon).

## Ce que je sais faire maintenant

Maintenant, je sais inspecter, compter, trier, découper, nettoyer, filtrer et résumer des fichiers texte, CSV, logs et JSON directement dans le terminal avec `wc`, `sort`, `uniq`, `cut`, `sed`, `awk`, `tr`, `head`, `tail` et `jq`, sans devoir écrire un script Python ou ouvrir un tableur à chaque vérification rapide.
