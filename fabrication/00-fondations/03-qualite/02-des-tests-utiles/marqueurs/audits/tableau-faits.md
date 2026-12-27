# Tableau des faits — marqueurs

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | pytest fournit plusieurs marqueurs tout prêts. | `pytest-mark` | f1 | Here are some of the builtin markers: | 50% |
| | |  | f2 | skip - always skip a test function | 0% |
| 2 | La cause est souvent un bug connu, ou une fonction pas encore écrite. | `pytest-skipping` | f5 | A common example is a test for a feature not yet implemented, or a bug not yet fixed. | 57% |
| | |  | f4 | An xfail means that you expect a test to fail for some reason. | 0% |
| 3 | vaut quand Python tourne directement sous Windows, et sous Linux. | `python-sys` | f22 | Linux 'linux' macOS 'darwin' Windows 'win32' | 50% |
| 4 | suit les règles du système où il tourne, et Ubuntu ne sépare pas les dossiers avec . | `python-pathlib` | f20 | a concrete path for the platform the code is running on. | 29% |
| 5 | Par défaut, pytest ne les montre pas, pour garder une sortie courte. | `pytest-skipping` | f8 | information about skipped/xfailed tests is not shown by default to avoid | 33% |
| | |  | f7 | When a test passes despite being expected to fail (marked with pytest.mark.xfail), | 17% |
| 6 | L'option ajoute un résumé, et la lettre demande tous les tests sauf les réussis. | `pytest-output` | f9 | a - all except pP | 78% |
| | |  | f10 | The -r flag can be used to display a “short test summary info” at the end of the test session, | 22% |
| 7 | Par défaut, il ne rend pas le lancement rouge. | `pytest-skipping` | f8 | information about skipped/xfailed tests is not shown by default to avoid | 25% |
| | |  | f11 | Both XFAIL and XPASS don’t fail the test suite by default. | 25% |
| 8 | L'option change cela : une réussite inattendue devient un échec. | `pytest-skipping` | f12 | This will make XPASS (“unexpectedly passing”) results from this test to fail the test suite. | 29% |
| | |  | f6 | This test will run but no traceback will be reported when it fails. | 14% |
| 9 | Si le test échoue avec une autre exception, pytest le compte comme un échec ordinaire. | `pytest-skipping` | f13 | Then the test will be reported as a regular failure if it fails with an | 78% |
| | |  | f6 | This test will run but no traceback will be reported when it fails. | 22% |
| 10 | regarde les marqueurs. | `pytest-reference` | f17 | Only run tests matching given mark expression. | 50% |
| | |  | f16 | If set to true, markers not registered in the markers section of the configuration file will raise errors. | 0% |
| 11 | Il pourrait s'agir d'une faute de frappe, alors il affiche un avertissement. | `pytest-mark` | f14 | will always emit a warning in order to avoid silently doing something | 25% |
| | |  | f1 | Here are some of the builtin markers: | 0% |
| 12 | Ce nom est accepté depuis pytest 9.0. | `pytest-config` | f19 | Added in version 9.0. | 50% |
| | |  | f18 | by convention resides in the root directory of your repository. | 0% |
| 13 | - donne le nom, puis une description facultative après les deux-points. | `pytest-mark` | f15 | Note that everything past the : after the mark name is an optional description. | 50% |
| | |  | f1 | Here are some of the builtin markers: | 0% |
| 14 | - transforme un marqueur non déclaré en erreur. | `pytest-reference` | f16 | If set to true, markers not registered in the markers section of the configuration file will raise errors. | 80% |
| | |  | f17 | Only run tests matching given mark expression. | 0% |
| 15 | Par convention, ce fichier se place à la racine du dépôt. | `pytest-config` | f18 | by convention resides in the root directory of your repository. | 100% |
| | |  | f19 | Added in version 9.0. | 0% |
| 16 | Or constate que le test échoue, pas forcément pourquoi. | `ganssle-xfail` | f21 | xfail only measures that a test fails, not necessarily why. | 100% |

## Termes en gras absents du glossaire

- marqueur
- `skip`
- `xfail`
- quelle

## Sorties de commande sans date de relevé

- aucune
