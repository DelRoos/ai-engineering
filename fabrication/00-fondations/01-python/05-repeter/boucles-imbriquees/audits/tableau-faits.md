# Tableau des faits — boucles-imbriquees

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | La documentation officielle précise que ce bloc indenté peut contenir d'autres instructions composées. | `python-reference-compound` | f1 | Only the latter form of a suite can contain nested compound statements; | 40% |
| | |  | f2 | This repeats for each item provided by the iterator. | 10% |
| 2 | La boucle interne exécute alors *tous* ses tours du début à la fin. | `python-reference-compound` | f2 | This repeats for each item provided by the iterator. | 12% |
| | |  | f3 | The for-loop makes assignments to the variables in the target list. This overwrites all previous assignments to those variables including those made in the suite of the for-loop: | 12% |
| 3 | C'est le cas dans le tutoriel officiel de Python. | `python-tutorial-controlflow` | f6 | This is exemplified in the following for loop, which searches for prime numbers: | 60% |
| 4 | D'après la référence du langage Python, termine uniquement la boucle englobante la plus proche. | `python-reference-simple` | f4 | It terminates the nearest enclosing loop, skipping the optional else clause if the loop has one. | 56% |
| | |  | f5 | It continues with the next cycle of the nearest enclosing loop. | 33% |
| 5 | De même, passe directement au tour suivant de la boucle englobante la plus proche. | `python-reference-simple` | f5 | It continues with the next cycle of the nearest enclosing loop. | 88% |
| | |  | f4 | It terminates the nearest enclosing loop, skipping the optional else clause if the loop has one. | 38% |
| 6 | Le tutoriel officiel de Python illustre ce comportement sur la recherche de nombres premiers. | `python-tutorial-controlflow` | f6 | This is exemplified in the following for loop, which searches for prime numbers: | 50% |
| 7 | ### Choisir des noms de variables distincts Une boucle réaffecte sa variable de contrôle à chaque tour. | `python-reference-compound` | f3 | The for-loop makes assignments to the variables in the target list. This overwrites all previous assignments to those variables including those made in the suite of the for-loop: | 60% |
| | |  | f2 | This repeats for each item provided by the iterator. | 20% |
| 8 | Cette affectation écrase toute valeur précédente gardée dans cette variable, même si elle vient du bloc de la boucle. | `python-reference-compound` | f3 | The for-loop makes assignments to the variables in the target list. This overwrites all previous assignments to those variables including those made in the suite of the for-loop: | 55% |
| | |  | f2 | This repeats for each item provided by the iterator. | 18% |

## Termes en gras absents du glossaire

- boucle imbriquée
- boucle externe
- boucle interne

## Sorties de commande sans date de relevé

- aucune
