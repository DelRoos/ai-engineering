# Tableau des faits — comprehensions

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python propose un raccourci lisible pour construire une nouvelle liste à partir d'une autre. | `python-doc-tutorial-en` | f1 | List comprehensions provide a concise way to create lists. Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to crea… | 20% |
| | |  | f2 | A list comprehension consists of brackets containing an expression followed by a for clause, then zero or more for or if clauses. | 20% |
| 2 | C'est la **compréhension de liste** (*list comprehension*), aussi appelée liste en compréhension en français. | `python-doc-tutorial-fr` | f9 | Les listes en compréhension fournissent un moyen de construire des listes de manière très concise. | 25% |
| 3 | Elle remplace avantageusement des fonctions comme ou , qui transforment ou filtrent une séquence. | `python-pep-202` | f11 | List comprehensions provide a more concise way to create lists in situations where map() and filter() and/or nested loops would currently be used. | 14% |
| | |  | f8 | The form [x, y for ...] is disallowed; one is required to write [(x, y) for ...]. | 0% |
| 4 | Une compréhension de liste rassemble ces trois morceaux sur une seule ligne, entre crochets. | `python-doc-tutorial-en` | f2 | A list comprehension consists of brackets containing an expression followed by a for clause, then zero or more for or if clauses. | 44% |
| | |  | f1 | List comprehensions provide a concise way to create lists. Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to crea… | 22% |
| 5 | Tu ajoutes ensuite le mot-clé , la variable de boucle, , puis l'itérable. | `python-doc-expressions` | f6 | Aside from the iterable expression in the leftmost for clause, the comprehension is executed in a separate implicitly nested scope. This ensures that names assigned to in the target list don’t “leak” into the enclosing … | 38% |
| | |  | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 25% |
| 6 | Python évalue d'abord l'itérable placé après . | `python-doc-expressions` | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 33% |
| | |  | f5 | The expression x if C else y first evaluates the condition, C rather than x. If C is true, x is evaluated and its value is returned; otherwise, y is evaluated and its value is returned. | 33% |
| 7 | Pour chaque élément, Python le range dans la variable placée après . | `python-doc-expressions` | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 57% |
| | |  | f4 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 14% |
| 8 | Python calcule ensuite l'expression placée au début, puis ajoute son résultat à la nouvelle liste. | `python-doc-expressions` | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 36% |
| | |  | f4 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 18% |
| 9 | Dans tous les cas, Python crée une nouvelle liste en mémoire et laisse l'itérable d'origine intact. | `python-doc-expressions` | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 36% |
| | |  | f4 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 18% |
| 10 | En Python, la liste d'origine reste intacte. | `python-doc-expressions` | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 20% |
| | |  | f4 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 20% |
| 11 | Dans une boucle classique, la variable de boucle existe encore après la fin de la boucle. | `python-doc-tutorial-en` | f10 | Note that this creates (or overwrites) a variable named x that still exists after the loop completes. | 71% |
| | |  | f1 | List comprehensions provide a concise way to create lists. Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to crea… | 0% |
| 12 | Elle peut même écraser une autre variable qui portait le même nom. | `python-doc-tutorial-en` | f10 | Note that this creates (or overwrites) a variable named x that still exists after the loop completes. | 14% |
| | |  | f1 | List comprehensions provide a concise way to create lists. Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to crea… | 0% |
| 13 | Dans une compréhension de liste, cette variable vit dans un espace privé. | `python-doc-expressions` | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 50% |
| | |  | f6 | Aside from the iterable expression in the leftmost for clause, the comprehension is executed in a separate implicitly nested scope. This ensures that names assigned to in the target list don’t “leak” into the enclosing … | 33% |
| 14 | Elle ne déborde donc jamais vers l'extérieur. | `python-doc-expressions` | f6 | Aside from the iterable expression in the leftmost for clause, the comprehension is executed in a separate implicitly nested scope. This ensures that names assigned to in the target list don’t “leak” into the enclosing … | 20% |
| | |  | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 0% |
| 15 | Une compréhension de liste reprend cette logique en ajoutant à la fin. | `python-doc-tutorial-en` | f1 | List comprehensions provide a concise way to create lists. Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to crea… | 33% |
| | |  | f2 | A list comprehension consists of brackets containing an expression followed by a for clause, then zero or more for or if clauses. | 33% |
| 16 | Python garde la même mécanique, mais ajoute une vérification avant de calculer et d'ajouter l'élément. | `python-doc-expressions` | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 18% |
| | |  | f4 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 18% |
| 17 | Si la condition est fausse, Python ignore cet élément et passe au suivant. | `python-doc-expressions` | f4 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 25% |
| | |  | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 12% |
| 18 | Sa forme est . | `python-doc-expressions` | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 0% |
| | |  | f4 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 0% |
| 19 | Python commence par évaluer la condition placée après . | `python-doc-expressions` | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 17% |
| | |  | f4 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 17% |
| 20 | Si elle est vraie, Python calcule et renvoie uniquement . | `python-doc-expressions` | f5 | The expression x if C else y first evaluates the condition, C rather than x. If C is true, x is evaluated and its value is returned; otherwise, y is evaluated and its value is returned. | 40% |
| | |  | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 0% |
| 21 | Sinon, Python calcule et renvoie uniquement . | `python-doc-expressions` | f5 | The expression x if C else y first evaluates the condition, C rather than x. If C is true, x is evaluated and its value is returned; otherwise, y is evaluated and its value is returned. | 40% |
| | |  | f3 | At run time, a list comprehension creates a new list. The expression after in must evaluate to an iterable. For each element of this iterable, the element is bound to the for clause’s target as in a for statement, then … | 0% |
| 22 | Dans une compréhension de liste, ces parenthèses autour du tuple sont obligatoires. | `python-doc-tutorial-en` | f7 | If the expression is a tuple (e.g. the (x, y) in the previous example), it must be parenthesized. | 67% |
| | |  | f1 | List comprehensions provide a concise way to create lists. Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to crea… | 33% |
| 23 | Si tu oublies les parenthèses et écris , Python refuse le code avec une erreur de syntaxe. | `python-pep-202` | f8 | The form [x, y for ...] is disallowed; one is required to write [(x, y) for ...]. | 25% |
| | |  | f11 | List comprehensions provide a more concise way to create lists in situations where map() and filter() and/or nested loops would currently be used. | 0% |
| 24 | Cause : l'expression crée un tuple sans parenthèses, ce qui est interdit avant . | `python-pep-202` | f8 | The form [x, y for ...] is disallowed; one is required to write [(x, y) for ...]. | 14% |
| | |  | f11 | List comprehensions provide a more concise way to create lists in situations where map() and filter() and/or nested loops would currently be used. | 0% |

## Termes en gras absents du glossaire

- compréhension de liste
- expression conditionnelle

## Sorties de commande sans date de relevé

- aucune
