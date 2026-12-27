# Journal de fabrication — `0.3/lancer-pytest`

## Recherche — 27 décembre 2026

### Décisions
- Deux recherches web (une en anglais, une en français), puis lecture de huit pages de la documentation de pytest 9.0.x, la version de la formation.
- Pages ajoutées à celles des règles communes : `how-to/cache.html` (`--lf`), `example/markers.html` (node id, `-k` et nom du fichier), `reference/reference.html` (`-k`, `--collect-only`).

### Écarté
- OpenClassrooms, DataCamp et autres tutoriels trouvés en français : non lus, et moins sûrs que la documentation officielle. Aucune page officielle de pytest n'est en français.
- Les marqueurs (`-m`), `--sw`, `--ff`, `--tb` et `--durations` : hors périmètre, ou sans besoin concret ici.

### Doutes
- La page des codes de sortie attribue le code 2 à une interruption « by the user ». Le relevé montre aussi 2 après une erreur de collecte. La leçon le présente comme un relevé.

## Plan — 27 décembre 2026

### Décisions
- Fil conducteur : quatre étapes (collecte, choix, exécution, bilan). Chaque option est introduite par la question qu'elle règle.
- Second fichier du code : `receipt.py`, propre à cette leçon. `history.py` reste réservé aux leçons 6 et 7.
- Panne de l'exemple 2 : `MIN_FEE = 5`. Une seule cause casse deux tests dans deux fichiers, ce qui justifie `-x` et `--lf`.

### Écarté
- Reprendre le bug d'arrondi : il est corrigé à la fin de la leçon 2.
- Tester `ValueError` : c'est la leçon 5. L'exercice 2 montre seulement qu'une exception pendant un test donne un échec.

### Doutes
- aucun

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : Python 3.14.8, pytest 9.0.3, sur macOS, avec `COLUMNS=80` et `NO_COLOR=1`. Les fichiers ont été extraits de la leçon, puis toute la suite de gestes a été rejouée dans un dossier neuf (`audits/releves/rejeu-2026-12-27.txt`).
- Dans ce fichier de relevés, les chemins réels sont remplacés par des chemins Ubuntu et `platform darwin` par `platform linux`. La leçon ne montre aucun de ces éléments.
- Dans l'extrait de l'erreur de collecte, `…` remplace le chemin du fichier et les lignes internes de Python.
- La différence entre `pytest` et `python -m pytest` a été essayée avec un dossier `tests/` : `pytest` seul donne `No module named 'fees'`, la forme longue réussit.
- L'expression sans guillemets `-k minimum and not receipt` a été essayée : `file or directory not found: and`, code 4.

### Écarté
- Un tableau de toutes les options : il aurait aligné des options sans partir du besoin.

### Doutes
- Rien n'a été lancé sous Ubuntu (WSL). Les messages montrés viennent de pytest, pas du système.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Il cherche les fichiers de tests dans le dossier courant… » | f1 |
| « Il importe chaque fichier et retient les fonctions… » | f3, f4 |
| « Pour voir leurs noms, ajoute `-v`… » | f5, f6 |
| « L'option `-q` raccourcit l'affichage » | f5 |
| « Elle donne le nom du fichier » | f2 |
| « C'est le node id : le fichier, deux fois deux-points… » | f7 |
| « `--collect-only -q` affiche les node ids sans lancer aucun test » | f12, et relevé |
| « L'option `-k` garde les tests dont le nom contient un mot… » | f10, f11 |
| « Tu peux combiner les mots avec `and`, `or` et `not` » | f8 |
| « Les guillemets sont nécessaires dès qu'il y a une espace » | relevé |
| « `-k` regarde aussi le nom du fichier » | f9, et relevé |
| « L'option `-x` arrête tout au premier échec… `--maxfail=2`… » | f13 |
| « Pytest note les échecs… dans `.pytest_cache` » | f16 |
| « L'option `--lf` relance seulement ces tests » | f14 |
| « Pytest relance tous les tests » (sans échec connu) | f15, et relevé |
| « GitHub Actions regardait seulement le code de sortie » | leçon du module 0.2, chapitre 10 |
| Tableau des codes 0, 1, 4 et 5 | f17, f18, f20, f21 |
| « Le code de sortie relevé est `2`… » | relevé, et f19 |
| « `python -m pytest` ajoute le dossier courant… » | f22 |
| « `pytest` seul pourra ne plus trouver `fees.py` » | relevé |
| « pytest est déjà installé » | règle de la formation |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| collecte (de tests) (la) | B | *collection*, *test collection* | Première étape de pytest : il importe les fichiers de tests et dresse la liste des tests à lancer. À ne pas confondre avec la collecte de données | — | 0.3 |
| node id (le) | A | identifiant de nœud | Adresse d'un test pour pytest : le fichier, `::`, puis la fonction (`test_fees.py::test_minimum`) | « nôd aï-di » | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

Version d'avant : `brouillons/v1.mdx`. Les parties ci-dessus décrivent la v1 (elles disent encore `receipt.py`). Nouveaux relevés, dans un dossier neuf, avec `PYTHONDONTWRITEBYTECODE=1` : `audits/releves/rejeu-2026-12-27-v2.txt`. Ils remplacent ceux de la v1.

| Point de la relecture | Suite donnée |
| --- | --- |
| Majeur : `--lf` et « dernier lancement » | Appliqué : liste des échecs connus, dont un test sort quand il réussit. Le cas `-x` seul puis `--lf` a été relevé : un seul test relancé. C'est un relevé, sans renvoi : la page dit « from the last pytest invocation ». Affirmation de f14 ajustée. |
| Majeur : `--lf` à l'étape 2 | Appliqué : `--lf` passe à la collecte dans le schéma, son texte alternatif, son `desc` et le plan. |
| Majeur : préparation du dossier | Appliqué : `code .`, enregistrement, nom changé dans `mkdir` et `cd`, deux messages d'un `.venv` non activé. |
| Majeur : `receipt.py` déjà pris par la leçon 2 | Appliqué, sur décision de l'intégrateur : `ticket.py`, `test_ticket.py`, `build_ticket`, faute volontaire `tiket`. |
| Mineurs : code 2 (tableau et condition), test échoué, durées et date, `-k fees`, « filtre », « ne court pas », schéma opaque | Appliqués. |
| Mineur : glossaire | Laissé à l'intégrateur. Les deux lignes proposées ne changent pas. |

- Règle commune appliquée en plus : Salif est réservé aux 21 000 FCFA. Le client à 1 000 FCFA s'appelle maintenant Aline.
- Refus : aucun.
- Doute : `Command 'python' not found` vient des règles communes (module 0.0). Il n'a pas été relevé ici.
