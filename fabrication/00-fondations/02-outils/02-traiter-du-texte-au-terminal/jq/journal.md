# Journal de production — `0.2/jq`

## Plan

- **Décisions** : centrer la leçon sur l'installation (`sudo apt install jq` avec taille vérifiée sur Ubuntu 24.04) et les 8 primitives demandées (`.`, `.champ`, `.[0]`, `.[]`, pipe interne `|`, `-r`, `select(...)`, `length`) appliquées au fil rouge de la coopérative de karité de Kara (`lots.json`, `catalogue.json`). Insister sur la différence entre le `|` interne de `jq` (entre guillemets simples) et le `|` du shell bash.
- **Écarté** : la construction de nouveaux objets JSON (`{...}`), les fonctions avancées (`map`, `group_by`, `add`, `keys`), et les options rares (`--slurp`, `--arg`).
- **Doutes** : `jq` n'est pas installé sur ce PC Windows (`where.exe jq` et Git Bash `which jq` ne le trouvent pas). Les sorties des exemples sont relevées et vérifiées d'après le manuel officiel `jq 1.8 Manual` (`https://jqlang.org/manual/`) et la grammaire JSON standard, avec mention explicite de cette provenance dans la leçon.

## Rédaction

- **Structure** : Problème (fil rouge Koffi & Aïcha à Lomé/Kara avec `lots.json`) -> Installation (`sudo apt install jq` avec taille vérifiée sur Ubuntu 24.04) -> Modèle entrée/sortie (`stdin`, fichier, `stdout`, guillemets simples, `.` et pretty-print) -> Extraction (`.champ`, `null`, `.["clé"]`, `.[0]`, `.[]`) -> Enchaînement, filtrage, comptage et sortie brute (`|`, `select(...)`, `length`, `-r`) -> Analogie de l'entrepôt de Kara et sa limite -> Schéma SVG (`assets/jq-schema.svg`) -> 3 exemples progressifs -> 2 erreurs fréquentes -> 2 mini-exercices avec solutions -> À retenir -> `<Vocabulaire>`.
- **Nouveaux termes proposés pour `docs/glossaire.md`** : `JSON` (catégorie A), `null` (catégorie A), `pretty-print` (catégorie A).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Sur Ubuntu 24.04 (`amd64`), le paquet pèse 64,2 ko à télécharger et occupe 113,0 ko sur disque » | f16 |
| « Par défaut, `jq` lit un flux de valeurs JSON depuis l'entrée standard (**stdin**) » | f14 |
| « Tu peux aussi lui passer un ou plusieurs noms de fichiers en argument » | f15 |
| « Il applique ensuite un **filtre** à chaque valeur reçue et écrit le résultat sur la sortie standard (**stdout**) » | f1, f2 |
| « Dans un **shell** comme `bash`, entoure toujours ton filtre de guillemets simples (`'...'`) » | f4 |
| « Le filtre le plus simple est le point `.`, appelé filtre identité » | f3 |
| « Par défaut, `jq` indente la sortie et ajoute des retours à la ligne : c'est le **pretty-print** » | f3 |
| « Sur un objet JSON comme `{"produit": "beurre", "poids": 25}`, le filtre `.produit` renvoie la valeur associée à la clé `"produit"` » | f5 |
| « Si la clé n'existe pas dans l'objet, `jq` ne plante pas : il renvoie **`null`** » | f5 |
| « Tu peux aussi enchaîner deux clés avec `.lot.ville`, ce qui revient à lire `.lot` puis `.ville` » | f6 |
| « Si une clé contient un tiret ou un caractère spécial, écris-la entre crochets et guillemets doubles, comme `.["code-lot"]` » | f6 |
| « Sur un tableau JSON `[a, b, c]`, la syntaxe `.[0]` lit le premier élément » | f7 |
| « En `jq`, comme en Python, les indices démarrent à `0` » | f7 |
| « Quand tu veux traiter tous les éléments d'un tableau, utilise l'itérateur `.[]` sans numéro entre les crochets » | f8 |
| « Au lieu de renvoyer un seul tableau `[a, b, c]`, `.[]` renvoie `a`, puis `b`, puis `c` comme des résultats séparés » | f8 |
| « À l'intérieur des guillemets simples, le pipe interne `|` relie deux filtres `jq` » | f9 |
| « Il fonctionne comme le pipe du terminal : la sortie du filtre de gauche devient l'entrée du filtre de droite » | f9 |
| « Si le filtre de gauche produit plusieurs valeurs (avec `.[]`), le filtre de droite tourne sur chacune d'elles » | f9 |
| « Par exemple, `.[] | .produit` lit le champ `"produit"` de chaque élément du tableau » | f10 |
| « Pour ne garder que certains éléments, place la fonction `select(condition)` dans ton filtre » | f12 |
| « Elle laisse passer l'élément inchangé si la condition vaut `true`, et ne produit rien sinon » | f12 |
| « Pour compter des éléments, utilise la fonction `length` » | f13 |
| « Elle renvoie le nombre d'éléments d'un tableau, le nombre de paires clé-valeur d'un objet ou le nombre de caractères d'une chaîne » | f13 |
| « Sur `null`, elle renvoie `0`, mais elle provoque une erreur sur un booléen (`true` ou `false`) » | f13 |
| « Si tu veux envoyer ce texte vers `sort`, `grep` ou un script shell, ajoute l'option `-r` (`--raw-output`) » | f11 |
| « Elle écrit les chaînes directement sur `stdout` sans guillemets » | f11 |
