# Journal de production — `0.1/plusieurs-exceptions`

## Plan

### Décisions
- Fil rouge : script de gestion d'une petite boutique et d'un point mobile money tenue par Aminata à Bouaké (Côte d'Ivoire) : lecture de tarifs, calcul de commande, partage de facture.
- Progression pédagogique :
  1. Plusieurs clauses `except` à la suite (une réaction par erreur).
  2. Regroupement dans une seule clause avec un tuple `except (TypeA, TypeB):` (en insistant sur les parenthèses pour Python 3.11+).
  3. Hiérarchie simplifiée des exceptions (`BaseException` -> `KeyboardInterrupt` à part, `Exception` -> `OSError` -> `FileNotFoundError`/`PermissionError`, `LookupError` -> `KeyError`/`IndexError`, `ValueError`) expliquée sans jargon POO (car `classes` est au chapitre 15).
  4. Règle d'ordre du plus spécifique au plus général, illustrée par le piège d'un `OSError` placé avant `FileNotFoundError`.
- Schéma SVG : montre à la fois la hiérarchie des familles (`OSError`, `LookupError`, `ValueError` sous `Exception`, et `KeyboardInterrupt` sous `BaseException`) et la flèche de lecture de haut en bas pour l'ordre des `except`.

### Écarté
- Syntaxe sans parenthèses `except A, B:` (PEP 758, Python 3.14+) : la formation cible Python 3.11+ et `except (A, B):` fonctionne dans toutes les versions 3.x.
- `else` et `finally` : vus dans la leçon suivante (`else-finally`).
- `raise` et exceptions personnalisées : vus dans les leçons suivantes (`raise`, `exceptions-perso`).
- Groupes d'exceptions (`except*`, `ExceptionGroup`) : hors programme pour ce niveau débutant.

### Doutes
- Aucun doute technique sur les faits : tous vérifiés dans `errors.html` et `exceptions.html`.

## Rédaction

### Décisions
- La leçon reste centrée sur un seul sujet : attraper plusieurs sortes d'erreurs avec `try` / `except` (clauses multiples, regroupement par tuple, hiérarchie et ordre).
- Chaque exemple de code est autonome et exécutable (y compris `ordre_clauses.py` qui ouvre un fichier inexistant pour démontrer la capture de `FileNotFoundError` vs `OSError`).
- Les termes nouveaux (**PermissionError**, **LookupError**, **Exception**) sont définis à leur première apparition et seront ajoutés à `docs/glossaire.md` lors de l'assemblage.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Une même instruction `try` peut contenir plusieurs clauses `except`… » | f1 |
| « Pour un même `try`, une seule clause `except` au maximum est exécutée. » | f2 |
| « Par ailleurs, une clause `except` surveille uniquement le bloc `try` d'origine… » | f3 |
| « Python autorise alors une même clause `except` à nommer plusieurs exceptions… » | f4 |
| « Pour rester compatible avec Python 3.11 et les versions suivantes… » | règle de la formation |
| « Les exceptions ne forment pas une simple liste plate : elles sont organisées en arbre… » | f5, f10, f14 |
| « Lorsqu'une clause `except` nomme une catégorie parente, elle attrape… » | f5 |
| « En revanche, l'inverse est faux : nommer une exception enfant… » | f5 |
| « `OSError` regroupe les erreurs liées au système d'exploitation… » | f10, f11, f12, f13 |
| « `LookupError` regroupe les erreurs de recherche dans une collection… » | f14, f15 |
| « `ValueError` signale qu'une fonction a reçu une valeur du bon type… » | f16 |
| « `Exception` est la catégorie générale qui coiffe presque toutes les erreurs non fatales… » | f7 |
| « Tout au sommet de l'arbre se trouve `BaseException`. » | f7 |
| « Elle contient `Exception`, mais aussi deux cas spéciaux placés à part : `KeyboardInterrupt`… » | f8 |
| « Python sépare ces deux cas d'`Exception` exprès… » | f8 |
| « Puisque Python s'arrête à la première clause `except` qui correspond… » | f6 |
| « De plus, la documentation officielle recommande de rester le plus précis possible… » | f9 |
