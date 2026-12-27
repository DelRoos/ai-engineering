# Tableau des faits — mesurer-temps

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Lire real, user et sys Dans Bash, le shell d'Ubuntu, laisse la commande finir, puis affiche trois durées : - est le **temps écoulé** (*wall-clock time*) : celui que tu verrais sur une montre, du lancement à la fin ;… | `bash-pipelines` | f2 | The statistics currently consist of elapsed (wall-clock) time and user and system time consumed by the command’s execution. | 19% |
| | |  | f1 | If the reserved word time precedes the pipeline, Bash prints timing statistics for the pipeline once it finishes. | 14% |
| 2 | ### Lire real, user et sys Dans Bash, le shell d'Ubuntu, laisse la commande finir, puis affiche trois durées : - est le **temps écoulé** (*wall-clock time*) : celui que tu verrais sur une montre, du lancement à la fin ;… | `bash-variables` | f17 | The number of CPU seconds spent in system mode. | 11% |
| | |  | f3 | The number of CPU seconds spent in user mode. | 8% |
| 3 | ### Lire real, user et sys Dans Bash, le shell d'Ubuntu, laisse la commande finir, puis affiche trois durées : - est le **temps écoulé** (*wall-clock time*) : celui que tu verrais sur une montre, du lancement à la fin ;… | `man-times` | f4 | The tms_stime field contains the CPU time spent executing inside the kernel while performing tasks on behalf of the calling process. | 16% |
| | |  | f18 | The tms_utime field contains the CPU time spent executing instructions of the calling process. | 14% |
| 4 | Seule la **différence** entre deux lectures compte, en secondes. | `python-time` | f6 | point of the returned value is undefined, so that only the difference between the results of two calls is valid. | 57% |
| | |  | f9 | While this function normally returns non-decreasing values, it can return a lower value than a previous call if the system clock has been set back between the two calls. | 29% |
| 5 | Si elle recule, la deuxième lecture peut être plus petite que la première, et ta durée devient négative. | `python-time` | f9 | While this function normally returns non-decreasing values, it can return a lower value than a previous call if the system clock has been set back between the two calls. | 20% |
| | |  | f5 | Return the value (in fractional seconds) of a performance counter, i.e. a clock with the highest available resolution to measure a short duration. | 10% |
| 6 | Dans le Python que tu utilises, ne peut pas reculer. | `python-time` | f8 | On CPython, use the same clock as time.monotonic() and is a monotonic clock, i.e. a clock that cannot go backwards. | 50% |
| | |  | f9 | While this function normally returns non-decreasing values, it can return a lower value than a previous call if the system clock has been set back between the two calls. | 25% |
| 7 | Pour un programme de moins d'une seconde sur un portable, un écart de 5 % dans les deux sens est normal. | `algorithmica-noise` | f12 | When you run a program on a laptop for under a second, a ±5% fluctuation in performance is completely normal. | 67% |
| | |  | f13 | a good benchmark should be application-specific, and use the dataset that is as representing of your real use case as possible. | 0% |
| 8 | S'il est bien plus long que les suivants, ne le garde pas ; - **l'affichage** dans la partie mesurée ; - **des données trop petites** : mesure avec un fichier proche du vrai. | `algorithmica-noise` | f13 | a good benchmark should be application-specific, and use the dataset that is as representing of your real use case as possible. | 13% |
| | |  | f12 | When you run a program on a laptop for under a second, a ±5% fluctuation in performance is completely normal. | 0% |
| 9 | Les valeurs hautes viennent en général des autres programmes, pas de Python lui-même. | `python-timeit` | f10 | higher values in the result vector are typically not caused by variability in Python’s speed, but by other processes interfering with your timing accuracy. | 78% |
| | |  | f11 | So the min() of the result is probably the only number you should be interested in. | 0% |
| 10 | Un code très optimisé est souvent plus difficile à comprendre et à maintenir. | `pando-optimisation` | f14 | While advanced optimisations may boost performance, they often come at the cost of making the code harder to understand and maintain. | 71% |
| | |  | f15 | if your code is spending 60 seconds waiting to download data files and then 1 second to analyse that data, then optimizing your data analysis code won’t make much of a difference. | 14% |
| 11 | Il doit chercher ce que le script attend, par exemple un téléchargement. | `pando-optimisation` | f15 | if your code is spending 60 seconds waiting to download data files and then 1 second to analyse that data, then optimizing your data analysis code won’t make much of a difference. | 33% |
| | |  | f14 | While advanced optimisations may boost performance, they often come at the cost of making the code harder to understand and maintain. | 0% |

## Termes en gras absents du glossaire

- note ton pari
- temps écoulé
- temps processeur
- calcule
- attend
- tous les deux
- avant chaque étape
- les autres programmes
- le premier lancement
- l'affichage
- des données trop petites
- la plus petite durée
- plus que doubler
- un but chiffré avant

## Sorties de commande sans date de relevé

- aucune
