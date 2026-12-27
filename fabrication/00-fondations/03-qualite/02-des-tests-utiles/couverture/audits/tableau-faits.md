# Tableau des faits — couverture

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il faut lui ajouter **pytest-cov**, un plugin : une extension qui lui donne de nouvelles options. | `pytest-cov-config` | f1 | This plugin provides a clean minimal set of command line options that are added to pytest. | 40% |
| | |  | f2 | Path or package name to measure during execution (multi-allowed). | 10% |
| 2 | ### L'idée : noter les lignes qui passent L'outil travaille en trois temps : 1. | `coverage-howitworks` | f6 | Execution: Coverage.py runs your code, and monitors it to see what lines | 38% |
| | |  | f7 | Analysis: Coverage.py examines your code to determine what lines could | 38% |
| 3 | - : 8 sur 9, soit 89 %. | `coverage-report` | f11 | For each module executed, the report shows the count of executable statements, | 0% |
| | |  | f12 | If you are using branch coverage, then branch statistics will be reported in | 0% |
| 4 | Comme chiffre, elle dit peu de chose sur la qualité des tests. | `fowler-coverage` | f17 | coverage is of little use as a numeric statement of how good your | 100% |
| | |  | f18 | to attain it. The trouble is that high coverage numbers are too easy | 29% |
| 5 | donne le chemin oublié : de la ligne 6 à la ligne 8. | `coverage-report` | f11 | For each module executed, the report shows the count of executable statements, | 25% |
| | |  | f13 | 40->45 means the branch from line 40 to line 45 is missing. | 25% |
| 6 | Le pourcentage additionne maintenant les lignes et les branches : 4 lignes et 1 branche sur 6 possibilités, soit 83 %. | `coverage-branch` | f15 | execution opportunity, as is each branch destination. | 25% |
| | |  | f14 | next line, coverage.py tracks which of those destinations are actually visited, | 12% |
| 7 | L'option fait échouer la commande si le total est plus bas. | `pytest-cov-config` | f4 | Fail if the total coverage is less than MIN. | 50% |
| | |  | f1 | This plugin provides a clean minimal set of command line options that are added to pytest. | 17% |
| 8 | Fowler dit d'ailleurs se méfier d'un chiffre comme 100 %. | `fowler-coverage` | f19 | I would be suspicious of anything like 100% | 62% |
| | |  | f17 | coverage is of little use as a numeric statement of how good your | 38% |
| 9 | L'outil y écrit ses mesures. | `coverage-howitworks` | f6 | Execution: Coverage.py runs your code, and monitors it to see what lines | 33% |
| | |  | f7 | Analysis: Coverage.py examines your code to determine what lines could | 33% |
| 10 | Sans signe , prend le mot suivant comme module à mesurer. | `pytest-cov-config` | f2 | Path or package name to measure during execution (multi-allowed). | 14% |
| | |  | f3 | The --cov option has an optional argument. If it’s your last option in addopts it might eat the next CLI argument | 14% |

## Termes en gras absents du glossaire

- aucun test ne lance
- Il observe.
- Il analyse.
- Il compare.
- , pas une ligne
- comportement
- non couverte
- couverte

## Sorties de commande sans date de relevé

- aucune
