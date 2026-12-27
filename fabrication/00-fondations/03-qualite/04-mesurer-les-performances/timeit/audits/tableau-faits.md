# Tableau des faits — timeit

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le module **timeit**, livré avec Python, applique cette idée à de petits morceaux de code. | `python-timeit` | f1 | This module provides a simple way to time small bits of Python code. | 67% |
| | |  | f2 | If -n is not given, a suitable number of loops is calculated by trying increasing numbers from the sequence 1, 2, 5, 10, 20, 50, … until the total time is at least 0.2 seconds. | 11% |
| 2 | Ce nombre est choisi pour qu'une série dure au moins 0,2 seconde. | `python-timeit` | f2 | If -n is not given, a suitable number of loops is calculated by trying increasing numbers from the sequence 1, 2, 5, 10, 20, 50, … until the total time is at least 0.2 seconds. | 29% |
| | |  | f3 | The loop count, which tells you how many times the statement body was run per timing loop repetition. | 29% |
| 3 | \| Unité affichée \| Nom \| Dans une seconde, il y en a \| \| --- \| --- \| --- \| \| \| milliseconde \| mille \| \| \| microseconde \| un million \| \| \| nanoseconde \| un milliard \| Pour éviter le piège, ajoute aprè… | `python-timeit` | f2 | If -n is not given, a suitable number of loops is calculated by trying increasing numbers from the sequence 1, 2, 5, 10, 20, 50, … until the total time is at least 0.2 seconds. | 6% |
| | |  | f4 | That is, the time the fastest repetition took divided by the loop count. | 6% |
| 4 | Les séries longues viennent en général de ces autres programmes, pas de Python. | `python-timeit` | f6 | higher values in the result vector are typically not caused by variability in Python’s speed, but by other processes interfering with your timing accuracy. | 71% |
| | |  | f1 | This module provides a simple way to time small bits of Python code. | 14% |
| 5 | La préparation, elle, n'est pas chronométrée. | `python-timeit` | f8 | The execution time of setup is excluded from the overall timed execution run. | 67% |
| | |  | f9 | This executes the setup statement once, and then returns the time it takes to execute the main statement a number of times. | 33% |
| 6 | L'outil pyperf affiche plutôt la moyenne et l'écart entre les mesures. | `pyperf-cli` | f16 | It displays the average and the standard deviation | 50% |
| | |  | f17 | pyperf timeit is more reliable and gives a result more representative of a real use case: | 12% |
| 7 | Sortie relevée le 27 décembre 2026 : renvoie la liste des durées, une par série, en secondes. | `python-timeit` | f10 | This is a convenience function that calls the timeit() repeatedly, returning a list of results. | 33% |
| | |  | f3 | The loop count, which tells you how many times the statement body was run per timing loop repetition. | 11% |
| 8 | Sans lui, chaque série fait un million de tours. | `python-timeit` | f13 | timeit.repeat(stmt='pass', setup='pass', timer=<default timer>, repeat=5, number=1000000, globals=None) | 50% |
| | |  | f4 | That is, the time the fastest repetition took divided by the loop count. | 33% |
| 9 | La documentation de Python conseille de chercher d'abord l'endroit qui prend du temps. | `python-faq` | f14 | Making your algorithms faster (or changing to faster ones) can yield much larger benefits than trying to sprinkle micro-optimization tricks all over your code. | 0% |
| | |  | f15 | You should always find the hot spots in your program before attempting to optimize any code (see the profile module). | 0% |

## Termes en gras absents du glossaire

- microseconde
- timeit
- cinq fois
- préparation
- même résultat
- Le nombre de tours
- Les noms
- Le calcul final
- déjà triée

## Sorties de commande sans date de relevé

- aucune
