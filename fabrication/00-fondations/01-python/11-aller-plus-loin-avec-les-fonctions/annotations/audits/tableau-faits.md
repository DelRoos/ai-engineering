# Tableau des faits — annotations

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Un type hint est une indication facultative écrite dans le code pour préciser le type d'une donnée. | `python-doc-typing` | f6 | They can be used by third party tools such as type checkers, IDEs, linters, etc. | 22% |
| | |  | f5 | The Python runtime does not enforce function and variable type annotations. | 11% |
| 2 | Un type hint est une indication facultative écrite dans le code pour préciser le type d'une donnée. | `pep-0484` | f7 | Of these goals, static analysis is the most important. This includes support for off-line type checkers such as mypy, as well as providing a standard notation that can be used by IDEs for code completion and refactoring. | 22% |
| | |  | f9 | When used in a type hint, the expression None is considered equivalent to type(None). | 22% |
| 3 | Tu écris ensuite un espace et le nom du type attendu. | `python-doc-controlflow-en` | f3 | Parameter annotations are defined by a colon after the parameter name, followed by an expression evaluating to the value of the annotation. | 50% |
| | |  | f4 | Return annotations are defined by a literal ->, followed by an expression, between the parameter list and the colon denoting the end of the def statement. | 33% |
| 4 | Tu places ensuite le type renvoyé, juste avant les deux points de . | `python-doc-controlflow-en` | f3 | Parameter annotations are defined by a colon after the parameter name, followed by an expression evaluating to the value of the annotation. | 38% |
| | |  | f4 | Return annotations are defined by a literal ->, followed by an expression, between the parameter list and the colon denoting the end of the def statement. | 38% |
| 5 | Dans ce cas, tu annotes le retour avec . | `pep-0484` | f9 | When used in a type hint, the expression None is considered equivalent to type(None). | 33% |
| | |  | f7 | Of these goals, static analysis is the most important. This includes support for off-line type checkers such as mypy, as well as providing a standard notation that can be used by IDEs for code completion and refactoring. | 0% |
| 6 | Tu peux aussi annoter une variable locale ou globale avec . | `pep-0526` | f14 | Annotating a local variable will cause the interpreter to treat it as a local, even if it was never assigned to. | 50% |
| | |  | f10 | some_number: int # variable without initial value | 33% |
| 7 | Tu peux même annoter une variable sans valeur initiale en écrivant . | `pep-0526` | f10 | some_number: int # variable without initial value | 71% |
| | |  | f11 | Omitting the initial value leaves the variable uninitialized: | 57% |
| 8 | Mais attention : écrire ne crée pas la variable en mémoire. | `pep-0526` | f15 | print(a) # raises UnboundLocalError | 33% |
| | |  | f10 | some_number: int # variable without initial value | 17% |
| 9 | Sans affectation préalable avec , la lire déclenche une . | `pep-0526` | f15 | print(a) # raises UnboundLocalError | 25% |
| | |  | f10 | some_number: int # variable without initial value | 0% |
| 10 | Python considère aussitôt ce nom comme une variable locale à la fonction. | `pep-0526` | f14 | Annotating a local variable will cause the interpreter to treat it as a local, even if it was never assigned to. | 62% |
| | |  | f10 | some_number: int # variable without initial value | 25% |
| 11 | Si tu essaies de la lire avant de lui donner une valeur, Python lève . | `pep-0526` | f11 | Omitting the initial value leaves the variable uninitialized: | 50% |
| | |  | f12 | other_var: int = 'a' # Flagged as error by type checker, # but OK at runtime. | 25% |
| 12 | Quand Python définit une fonction, il range ses annotations dans un dictionnaire nommé . | `python-doc-controlflow-en` | f2 | Annotations are stored in the __annotations__ attribute of the function as a dictionary and have no effect on any other part of the function. | 38% |
| | |  | f1 | Function annotations are completely optional metadata information about the types used by user-defined functions (see PEP 3107 and PEP 484 for more information). | 25% |
| 13 | Mais Python n'effectue aucune vérification de type pendant l'exécution. | `python-doc-typing` | f5 | The Python runtime does not enforce function and variable type annotations. | 38% |
| | |  | f6 | They can be used by third party tools such as type checkers, IDEs, linters, etc. | 12% |
| 14 | Même si tu écris , Python exécute le programme sans erreur. | `pep-0526` | f12 | other_var: int = 'a' # Flagged as error by type checker, # but OK at runtime. | 33% |
| | |  | f10 | some_number: int # variable without initial value | 17% |
| 15 | Python reste un langage à typage dynamique, et les annotations sont facultatives. | `pep-0484` | f8 | It should also be emphasized that Python will remain a dynamically typed language, and the authors have no desire to ever make type hints mandatory, even by convention. | 86% |
| | |  | f7 | Of these goals, static analysis is the most important. This includes support for off-line type checkers such as mypy, as well as providing a standard notation that can be used by IDEs for code completion and refactoring. | 14% |
| 16 | Au contraire, une annotation Python est lue par tes outils de développement. | `python-doc-typing` | f5 | The Python runtime does not enforce function and variable type annotations. | 17% |
| | |  | f6 | They can be used by third party tools such as type checkers, IDEs, linters, etc. | 17% |
| 17 | Il t'offre ainsi une meilleure **autocomplétion** (*autocompletion*), la liste des propositions affichées pendant la frappe. | `pep-0484` | f7 | Of these goals, static analysis is the most important. This includes support for off-line type checkers such as mypy, as well as providing a standard notation that can be used by IDEs for code completion and refactoring. | 0% |
| | |  | f8 | It should also be emphasized that Python will remain a dynamically typed language, and the authors have no desire to ever make type hints mandatory, even by convention. | 0% |
| 18 | Ensuite, tu peux lancer un **type checker** (en français : vérificateur de types), comme . | `python-doc-typing` | f6 | They can be used by third party tools such as type checkers, IDEs, linters, etc. | 33% |
| | |  | f5 | The Python runtime does not enforce function and variable type annotations. | 11% |
| 19 | Ensuite, tu peux lancer un **type checker** (en français : vérificateur de types), comme . | `pep-0484` | f7 | Of these goals, static analysis is the most important. This includes support for off-line type checkers such as mypy, as well as providing a standard notation that can be used by IDEs for code completion and refactoring. | 11% |
| | |  | f8 | It should also be emphasized that Python will remain a dynamically typed language, and the authors have no desire to ever make type hints mandatory, even by convention. | 11% |

## Termes en gras absents du glossaire

- type hint
- autocomplétion
- type checker

## Sorties de commande sans date de relevé

- aucune
