# Tableau des faits — lambda

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | On les appelle des **fonctions anonymes** (*anonymous functions*). | `python-doc-controlflow-en` | f1 | Small anonymous functions can be created with the lambda keyword. | 80% |
| | |  | f2 | Lambda functions can be used wherever function objects are required. | 40% |
| 2 | On les appelle des **fonctions anonymes** (*anonymous functions*). | `python-doc-controlflow-fr` | f13 | Avec le mot-clé lambda, vous pouvez créer de petites fonctions anonymes. | 40% |
| 3 | Contrairement à un bout de papier, une fonction reste un véritable objet fonction en Python. | `python-ref-expressions` | f7 | The expression lambda parameters: expression yields a function object. The unnamed object behaves like a function object defined with: | 25% |
| | |  | f6 | lambda_expr: "lambda" [parameter_list] ":" expression | 0% |
| 4 | On écrit le mot-clé , une liste optionnelle de paramètres, deux-points, puis une seule expression. | `python-ref-expressions` | f6 | lambda_expr: "lambda" [parameter_list] ":" expression | 73% |
| | |  | f7 | The expression lambda parameters: expression yields a function object. The unnamed object behaves like a function object defined with: | 9% |
| 5 | Enfin, il évalue l'expression à droite des deux-points et renvoie automatiquement le résultat. | `python-ref-expressions` | f6 | lambda_expr: "lambda" [parameter_list] ":" expression | 22% |
| | |  | f7 | The expression lambda parameters: expression yields a function object. The unnamed object behaves like a function object defined with: | 0% |
| 6 | Techniquement, c'est un raccourci d'écriture, appelé sucre syntaxique, pour une définition de fonction normale. | `python-doc-controlflow-en` | f3 | They are syntactically restricted to a single expression. Semantically, they are just syntactic sugar for a normal function definition. | 50% |
| | |  | f2 | Lambda functions can be used wherever function objects are required. | 10% |
| 7 | En interne, cette fonction sans nom se comporte comme une fonction dont le nom générique serait . | `python-ref-expressions` | f7 | The expression lambda parameters: expression yields a function object. The unnamed object behaves like a function object defined with: | 38% |
| | |  | f6 | lambda_expr: "lambda" [parameter_list] ":" expression | 0% |
| 8 | Comme une fonction imbriquée, elle peut aussi lire les variables définies dans la portée englobante. | `python-doc-controlflow-en` | f4 | Like nested function definitions, lambda functions can reference variables from the containing scope: | 40% |
| | |  | f2 | Lambda functions can be used wherever function objects are required. | 10% |
| 9 | Une fonction est limitée par la grammaire à une seule expression. | `python-doc-controlflow-en` | f3 | They are syntactically restricted to a single expression. Semantically, they are just syntactic sugar for a normal function definition. | 60% |
| | |  | f2 | Lambda functions can be used wherever function objects are required. | 20% |
| 10 | Elle ne peut contenir aucune instruction (*statement*) ni aucune annotation de type. | `python-ref-expressions` | f8 | Note that functions created with lambda expressions cannot contain statements or annotations. | 14% |
| | |  | f6 | lambda_expr: "lambda" [parameter_list] ":" expression | 0% |
| 11 | Son usage le plus courant consiste à passer une règle courte en argument à une autre fonction. | `python-doc-controlflow-en` | f5 | Another use is to pass a small function as an argument. For instance, list.sort() takes a sorting key function key which can be a lambda function: | 56% |
| | |  | f2 | Lambda functions can be used wherever function objects are required. | 11% |
| 12 | Le guide de style **PEP 8** interdit formellement d'écrire et demande d'utiliser . | `pep-0008` | f9 | Always use a def statement instead of an assignment statement that binds a lambda expression directly to an identifier: | 38% |
| | |  | f10 | The first form means that the name of the resulting function object is specifically ‘f’ instead of the generic ‘<lambda>’. This is more useful for tracebacks and string representations in general. | 0% |
| 13 | De plus, avec , la fonction garde son vrai nom dans les messages d'erreur ( ), au lieu d'afficher . | `pep-0008` | f10 | The first form means that the name of the resulting function object is specifically ‘f’ instead of the generic ‘<lambda>’. This is more useful for tracebacks and string representations in general. | 50% |
| | |  | f9 | Always use a def statement instead of an assignment statement that binds a lambda expression directly to an identifier: | 12% |
| 14 | Il passe une à l'argument de . | `python-howto-sorting` | f12 | sorted(student_tuples, key=lambda student: student[2]) # sort by age | 50% |
| 15 | Une n'accepte qu'une seule expression, jamais d'instruction. | `python-ref-expressions` | f6 | lambda_expr: "lambda" [parameter_list] ":" expression | 17% |
| | |  | f7 | The expression lambda parameters: expression yields a function object. The unnamed object behaves like a function object defined with: | 17% |

## Termes en gras absents du glossaire

- lambda
- fonctions anonymes

## Sorties de commande sans date de relevé

- aucune
