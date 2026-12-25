# Journal de production — 0.1/listes

## Plan

- **Décisions** :
  - Rester strictement sur la création d'une liste (`[...]` et `[]`/`list()`), l'accès par indice positif (`0`) et négatif (`-1`), la modification sur place (`s[i] = x` vs immuabilité de `str`), et l'itération simple avec `for`.
  - Fil rouge : les ventes de beignets de Fatou au marché de Sandaga à Dakar, avec son neveu Ibrahima qui relit les comptes.
  - Schéma SVG : représentation visuelle de `sales = [12500, 9800, 15000, 11200]` avec indices positifs au-dessus (`0..3`) et négatifs en dessous (`-4..-1`).
- **Écarté** :
  - Le découpage (*slicing*), les méthodes (`append`, `remove`, etc.), `len`/`min`/`max`/`sum`, et la copie (`copy()`), qui ont chacun leur propre leçon dans ce chapitre.
- **Doutes** :
  - Aucun. Tous les comportements sont vérifiés dans la documentation officielle Python 3.15.2.

## Rédaction

- **Décisions** :
  - Analogie du casier numéroté derrière le comptoir, en précisant ses deux limites (numérotation à partir de `1` vs `0`, et taille fixe vs liste modifiable).
  - Deux `<Erreur>` couvrant les pièges les plus courants (`IndexError` et `TypeError` sur `str` immuable).
  - Deux `<MiniExercice>` : le premier vérifie la création, la modification par indice et la lecture par indice négatif ; le second combine liste, boucle `for`, condition `if` et compteur sur un cas à Abidjan.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « On appelle cela une liste (list) » | f1 |
| « Pour créer une liste, tu places tes valeurs entre crochets... » | f1 |
| « Une liste contient le plus souvent des valeurs du même type... » | f1 |
| « Python autorise aussi de mélanger des types différents... » | f1 |
| « On peut même placer une liste à l'intérieur d'une autre liste... » | f9 |
| « Pour créer une liste vide, tu écris simplement une paire de crochets... » | f2 |
| « Le constructeur list() sans argument crée également une liste vide » | f2 |
| « la position d'un élément s'appelle un indice (index) » | f3 |
| « sales[0] lit le premier élément... » | f3 |
| « Python propose aussi des indices négatifs pour compter depuis la fin... » | f4 |
| « L'indice -1 désigne toujours le dernier élément... » | f4 |
| « En interne, Python ajoute la taille de la liste à l'indice négatif... » | f4 |
| « Attention à un détail : -0 vaut toujours 0... » | f4 |
| « Si tu demandes un indice qui n'existe pas... lève une erreur IndexError » | f5 |
| « une liste est modifiable (mutable) : tu peux changer son contenu... » | f6 |
| « Pour remplacer un élément précis, tu utilises le signe = avec son indice... » | f7 |
| « Les chaînes sont immuables... lève une erreur TypeError » | f8 |
| « la boucle for... sait la parcourir automatiquement du début à la fin » | f10 |
