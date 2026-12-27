# Tableau des faits — profiler-code

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il compte combien de fois chaque partie a tourné, et pendant combien de temps. | `python-profile` | f1 | A profile is a set of statistics that describes how often and for how long various parts of the program executed. | 62% |
| | |  | f5 | for the total time spent in the given function (and excluding time made in calls to sub-functions) | 12% |
| 2 | Son cahier contient les appels de fonctions et leurs retours. | `python-profile` | f3 | Deterministic profiling is meant to reflect the fact that all function call, function return, and exception events are monitored, and precise timings are made for the intervals between these events | 50% |
| | |  | f5 | for the total time spent in the given function (and excluding time made in calls to sub-functions) | 17% |
| 3 | Chaque ligne est une fonction : \| Colonne \| Ce qu'elle compte \| \| --- \| --- \| \| \| le nombre d'appels \| \| \| le temps passé **dans la fonction elle-même**, en secondes, sans celles qu'elle appelle \| \| \| le t… | `python-profile` | f6 | is the cumulative time spent in this and all subfunctions (from invocation till exit). | 27% |
| | |  | f5 | for the total time spent in the given function (and excluding time made in calls to sub-functions) | 19% |
| 4 | Une fonction qui s'appelle elle-même porte deux nombres, comme . | `python-profile` | f9 | When there are two numbers in the first column (for example 3/1), it means that the function recursed. | 43% |
| | |  | f5 | for the total time spent in the given function (and excluding time made in calls to sub-functions) | 14% |
| 5 | La fonction qui prend l'essentiel du temps est le **goulot d'étranglement** (*bottleneck*). | `scientific-python` | f24 | is what takes most of our time, a.k.a. the bottleneck. | 86% |
| | |  | f25 | Spending time on the rest of the code is useless. | 0% |
| 6 | L'option écrit le profil dans un fichier au lieu de l'afficher : Ce fichier n'est pas du texte : ne l'ouvre pas dans VS Code. | `python-profile` | f11 | Writes the profile results to a file instead of to stdout. | 40% |
| | |  | f16 | there is no file compatibility guaranteed with future versions of this profiler, and there is no compatibility with files produced by other profilers, or the same profiler run on a different operating system. | 30% |
| 7 | accepte un texte : seules les lignes qui le contiennent sont affichées. | `python-profile` | f15 | or a string that will be interpreted as a regular expression (to pattern match the standard name that is printed). | 50% |
| | |  | f1 | A profile is a set of statistics that describes how often and for how long various parts of the program executed. | 0% |
| 8 | Relis ce fichier sur le PC qui l'a créé, avec le même Python : la compatibilité n'est pas garantie ailleurs. | `python-profile` | f16 | there is no file compatibility guaranteed with future versions of this profiler, and there is no compatibility with files produced by other profilers, or the same profiler run on a different operating system. | 30% |
| | |  | f10 | python -m cProfile [-o output_file] [-s sort_order] (-m module \| myscript.py) | 10% |
| 9 | Il existe des outils qui mesurent chaque ligne. | `mit-missing` | f26 | A more intuitive way of displaying profiling information is to include the time taken per line of code, which is what line profilers do. | 20% |
| 10 | La documentation de Python conseille aussi de bien couvrir le code avant de l'accélérer. | `python-faq` | f22 | You should always find the hot spots in your program before attempting to optimize any code (see the profile module). | 22% |
| | |  | f23 | It is highly recommended to have good code coverage (through unit testing or any other technique) before potentially introducing regressions hidden in sophisticated optimizations. | 22% |
| 11 | Une fonction appelée très souvent, ou qui en appelle beaucoup, accumule en général ce retard. | `python-profile` | f19 | functions that are called many times, or call many functions, will typically accumulate this error. | 33% |
| | |  | f5 | for the total time spent in the given function (and excluding time made in calls to sub-functions) | 22% |
| 12 | D'après sa documentation, il n'est pas fait pour comparer des vitesses. | `python-profile` | f17 | The profiler modules are designed to provide an execution profile for a given program, not for benchmarking purposes | 33% |
| | |  | f12 | This only applies when -o is not supplied. | 17% |
| 13 | Un nombre d'appels surprenant peut signaler une erreur dans le code. | `python-profile` | f20 | Call count statistics can be used to identify bugs in code (surprising counts) | 71% |
| | |  | f4 | for the number of calls. | 29% |

## Termes en gras absents du glossaire

- dans
- dans la fonction elle-même
- De quel côté part le temps ?
- Quelle fonction travaille vraiment ?
- goulot d'étranglement
- qu'est-ce qui se répète ?
- avant
- Total

## Sorties de commande sans date de relevé

- aucune
