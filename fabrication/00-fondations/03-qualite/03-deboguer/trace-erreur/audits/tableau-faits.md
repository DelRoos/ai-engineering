# Tableau des faits — trace-erreur

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Quand une fonction reçoit une valeur interdite, le bug n'est pas chez elle : il est **du côté de l'appel**. | `lippert-debug` | f3 | A method that has a precondition violated indicates a bug in the caller. | 40% |
| 2 | La mauvaise valeur a pu traverser plusieurs fonctions justes avant de faire planter le programme. | `mit-debugging` | f2 | The buggy code may have propagated some bad values through good parts of the program before it eventually failed. | 60% |
| | |  | f1 | The point where the program actually failed, by throwing an exception or producing a wrong answer, isn’t necessarily where the bug is. | 10% |
| 3 | Le module ne convertit rien tout seul : il donne ici des textes. | `python-csv` | f9 | No automatic data type conversion is performed unless the QUOTE_NONNUMERIC format option is specified | 50% |
| | |  | f10 | If fieldnames is omitted, the values in the first row of file f will be used as the fieldnames and will be omitted from the results. | 0% |
| 4 | , de la bibliothèque standard, calcule une moyenne et la donne en nombre à virgule. | `python-statistics` | f11 | Convert data to floats and compute the arithmetic mean. | 43% |
| 5 | Le code d'une bibliothèque très utilisée est sans doute plus fiable que le tien : soupçonne d'abord ton code. | `mit-debugging` | f4 | TypeScript library code is probably more trustworthy than yours. | 50% |
| | |  | f5 | But the calls at the top or bottom of the stack may be library code that you didn’t write. | 20% |
| 6 | Choisis d'abord une frontière vers le **milieu** du trajet : - la valeur y est déjà fausse : le bug est **avant** ; - la valeur y est juste : le bug est **après**. | `mit-debugging` | f6 | To do a binary search, you could divide this dataflow in half, perhaps guessing that the bug is in the connection between the first helper method and the second, and use one of the experiments below (like print statemen… | 23% |
| | |  | f2 | The buggy code may have propagated some bad values through good parts of the program before it eventually failed. | 15% |
| 7 | **Cause :** un de contrôle modifie le programme, et il faut penser à l'enlever. | `mit-debugging` | f8 | It has the disadvantage that it makes a change to the program, which you have to remember to revert. | 71% |
| | |  | f7 | From the answer to that experiment, you would know whether to pursue the bug in the earlier half of the dataflow or the later half. | 29% |

## Termes en gras absents du glossaire

- Attention, ce code contient deux bugs.
- du côté de l'appel
- qui m'a donné cette valeur ?
- naît
- nulle part
- de ton dossier
- frontière
- milieu
- avant
- après

## Sorties de commande sans date de relevé

- lecon.mdx:11
- lecon.mdx:341
