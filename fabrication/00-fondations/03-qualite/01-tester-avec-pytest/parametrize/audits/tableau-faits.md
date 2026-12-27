# Tableau des faits — parametrize

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Ici, il reçoit deux arguments : - **les noms**, dans un seul texte, séparés par une virgule : ; - **les valeurs**, dans une liste. | `pytest-reference` | f1 | A comma-separated string denoting one or more argument names, or | 36% |
| | |  | f2 | If only one argname was specified argvalues is a list of values. | 27% |
| 2 | Pendant la collecte, il lit la liste, avant de lancer le moindre test. | `pytest-reference` | f4 | The list of argvalues determines how often a test is invoked with | 25% |
| | |  | f5 | during the collection phase. | 25% |
| 3 | Pour des nombres et des textes, ce nom reprend les valeurs. | `pytest-exemples` | f8 | Numbers, strings, booleans and None will have their usual string representation | 40% |
| | |  | f6 | pytest will build a string that is the test ID for each set of values in a | 20% |
| 4 | L'image a une limite : pytest ne photocopie pas les valeurs elles-mêmes, il les transmet telles quelles. | `pytest-parametrize` | f11 | Parameter values are passed as-is to tests (no copy whatsoever). | 33% |
| | |  | f12 | pytest by default escapes any non-ascii characters used in unicode strings | 11% |
| 5 | Ici, pytest colle les valeurs avec un tiret. | `pytest-reference` | f2 | If only one argname was specified argvalues is a list of values. | 20% |
| | |  | f3 | N-tuples, where each tuple-element specifies a value for its | 20% |
| 6 | Si aucun fichier ne correspond, Bash laisse par défaut le texte tel quel. | `bash-filename-expansion` | f14 | If no matching filenames are found, and the shell option nullglob is disabled, the word is left unchanged. | 89% |
| 7 | Mais zsh, le shell par défaut des comptes créés sur Mac depuis macOS 10.15, refuse. | `apple-zsh` | f16 | est le shell par défaut pour tous les comptes d’utilisateur nouvellement créés, à partir de macOS 10.15. | 80% |
| 8 | Le nom reste ainsi à côté des données. | `pytest-exemples` | f10 | together with the actual data, instead of listing them separately. | 20% |
| | |  | f6 | pytest will build a string that is the test ID for each set of values in a | 0% |
| 9 | La liste contient alors de simples valeurs, sans tuple. | `pytest-reference` | f2 | If only one argname was specified argvalues is a list of values. | 67% |
| | |  | f3 | N-tuples, where each tuple-element specifies a value for its | 50% |
| 10 | L'option cherche aussi dans ces noms : lance deux tests, un de chaque côté du bord. | `pytest-exemples` | f6 | pytest will build a string that is the test ID for each set of values in a | 10% |
| | |  | f7 | These IDs can be used with -k to select specific cases | 0% |
| 11 | Par défaut, pytest remplace les caractères accentués par un code. | `pytest-parametrize` | f12 | pytest by default escapes any non-ascii characters used in unicode strings | 83% |
| | |  | f17 | the test case code mutates it, the mutations will be reflected in subsequent | 17% |
| 12 | Sinon, il cherche une fixture de ce nom. | `pytest-fixtures` | f15 | searches for fixtures that have the same names as those parameters | 25% |
| 13 | Tu verras parfois deux empilés sur une fonction : pytest essaie alors toutes les combinaisons. | `pytest-parametrize` | f13 | To get all combinations of multiple parametrized arguments you can stack | 20% |
| | |  | f12 | pytest by default escapes any non-ascii characters used in unicode strings | 10% |

## Termes en gras absents du glossaire

- `parametrize`
- les noms
- les valeurs
- deux
- quatre
- pourquoi
- la même

## Sorties de commande sans date de relevé

- aucune
