# Tableau des faits — verification

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Si tous les tests réussissent, renvoie . | `pytest-exit-codes` | f1 | All tests were collected and passed successfully | 50% |
| | |  | f2 | Tests were collected and run but some of the tests failed | 25% |
| 2 | Si au moins un test échoue, il renvoie . | `pytest-exit-codes` | f2 | Tests were collected and run but some of the tests failed | 50% |
| | |  | f3 | No tests were collected | 25% |
| 3 | S'il ne trouve aucun test, il renvoie . | `pytest-exit-codes` | f2 | Tests were collected and run but some of the tests failed | 20% |
| | |  | f3 | No tests were collected | 20% |
| 4 | - ** ** ( ) analyse les fichiers ou dossiers Python que tu lui indiques. | `ruff-linter` | f4 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 67% |
| | |  | f5 | Ruff's linter uses Flake8-style rule codes: an alphabetic prefix followed by digits (e.g., F401). | 0% |
| 5 | Il affiche des codes de règle courts de style Flake8, composés de lettres suivies de chiffres comme . | `ruff-linter` | f5 | Ruff's linter uses Flake8-style rule codes: an alphabetic prefix followed by digits (e.g., F401). | 73% |
| | |  | f4 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 0% |
| 6 | Sinon, il affiche les codes de règle à corriger. | `ruff-linter` | f5 | Ruff's linter uses Flake8-style rule codes: an alphabetic prefix followed by digits (e.g., F401). | 20% |
| | |  | f4 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 0% |
| 7 | **Symptôme** : dit que le dossier n'existe pas, ou s'arrête sans trouver de tests (code 5). | `pytest-exit-codes` | f1 | All tests were collected and passed successfully | 25% |
| | |  | f2 | Tests were collected and run but some of the tests failed | 25% |

## Termes en gras absents du glossaire

- `pytest`
- code de sortie
- `ruff`

## Sorties de commande sans date de relevé

- aucune
