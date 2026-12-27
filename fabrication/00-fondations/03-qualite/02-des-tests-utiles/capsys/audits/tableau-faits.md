# Tableau des faits — capsys

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Si le test échoue, pytest joint en général ce texte au rapport. | `pytest-capture` | f2 | If a test or a setup method fails its according captured output will usually be shown along with the failure traceback. | 57% |
| | |  | f1 | During test execution any output sent to stdout and stderr is captured. | 14% |
| 2 | Elle ouvre une capture réservée à ce test, que le test peut lire. | `pytest-capture` | f12 | This means that output produced within a test using a capture fixture will still be captured and available via readouterr(), even if global capturing is disabled. | 33% |
| | |  | f1 | During test execution any output sent to stdout and stderr is captured. | 17% |
| 3 | Tu reçois un objet avec deux textes : pour , pour . | `pytest-reference` | f6 | out and err will be text objects. | 0% |
| | |  | f13 | Read and return the captured output so far, resetting the internal buffer. | 0% |
| 4 | Or en ajoute un à la fin de chaque appel. | `python-functions` | f9 | print(*objects, sep=' ', end='\n', file=None, flush=False) | 25% |
| | |  | f10 | is not present or None, sys.stdout will be used. | 0% |
| 5 | Extrait, sortie relevée le 27 décembre 2026 : Le message est correct, mais au mauvais endroit : sans , écrit sur . | `python-functions` | f9 | print(*objects, sep=' ', end='\n', file=None, flush=False) | 9% |
| | |  | f10 | is not present or None, sys.stdout will be used. | 9% |
| 6 | ### Lire vide la capture donne ce qui a été affiché **jusqu'ici**, puis la capture continue. | `pytest-capture` | f7 | The readouterr() call snapshots the output so far - and capturing will be continued. | 56% |
| | |  | f2 | If a test or a setup method fails its according captured output will usually be shown along with the failure traceback. | 11% |
| 7 | La lecture vide la capture : la suivante ne contient que le texte affiché depuis. | `pytest-reference` | f13 | Read and return the captured output so far, resetting the internal buffer. | 25% |
| | |  | f6 | out and err will be text objects. | 12% |
| 8 | L'option arrête cette capture : Essaie : ajoute au début de , puis lance cette commande. | `pytest-capture` | f3 | pytest -s # disable all capturing | 22% |
| | |  | f7 | The readouterr() call snapshots the output so far - and capturing will be continued. | 22% |
| 9 | Elle reste active, même avec . | `pytest-capture` | f12 | This means that output produced within a test using a capture fixture will still be captured and available via readouterr(), even if global capturing is disabled. | 67% |
| | |  | f11 | interface but allows to also capture output from libraries or subprocesses that directly write to operating system level output streams (FD1 and FD2). | 33% |
| 10 | Demande plutôt , une autre fixture de pytest, qui s'emploie de la même façon. | `pytest-capture` | f12 | This means that output produced within a test using a capture fixture will still be captured and available via readouterr(), even if global capturing is disabled. | 25% |
| | |  | f3 | pytest -s # disable all capturing | 12% |

## Termes en gras absents du glossaire

- affiche
- capture
- `capsys`
- Appeler
- Lire
- Comparer
- `==` est précis.
- `in` est souple.
- jusqu'ici
- construit
- les deux flux

## Sorties de commande sans date de relevé

- aucune
