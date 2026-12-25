# Tableau des faits — comprehensions-imbriquees

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Filtrer avec en fin de compréhension Pour ne garder que certains éléments, tu ajoutes une clause après la clause . | `python-reference-expressions` | f10 | Generally, a comprehension’s initial for clause may be followed by zero or more additional for or if clauses. | 22% |
| | |  | f12 | Aside from the iterable expression in the leftmost for clause, the comprehension is executed in a separate implicitly nested scope. This ensures that names assigned to in the target list don’t “leak” into the enclosing … | 22% |
| 2 | À chaque tour, Python teste cette condition avant d'ajouter l'élément. | `python-reference-expressions` | f9 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 62% |
| | |  | f13 | The expression x if C else y first evaluates the condition, C rather than x. If C is true, x is evaluated and its value is returned; otherwise, y is evaluated and its value is returned. | 25% |
| 3 | Si la condition est fausse, Python ignore cet élément et passe au suivant. | `python-reference-expressions` | f9 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 38% |
| | |  | f13 | The expression x if C else y first evaluates the condition, C rather than x. If C is true, x is evaluated and its value is returned; otherwise, y is evaluated and its value is returned. | 25% |
| 4 | La liste de départ reste intacte, car Python construit toujours une nouvelle liste. | `python-tutorial-datastructures` | f2 | The result will be a new list resulting from evaluating the expression in the context of the for and if clauses which follow it. | 22% |
| | |  | f1 | A list comprehension consists of brackets containing an expression followed by a for clause, then zero or more for or if clauses. | 11% |
| 5 | Tu peux aussi enchaîner plusieurs clauses à la suite. | `python-tutorial-datastructures` | f1 | A list comprehension consists of brackets containing an expression followed by a for clause, then zero or more for or if clauses. | 33% |
| | |  | f2 | The result will be a new list resulting from evaluating the expression in the context of the for and if clauses which follow it. | 17% |
| 6 | Elle s'écrit . | `python-reference-expressions` | f8 | The for clause may be followed by an if clause with an expression. | 0% |
| | |  | f9 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 0% |
| 7 | Python évalue d'abord la condition, puis choisit l'une des deux valeurs. | `python-reference-expressions` | f13 | The expression x if C else y first evaluates the condition, C rather than x. If C is true, x is evaluated and its value is returned; otherwise, y is evaluated and its value is returned. | 56% |
| | |  | f9 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 11% |
| 8 | Une compréhension accepte plusieurs clauses à la suite, et même des entre elles. | `python-reference-expressions` | f10 | Generally, a comprehension’s initial for clause may be followed by zero or more additional for or if clauses. | 43% |
| | |  | f11 | The elements of the new container are those that would be produced by considering each of the for or if clauses a block, nesting from left to right, and evaluating the expression to produce an element (or dictionary ent… | 14% |
| 9 | Python les lit de gauche à droite, exactement dans le même ordre que des boucles imbriquées. | `python-tutorial-datastructures` | f3 | Note how the order of the for and if statements is the same in both these snippets. | 44% |
| | |  | f4 | If the expression is a tuple (e.g. the (x, y) in the previous example), it must be parenthesized. | 11% |
| 10 | Python les lit de gauche à droite, exactement dans le même ordre que des boucles imbriquées. | `python-reference-expressions` | f11 | The elements of the new container are those that would be produced by considering each of the for or if clauses a block, nesting from left to right, and evaluating the expression to produce an element (or dictionary ent… | 22% |
| | |  | f13 | The expression x if C else y first evaluates the condition, C rather than x. If C is true, x is evaluated and its value is returned; otherwise, y is evaluated and its value is returned. | 11% |
| 11 | À chaque fois que Python atteint le niveau le plus interne, il évalue l'expression du début. | `python-reference-expressions` | f11 | The elements of the new container are those that would be produced by considering each of the for or if clauses a block, nesting from left to right, and evaluating the expression to produce an element (or dictionary ent… | 56% |
| | |  | f13 | The expression x if C else y first evaluates the condition, C rather than x. If C is true, x is evaluated and its value is returned; otherwise, y is evaluated and its value is returned. | 22% |
| 12 | Si l'expression au début construit un tuple, entoure-le de parenthèses. | `python-tutorial-datastructures` | f4 | If the expression is a tuple (e.g. the (x, y) in the previous example), it must be parenthesized. | 50% |
| | |  | f2 | The result will be a new list resulting from evaluating the expression in the context of the for and if clauses which follow it. | 17% |
| 13 | Par ailleurs, chaque clause peut être suivie de son propre filtre . | `python-reference-expressions` | f8 | The for clause may be followed by an if clause with an expression. | 50% |
| | |  | f10 | Generally, a comprehension’s initial for clause may be followed by zero or more additional for or if clauses. | 50% |
| 14 | À l'exception du premier itérable, la compréhension s'exécute dans une portée isolée. | `python-reference-expressions` | f12 | Aside from the iterable expression in the leftmost for clause, the comprehension is executed in a separate implicitly nested scope. This ensures that names assigned to in the target list don’t “leak” into the enclosing … | 100% |
| | |  | f10 | Generally, a comprehension’s initial for clause may be followed by zero or more additional for or if clauses. | 14% |
| 15 | Les variables de boucle internes n'écrasent pas une variable du même nom située en dehors. | `python-reference-expressions` | f12 | Aside from the iterable expression in the leftmost for clause, the comprehension is executed in a separate implicitly nested scope. This ensures that names assigned to in the target list don’t “leak” into the enclosing … | 22% |
| | |  | f8 | The for clause may be followed by an if clause with an expression. | 0% |
| 16 | ### Imbriquer une compréhension dans une autre L'expression initiale d'une compréhension peut être n'importe quelle expression Python, y compris une autre compréhension de liste. | `python-tutorial-datastructures` | f5 | The initial expression in a list comprehension can be any arbitrary expression, including another list comprehension. | 86% |
| | |  | f4 | If the expression is a tuple (e.g. the (x, y) in the previous example), it must be parenthesized. | 36% |
| 17 | Avec des crochets imbriqués, la compréhension interne s'exécute en entier à chaque tour de la boucle externe. | `python-tutorial-datastructures` | f1 | A list comprehension consists of brackets containing an expression followed by a for clause, then zero or more for or if clauses. | 20% |
| | |  | f6 | As we saw in the previous section, the inner list comprehension is evaluated in the context of the for that follows it, so this example is equivalent to: | 20% |
| 18 | Tu peux échanger ses lignes et ses colonnes avec . | `python-tutorial-datastructures` | f1 | A list comprehension consists of brackets containing an expression followed by a for clause, then zero or more for or if clauses. | 0% |
| | |  | f2 | The result will be a new list resulting from evaluating the expression in the context of the for and if clauses which follow it. | 0% |
| 19 | Cette forme permet de bâtir une grille de tarifs ou de transposer les lignes et les colonnes d'un tableau. | `python-tutorial-datastructures` | f7 | In the real world, you should prefer built-in functions to complex flow statements. The zip() function would do a great job for this use case: | 10% |
| | |  | f1 | A list comprehension consists of brackets containing an expression followed by a for clause, then zero or more for or if clauses. | 0% |
| 20 | Pour transposer un tableau dans un vrai programme, la documentation Python conseille plutôt la fonction intégrée . | `python-tutorial-datastructures` | f7 | In the real world, you should prefer built-in functions to complex flow statements. The zip() function would do a great job for this use case: | 60% |
| | |  | f4 | If the expression is a tuple (e.g. the (x, y) in the previous example), it must be parenthesized. | 10% |

## Termes en gras absents du glossaire

- filtre
- supprime
- aplatissement

## Sorties de commande sans date de relevé

- aucune
