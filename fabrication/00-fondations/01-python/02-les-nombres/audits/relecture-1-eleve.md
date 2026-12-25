# Relecture élève (Awa) — Module 0.1, chapitre 2 : « Les nombres »

Fichier relu : `00-fondations/01-python/cours/02-les-nombres.mdx` (1 615 lignes).
Profil : Awa, 19 ans, Bafoussam, bac scientifique, aucune expérience préalable en code, PC portable Core i3 / 8 Go de RAM / Windows 10 avec WSL, forfait mobile 2 Go/semaine, apprentissage en autonomie.
Prérequis connus : module `0.0` et chapitre 1 (« Premiers pas » : `print()`, scripts `.py`, REPL, variables, `type()`, `isinstance()`, commentaires `#`, `SyntaxError`, `NameError`, `TypeError`, `help()`).

---

## 1. Constats classés par gravité

Aucun point **bloquant** qui m'aurait fait abandonner le chapitre : j'ai pu suivre toutes les leçons, exécuter tous les exemples et réussir les 12 mini-exercices. En revanche, j'ai rencontré **5 points gênants** qui m'ont ralentie ou forcée à deviner, et **9 points de confort**.

### Gênant (je perds du temps ou je dois deviner)

- [gênant] `02-les-nombres.mdx:848-913` — **Deux syntaxes d'import (`import math` puis `from decimal import Decimal`) sans expliquer la différence** — Au chapitre 1, je n'ai utilisé que des fonctions prêtes à l'emploi (`print()`, `type()`, `isinstance()`, `help()`). En leçon 4, j'arrive sur `import math` suivi de `math.isclose(...)` (L859, L866), sans savoir ce qu'est un « module standard » ni pourquoi il faut mettre `math.` devant `isclose`. Trente lignes plus loin, la syntaxe change sans prévenir pour `from decimal import Decimal` suivi de `Decimal("0.1")` sans préfixe `decimal.` (L897, L900). Je recopie mécaniquement sans comprendre quand utiliser `import X` ou `from X import Y`, ni pourquoi `Decimal` prend une majuscule. — **Ce qui m'aurait aidée :** un court paragraphe avant l'Exemple 2 expliquant ce qu'est un module de la bibliothèque standard et la différence entre importer tout le module (`import math`, puis `math.isclose`) et importer un seul outil (`from decimal import Decimal`, puis `Decimal`).

- [gênant] `02-les-nombres.mdx:985` — **Dans le mini-exercice `flottants-2`, l'énoncé piège si on compare `Decimal` avec `0.6`** — L'énoncé demande : « Vérifie dans les deux cas si la somme égale `0.6`. » Si j'écris littéralement `decimal_sum == 0.6`, Python affiche `False` (j'ai vérifié : `Decimal("0.6") == 0.6` renvoie `False`), alors que `decimal_sum == Decimal("0.6")` renvoie `True`. Le cours ne dit nulle part qu'il ne faut pas comparer un `Decimal` directement à un `float` avec `==`. — **Ce qui m'aurait aidée :** préciser dans l'énoncé « égale `0.6` (en utilisant `Decimal("0.6")` dans le second cas) » et ajouter une phrase en leçon 4 sur le fait de comparer un `Decimal` à un autre `Decimal`.

- [gênant] `02-les-nombres.mdx:850-852, 871, 880, 1306` — **Notation scientifique (`1e-09`, `5.55e-17`, `1e-3`) et tolérance relative vs absolue non expliquées** — Avec un bac scientifique je connais $10^{-9}$, mais je n'ai jamais vu la notation Python `1e-09` avant de tomber dessus à la ligne 850. De plus, la différence entre « écart relatif » et « tolérance absolue (`abs_tol`) » est expédiée en trois lignes (L850-852) : je sais *quoi* taper pour comparer à `0.0` (`abs_tol=1e-09`), mais je ne comprends pas *pourquoi* la tolérance relative échoue sur `0.0` (parce qu'une fraction de `0.0` vaut toujours `0`). — **Ce qui m'aurait aidée :** expliquer en une phrase la notation `1e-09` ($1 \times 10^{-9}$) avant `math.isclose()`, et dire pourquoi un écart relatif par rapport à `0.0` donne toujours `0` (ce qui oblige à passer `abs_tol`).

- [gênant] `02-les-nombres.mdx:99, 315, 564, 821, 1083, 1290` — **Les 6 schémas SVG pointent vers `./assets/...` qui n'existe pas depuis `cours/`** — Le fichier est dans `00-fondations/01-python/cours/02-les-nombres.mdx`, donc `./assets/nombres-schema.svg` cherche un dossier `cours/assets/` inexistant. Les 6 images sont en réalité dans `00-fondations/01-python/assets/` (`../assets/...`). Quand je lis le cours directement dans le dépôt (VS Code ou GitHub), aucun schéma ne s'affiche. — **Ce qui m'aurait aidée :** que les chemins relatifs dans `cours/` pointent vers `../assets/...`, ou qu'on vérifie que les schémas sont visibles sans passer par le site web.

- [gênant] `02-les-nombres.mdx:89, 442` — **Jargon technique non expliqué ou utilisé avant sa leçon** — À la ligne 89 (leçon 1), on parle du « format `double` du langage C » alors que je n'ai jamais vu le langage C. À la ligne 442 (leçon 2), pour expliquer `5 ^ 2`, le texte parle d'« opérateur bit à bit (OU exclusif) qui compare les bits de deux entiers », alors que « binaire » et « bit » ne sont enseignés qu'en leçon 4 (L801, L811), et que « OU exclusif » n'est jamais expliqué. — **Ce qui m'aurait aidée :** remplacer « format `double` du langage C » par « un format binaire standard », et à la ligne 442 dire simplement que `^` agit sur l'écriture binaire des nombres (vue en leçon 4) sans parler de « bit à bit (OU exclusif) ».

### Confort (petits accrocs ou améliorations utiles)

- [confort] `02-les-nombres.mdx:34, 834, 842` — **L'opérateur `==` apparaît avant d'être expliqué** — `==` n'a pas été enseigné au chapitre 1. Il apparaît dès `<Pourquoi>` (L34), puis dans le code de l'Exemple 1 de la leçon 4 (L834) avant d'être expliqué sous le code à la ligne 842. Une courte présentation avant le bloc de code (rappelant la différence entre `=` affectation et `==` comparaison) rendrait la lecture plus fluide.
- [confort] `02-les-nombres.mdx:257` — **Mot technique utilisé avant sa définition** — La solution de `nombres-2` parle d'« opérandes », alors que ce mot n'est défini qu'en leçon 2 (L283). Dire « les deux nombres » ici serait plus propre.
- [confort] `02-les-nombres.mdx:202` — **Message `0o` / `octal` non commenté** — Dans le message `SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers`, la fin sur `0o` et `octal` peut intriguer. Une demi-phrase disant d'ignorer cette mention (un autre système de comptage) rassurerait.
- [confort] `02-les-nombres.mdx:321` — **Notation LaTeX `$5^2$` et `$2^7$`** — Dans le fichier `.mdx` lu en texte brut, les signes `$` autour de `$5^2$` et `$2^7$` restent lisibles, mais écrire « 5² ou 2⁷ » ou « 5 au carré » éviterait tout affichage brut de dollars.
- [confort] `02-les-nombres.mdx:1077, 1284` — **Mots abstraits ou de POO non définis** — À la ligne 1077, « des objets qui définissent cette opération ou des nombres complexes (dont elle renvoie la magnitude) » est trop abstrait pour une débutante ; à la ligne 1284, le mot « constructeurs » est lancé sans définition ni entrée dans `<Vocabulaire>`.
- [confort] `02-les-nombres.mdx:1261` — **Solution de `arrondir-2` sans bloc de sortie** — Contrairement aux autres mini-exercices de code, la solution de `arrondir-2` ne montre pas le bloc ````text` complet avec les libellés des trois `print()`.
- [confort] `02-les-nombres.mdx:1329, 1380` — **Accents oubliés dans deux chaînes d'exemple** — `"Total encaisse : "` (L1329, L1335) et `"Valeurs par defaut : "` (L1380, L1386) n'ont pas d'accents (`encaissé`, `défaut`), alors que tout le reste du chapitre en met partout.
- [confort] `02-les-nombres.mdx:1500-1560` — **Section `## Erreurs fréquentes` répétitive** — Les 6 erreurs à la fin du chapitre répètent exactement les mêmes cas que les encadrés `<Erreur>` déjà lus dans chaque leçon, juste avant `<Resume>`. Utile comme mémo rapide, mais redondant à la lecture continue.
- [confort] `02-les-nombres.mdx:1576-1595` — **Prononciation des termes anglais absente dans `<Vocabulaire>`** — Contrairement au chapitre 1, la colonne `Prononciation` contient `—` pour tous les mots où l'équivalent anglais est dans « Se dit aussi » (*cast*, *floor division*, *modulo*, *truncation*, *operand*…).

---

## 2. Vérification des exemples et commandes du cours

J'ai exécuté les **39 blocs de code Python** présents dans le fichier (exemples, erreurs et solutions des mini-exercices), ainsi que les expressions isolées citées dans le texte (`077.010`, `(-1) // 2`, `17.5 % 6`, `0 ** 0`, `round(2.675, 2)`, `Decimal(0.1)`, `int(-3.9)`, etc.).

- **Résultat :** 39/39 blocs et toutes les expressions testées correspondent exactement aux sorties et messages d'erreur annoncés dans le cours (Python 3).

---

## 3. Mini-exercices (faits avant de lire la solution)

| Mini-exercice | Ma réponse avant lecture | Résultat | Remarque |
| --- | --- | --- | --- |
| `nombres-1` (L211) | Script avec `bags = 40`, `bag_weight_kg = 25.5`, `monthly_revenue = 1_250_000` et `print(..., type(...))` | **Réussi** | Identique à la solution (`40 <class 'int'>`, `25.5 <class 'float'>`, `1250000 <class 'int'>`). |
| `nombres-2` (L244) | 1. `200` (`int`) ; 2. `200.0` (`float`) ; 3. `25.0` (`float`) ; 4. `6000` (`int`) | **Réussi (4/4)** | Vérifié ensuite dans Python. |
| `operateurs-1` (L463) | `50 // 12` (`4`), `50 % 12` (`2`), `4 * 12 + 2` (`50`) | **Réussi** | Variables en anglais, sortie conforme. |
| `operateurs-2` (L498) | `18500 // 5000` (`3`), `18500 % 5000` (`3500`), `2 ** 10` (`1024`) | **Réussi** | Sortie exacte. |
| `priorite-operateurs-1` (L732) | 1. `30` ; 2. `70` ; 3. `14` ; 4. `-16` | **Réussi (4/4)** | Vérifié dans l'interpréteur. |
| `priorite-operateurs-2` (L753) | `average = (14 * 2 + 16 * 3) / (2 + 3)` -> `15.2` | **Réussi** | Parenthèses au numérateur et au dénominateur. |
| `flottants-1` (L957) | Prédiction : `False`. Script avec `import math` et `math.isclose(0.3 - 0.1, 0.2)` -> `True` | **Réussi** | — |
| `flottants-2` (L983) | `0.1 + 0.2 + 0.3` -> `0.6000000000000001` (`False`), `Decimal("0.1") + Decimal("0.2") + Decimal("0.3")` -> `0.6` (`True` avec `== Decimal("0.6")`) | **Réussi** | Attention au piège potentiel si l'on teste `== 0.6` au lieu de `== Decimal("0.6")`. |
| `arrondir-1` (L1215) | 1. `4` (`int`) ; 2. `6` (`int`) ; 3. `1500` (`int`) ; 4. `450` (`int`) | **Réussi (4/4)** | Règle de l'arrondi au pair bien appliquée. |
| `arrondir-2` (L1234) | `18750 * 0.85` (`15937.5`), `round(..., -2)` (`15900.0`), `abs(16000 - ...)` (`100.0`) | **Réussi** | Sortie exacte. |
| `conversions-1` (L1446) | `float("3.75") * 1200` (`4500.0`), affiché avec `"Total : " + str(total) + " FCFA"` | **Réussi** | Affiche exactement `Total : 4500.0 FCFA`. |
| `conversions-2` (L1472) | 1. `4` ; 2. `-4` ; 3. `ValueError` ; 4. `1500.0` | **Réussi (4/4)** | La différence entre `int(4.9)` et `int("4.9")` est bien claire. |

**Bilan mini-exercices :** 12/12 réussis.
**Indices utilisés :** sans objet (ce rapport porte uniquement sur le chapitre de cours et ses mini-exercices).

---

## 4. Ce que je sais faire maintenant

Je sais choisir entre `int` (entiers exacts, avec `_` pour les grands montants) et `float` (mesures avec un point décimal), calculer des quotients entiers (`//`), des restes (`%`) et des puissances (`**`) en respectant l'ordre de priorité et les parenthèses, éviter les pièges binaires des flottants avec `math.isclose()` ou `Decimal("...")`, arrondir au franc ou à la centaine près avec `round()`, mesurer un écart positif avec `abs()`, et convertir proprement entre `int`, `float` et `str` en évitant `ValueError`.
