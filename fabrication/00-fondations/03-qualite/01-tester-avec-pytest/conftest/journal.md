# Journal de fabrication — `0.3/conftest`

## Recherche — 27 décembre 2026

### Décisions
- Deux recherches web, une en anglais et une en français. Elles ramènent aux pages officielles déjà lues dans leur version 9.0.x, celle de la formation.
- Quatre pages utilisées : `reference/fixtures.html` (conftest.py et ordre de recherche), `how-to/fixtures.html` (scope, redéfinition), `explanation/pythonpath.html` (imports, noms de fichiers), `explanation/goodpractices.html` (dossier `tests/`).

### Écarté
- Tutoriels et articles de blog trouvés : non lus, moins sûrs que la documentation. Aucune page officielle de pytest n'est en français.
- `--import-mode=importlib`, recommandé par la documentation pour les nouveaux projets : il demande une configuration, hors du chapitre 1.
- `__init__.py` dans les dossiers de tests : il règle aussi le conflit de noms (vérifié). La leçon garde le nom unique, plus simple.

### Doutes
- aucun

## Plan — 27 décembre 2026

### Décisions
- L'idée centrale est la recherche par nom faite par pytest : elle explique l'absence d'import, la redéfinition et l'erreur `not found`.
- Le scope vient en dernier, avec le même code : la liste modifiée par `cancel_transfer` montre le danger sans nouveau fichier.

### Écarté
- `autouse`, plugins, scopes `class` et `package` en détail : hors périmètre.
- Une fixture qui agrandit celle du parent (elle se demande elle-même) : utile, mais de trop pour une première leçon.

### Doutes
- aucun

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : Python 3.14.8, pytest 9.0.3, sur macOS, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Les fichiers ont été extraits de la leçon, puis toute la suite de gestes a été rejouée dans un dossier neuf : `audits/releves/rejeu-2026-12-27.txt`.
- Dans les relevés, les chemins réels sont remplacés par des chemins Ubuntu et `platform darwin` par `platform linux`. La leçon montre deux de ces chemins remplacés (`/home/awa/frais-conftest/…`), dans `import file mismatch`.
- Le nombre de préparations du tableau (4, 2, 1) a été compté avec `--setup-show` sur les quatre tests de l'exemple 1. L'option n'est pas enseignée.
- Vérifié : lancement depuis `tests/` et `pytest` seul donnent tous deux `No module named 'history'`.
- Mot à double sens : la leçon oppose le scope d'une fixture (durée) et la portée d'une variable (lieu). Pour les dossiers, elle dit « visible », « remonte », jamais « portée ».
- Les deux secondes de lecture du gros fichier sont un exemple imaginé, annoncé par « Imagine ».

### Écarté
- Un bloc montrant la fixture en double : le récit suffit, et Awa aurait pu le taper pour rien.

### Doutes
- Rien n'a été lancé sous Ubuntu (WSL). Les messages montrés viennent de pytest, pas du système.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Les ranger à part est souvent une bonne idée » | f12 |
| « Une fixture écrite dans un fichier `conftest.py` est disponible… » | f1, f2 |
| « Aucun `import` n'est nécessaire… » | f2 |
| Ordre de recherche en trois points | f3, f4, f5, et relevé |
| « Il s'arrête à la première fixture trouvée » | f5 |
| « Il remonte, mais ne descend jamais… » | f4, et relevé |
| « `python -m pytest` ajoute le dossier courant… » | f13 |
| « Depuis `tests/`, ou avec `pytest` seul… » | relevé |
| « Chaque dossier peut donc avoir son propre `conftest.py`… » | f3 |
| « la fixture du sous-dossier redéfinit celle du parent » | f5, f6, et relevé |
| « Par défaut, pytest prépare la valeur pour un test, puis la jette… » | f7 |
| Tableau des scopes | f7, f8, f9 ; nombres : relevé |
| « La documentation donne aussi `"class"` et `"package"` » | f10 |
| « tous les tests reçoivent alors le même objet » | f11, et relevé |
| Exemple 3 : 3 échecs avec `session`, 1 avec `module`, 2 réussites seules | relevé |
| « Où ranger une nouvelle fixture ? », règle du choix du scope | conseil de la formation, déduit de l'exemple 3 |
| « Pytest n'ouvre tout seul que `conftest.py` » | f2, et relevé |
| « `python -m pytest --fixtures` … `fixtures defined from conftest` » | relevé |
| « pytest importe chaque fichier sous son nom court » | f14 |
| « Deux fichiers ne peuvent pas porter ce même nom » | f15, et relevé |
| « pytest est déjà installé » | règle de la formation |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| `conftest.py` (le) | A | — | Fichier que pytest ouvre tout seul : ses fixtures servent à tous les tests du dossier et de ses sous-dossiers, sans import | « conne-f-test point paï » | 0.3 |
| scope d'une fixture (le) | A | *fixture scope*, durée de vie | Durée pendant laquelle pytest garde la valeur d'une fixture : un test (`"function"`, par défaut), un fichier (`"module"`) ou tout le lancement (`"session"`). À ne pas confondre avec la portée d'une variable | « skôp » | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

### Appliqué
- Ouverture du dossier : `code .`, enregistrement, même terminal, `mkdir` et `cd`, messages si `.venv` n'est pas activé, emplacement de `tests/conftest.py`. Retour à la racine écrit « par exemple ».
- `confest.py` : la phrase « n'ouvre tout seul que » exclut maintenant les fichiers de tests. La cause « sous-dossier » a sa correction. La vérification avec `--fixtures` porte sur le chemin, pas sur le nom. La ligne `EE` est montrée et expliquée.
- `import file mismatch` : ligne `HINT` montrée et expliquée, dossier annoncé comme adapté à Ubuntu.
- Schéma : étapes 1, 2, 3 comme dans le texte, textes foncés sur cases claires opaques, `alt` et `<desc>` adaptés.
- Mineurs : renvois en double retirés, recherche « de dossier en dossier », les `2 passed` de l'exemple 3 expliqués, « module » relié à « fichier », « pytest » en minuscules partout.
- Suite de gestes rejouée en entier, avec deux essais ajoutés : fixture présente seulement dans les sous-dossiers, et deux fichiers de même nom sans aucun `__pycache__`. Relevé : `audits/releves/rejeu-correction-1.txt`.

### Refusé
- aucun

### Laissé à l'intégrateur
- Les deux entrées du glossaire commun.

### Affirmations ajoutées ou changées

| Phrase (début) | Fait ou règle |
| --- | --- |
| « À part les fichiers de tests, pytest n'ouvre tout seul que… » | f2, et relevé (`confest.py` ignoré) |
| « Après l'exemple 2, `transfers` y est deux fois… » | relevé |
| « Supprimer `__pycache__` ne changerait rien ici… » | f15, et relevé |
| « Deux tests réussissent quand même… » | relevé |
| « `Command 'python' not found` ou `No module named pytest`… » | règle 7 du chapitre |
