# Tableau des faits — optimiser-boucles

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le temps d'une boucle dépend de deux choses : > temps de la boucle ≈ nombre de tours × travail d'un tour Tu as donc deux voies : accélérer ce qui est lent, ou le faire moins souvent. | `fowler-optim` | f1 | you have two choices: speed up the slow things or do the slow things less often. | 33% |
| | |  | f3 | It’s re- vealing how often an optimization has little—or even a negative—effect. | 6% |
| 2 | Avant d'y toucher, la documentation de Python recommande donc de bons tests. | `python-faq` | f6 | It is highly recommended to have good code coverage (through unit testing or any other technique) before potentially introducing regressions hidden in sophisticated optimizations. | 56% |
| | |  | f7 | When the standard library provides a primitive for doing something, it is likely (although not guaranteed) to be faster than any alternative you may come up with. | 0% |
| 3 | Sans cette mesure, tu sais seulement que ton code est plus difficile à lire. | `fowler-optim` | f4 | all you know for certain is that you’ve made your code harder to read. | 83% |
| | |  | f2 | you measure before and after you’ve ap- plied the optimization. Only then do you know if it’s had any effect. | 33% |
| 4 | Retrouver une clé dans un dictionnaire est en général beaucoup plus rapide que de chercher dans une liste. | `pando-structures` | f9 | This is typically much faster for locating a specific item than searching a list. | 88% |
| 5 | Il a des chances d'être plus rapide que ta version, sans garantie. | `python-faq` | f7 | When the standard library provides a primitive for doing something, it is likely (although not guaranteed) to be faster than any alternative you may come up with. | 40% |
| | |  | f6 | It is highly recommended to have good code coverage (through unit testing or any other technique) before potentially introducing regressions hidden in sophisticated optimizations. | 0% |
| 6 | Les fonctions intégrées comme évitent en général une partie du travail de l'interpréteur. | `pando-builtins` | f10 | are typically implemented in the CPython back-end, so their performance benefits from bypassing the Python interpreter. | 62% |
| 7 | Une optimisation poussée rend souvent le code plus difficile à comprendre. | `pando-optim` | f11 | While advanced optimisations may boost performance, they often come at the cost of making the code harder to understand and maintain. | 57% |
| | |  | f12 | Should effort be expended to optimise a component which occupies 1% of the runtime? | 0% |
| 8 | Une étape qui prend 1 % du temps mérite-t-elle ton effort ? | `pando-optim` | f12 | Should effort be expended to optimise a component which occupies 1% of the runtime? | 60% |
| | |  | f11 | While advanced optimisations may boost performance, they often come at the cost of making the code harder to understand and maintain. | 0% |

## Termes en gras absents du glossaire

- Optimiser
- Fixer un but.
- Avoir des tests verts
- Mesurer.
- Changer une seule chose.
- Relancer les tests, puis mesurer.
- S'arrêter
- après
- Il est juste, mais lent.
- Changer une chose.
- Tests, puis mesure.
- Recommencer.
- chaque
- tous
- Mireille s'arrête là.
- S'arrêter dès qu'on a trouvé
- Employer un outil fourni par Python
- `sum`
- `Counter`
- lent
- B et D
- une seule fois
- dans

## Sorties de commande sans date de relevé

- lecon.mdx:36
- lecon.mdx:266
