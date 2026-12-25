# Tableau des faits — decouper

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Découper un problème consiste à séparer un grand traitement en plusieurs petites étapes simples. | `python-howto-functional` | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 30% |
| | |  | f1 | Functional programming decomposes a problem into a set of functions. Ideally, functions only take inputs and produce outputs, and don’t have any internal state that affects the output produced for a given input. | 10% |
| 2 | Chaque étape devient une fonction courte qui reçoit des données en entrée et renvoie un seul résultat clair en sortie. | `python-howto-functional` | f3 | Debugging is simplified because functions are generally small and clearly specified. When a program doesn’t work, each function is an interface point where you can check that the data are correct. You can look at the in… | 23% |
| | |  | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 8% |
| 3 | Au lieu d'écrire une grosse fonction qui fait tout en même temps, tu construis plusieurs petites briques spécialisées. | `python-howto-functional` | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 23% |
| | |  | f3 | Debugging is simplified because functions are generally small and clearly specified. When a program doesn’t work, each function is an interface point where you can check that the data are correct. You can look at the in… | 15% |
| 4 | Chaque brique accomplit une seule tâche bien définie. | `python-howto-functional` | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 14% |
| | |  | f3 | Debugging is simplified because functions are generally small and clearly specified. When a program doesn’t work, each function is an interface point where you can check that the data are correct. You can look at the in… | 14% |
| 5 | Le Zen de Python (PEP 20) résume cette philosophie en deux principes célèbres. | `pep-20` | f9 | Simple is better than complex. Complex is better than complicated. Flat is better than nested. | 38% |
| | |  | f10 | If the implementation is easy to explain, it may be a good idea. | 38% |
| 6 | Simple vaut mieux que complexe, et plat vaut mieux qu'imbriqué. | `pep-20` | f9 | Simple is better than complex. Complex is better than complicated. Flat is better than nested. | 100% |
| | |  | f10 | If the implementation is easy to explain, it may be a good idea. | 0% |
| 7 | Donner une seule responsabilité par fonction Une petite fonction doit faire une seule chose, et la faire bien. | `python-howto-functional` | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 44% |
| | |  | f3 | Debugging is simplified because functions are generally small and clearly specified. When a program doesn’t work, each function is an interface point where you can check that the data are correct. You can look at the in… | 11% |
| 8 | Elle est plus facile à spécifier, à écrire et à lire qu'une longue fonction complexe. | `python-howto-functional` | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 75% |
| | |  | f3 | Debugging is simplified because functions are generally small and clearly specified. When a program doesn’t work, each function is an interface point where you can check that the data are correct. You can look at the in… | 12% |
| 9 | Le guide PEP 8 rappelle que le code est lu bien plus souvent qu'il n'est écrit. | `pep-8` | f8 | One of Guido’s key insights is that code is read much more often than it is written. | 67% |
| | |  | f7 | Function names should be lowercase, with words separated by underscores as necessary to improve readability. | 11% |
| 10 | Choisis donc un nom en , en minuscules avec des tirets bas. | `pep-8` | f7 | Function names should be lowercase, with words separated by underscores as necessary to improve readability. | 50% |
| | |  | f8 | One of Guido’s key insights is that code is read much more often than it is written. | 0% |
| 11 | Le Zen de Python ajoute que si une fonction est facile à expliquer, c'est souvent une bonne piste. | `pep-20` | f10 | If the implementation is easy to explain, it may be a good idea. | 60% |
| | |  | f9 | Simple is better than complex. Complex is better than complicated. Flat is better than nested. | 20% |
| 12 | Sépare aussi chaque fonction par des lignes vides, comme le conseille le tutoriel officiel Python. | `python-tutorial-controlflow` | f6 | Use blank lines to separate functions and classes, and larger blocks of code inside functions. | 45% |
| 13 | Garde tes fonctions de calcul pures : elles reçoivent des données et renvoient un résultat avec . | `python-howto-functional` | f1 | Functional programming decomposes a problem into a set of functions. Ideally, functions only take inputs and produce outputs, and don’t have any internal state that affects the output produced for a given input. | 12% |
| | |  | f3 | Debugging is simplified because functions are generally small and clearly specified. When a program doesn’t work, each function is an interface point where you can check that the data are correct. You can look at the in… | 12% |
| 14 | Cette capacité à combiner des briques simples pour bâtir un programme plus grand s'appelle la **composabilité** (*composability*). | `python-howto-functional` | f5 | Over time you’ll form a personal library of utilities. Often you’ll assemble new programs by arranging existing functions in a new configuration and writing a few functions specialized for the current task. | 10% |
| | |  | f1 | Functional programming decomposes a problem into a set of functions. Ideally, functions only take inputs and produce outputs, and don’t have any internal state that affects the output produced for a given input. | 0% |
| 15 | Chaque petite fonction forme un point de contrôle clair entre ses entrées et sa sortie. | `python-howto-functional` | f3 | Debugging is simplified because functions are generally small and clearly specified. When a program doesn’t work, each function is an interface point where you can check that the data are correct. You can look at the in… | 40% |
| | |  | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 20% |
| 16 | Tu isoles ainsi tout de suite la fonction coupable. | `python-howto-functional` | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 17% |
| | |  | f3 | Debugging is simplified because functions are generally small and clearly specified. When a program doesn’t work, each function is an interface point where you can check that the data are correct. You can look at the in… | 17% |
| 17 | Un test unitaire vérifie une seule fonction isolée en lui donnant une entrée choisie et en contrôlant sa sortie. | `python-howto-functional` | f4 | Testing is easier because each function is a potential subject for a unit test. Functions don’t depend on system state that needs to be replicated before running a test; instead you only have to synthesize the right inp… | 25% |
| | |  | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 17% |
| 18 | Tu n'as pas besoin de simuler tout le programme pour tester si la remise s'applique bien à 10 000 FCFA. | `python-howto-functional` | f4 | Testing is easier because each function is a potential subject for a unit test. Functions don’t depend on system state that needs to be replicated before running a test; instead you only have to synthesize the right inp… | 9% |
| | |  | f1 | Functional programming decomposes a problem into a set of functions. Ideally, functions only take inputs and produce outputs, and don’t have any internal state that affects the output produced for a given input. | 0% |
| 19 | Enfin, tu te constitues peu à peu une boîte à outils réutilisable. | `python-howto-functional` | f1 | Functional programming decomposes a problem into a set of functions. Ideally, functions only take inputs and produce outputs, and don’t have any internal state that affects the output produced for a given input. | 0% |
| | |  | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 0% |
| 20 | Tu pourras reprendre ou dans le bilan de la semaine ou du mois sans réécrire une seule ligne. | `python-howto-functional` | f2 | A more practical benefit of functional programming is that it forces you to break apart your problem into small pieces. Programs are more modular as a result. It’s easier to specify and write a small function that does … | 12% |
| | |  | f1 | Functional programming decomposes a problem into a set of functions. Ideally, functions only take inputs and produce outputs, and don’t have any internal state that affects the output produced for a given input. | 0% |

## Termes en gras absents du glossaire

- modularité
- composabilité
- test unitaire

## Sorties de commande sans date de relevé

- aucune
