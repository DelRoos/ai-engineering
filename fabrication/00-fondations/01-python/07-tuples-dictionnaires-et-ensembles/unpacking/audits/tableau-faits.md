# Tableau des faits — unpacking

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python, ce geste s'appelle l'**unpacking** (en français : déballage). | `python-tutorial-datastructures` | f1 | The statement t = 12345, 54321, 'hello!' is an example of tuple packing: the values 12345, 54321 and 'hello!' are packed together in a tuple. The reverse operation is also possible: >>> x, y, z = t This is called, appro… | 33% |
| | |  | f2 | Sequence unpacking requires that there are as many variables on the left side of the equals sign as there are elements in the sequence. | 17% |
| 2 | Lorsque tu écris plusieurs variables séparées par des virgules à gauche de , Python attend un itérable à droite. | `python-reference-simple-stmts` | f4 | Else: The object must be an iterable with the same number of items as there are targets in the target list, and the items are assigned, from left to right, to the corresponding targets. | 18% |
| | |  | f5 | If the target list contains one target prefixed with an asterisk, called a “starred” target: The object must be an iterable with at least as many items as there are targets in the target list, minus one. The first items… | 0% |
| 3 | Cela fonctionne donc avec un tuple, mais aussi avec une liste, une chaîne de caractères ou un . | `python-tutorial-datastructures` | f1 | The statement t = 12345, 54321, 'hello!' is an example of tuple packing: the values 12345, 54321 and 'hello!' are packed together in a tuple. The reverse operation is also possible: >>> x, y, z = t This is called, appro… | 11% |
| | |  | f3 | Note that multiple assignment is really just a combination of tuple packing and sequence unpacking. | 11% |
| 4 | Python évalue l'objet à droite, puis range ses éléments dans tes variables, de gauche à droite. | `python-reference-simple-stmts` | f4 | Else: The object must be an iterable with the same number of items as there are targets in the target list, and the items are assigned, from left to right, to the corresponding targets. | 22% |
| | |  | f5 | If the target list contains one target prefixed with an asterisk, called a “starred” target: The object must be an iterable with at least as many items as there are targets in the target list, minus one. The first items… | 11% |
| 5 | En Python, sans étoile , le nombre de variables à gauche doit égaler le nombre d'éléments à droite. | `python-tutorial-datastructures` | f2 | Sequence unpacking requires that there are as many variables on the left side of the equals sign as there are elements in the sequence. | 44% |
| | |  | f3 | Note that multiple assignment is really just a combination of tuple packing and sequence unpacking. | 22% |
| 6 | En écrivant à droite, il fabrique d'abord un tuple en mémoire avec les deux valeurs actuelles. | `python-tutorial-datastructures` | f1 | The statement t = 12345, 54321, 'hello!' is an example of tuple packing: the values 12345, 54321 and 'hello!' are packed together in a tuple. The reverse operation is also possible: >>> x, y, z = t This is called, appro… | 22% |
| | |  | f3 | Note that multiple assignment is really just a combination of tuple packing and sequence unpacking. | 22% |
| 7 | Ensuite seulement, Python déballe ce tuple dans les variables de gauche. | `python-tutorial-datastructures` | f1 | The statement t = 12345, 54321, 'hello!' is an example of tuple packing: the values 12345, 54321 and 'hello!' are packed together in a tuple. The reverse operation is also possible: >>> x, y, z = t This is called, appro… | 29% |
| | |  | f2 | Sequence unpacking requires that there are as many variables on the left side of the equals sign as there are elements in the sequence. | 29% |
| 8 | Python résout ce problème en plaçant un astérisque devant *une seule* variable à gauche du signe . | `pep-3132` | f6 | A tuple (or list) on the left side of a simple assignment (unpacking is not defined for augmented assignment) may contain at most one expression prepended with a single asterisk | 10% |
| | |  | f7 | It is also an error to use the starred expression as a lone assignment target, as in *a = range(5) This, however, is valid syntax: *a, = range(5) | 10% |
| 9 | Il attribue ensuite les derniers éléments aux variables placées après l'étoile, de gauche à droite. | `python-reference-simple-stmts` | f4 | Else: The object must be an iterable with the same number of items as there are targets in the target list, and the items are assigned, from left to right, to the corresponding targets. | 20% |
| | |  | f5 | If the target list contains one target prefixed with an asterisk, called a “starred” target: The object must be an iterable with at least as many items as there are targets in the target list, minus one. The first items… | 20% |
| 10 | Tous les éléments restants sont rangés dans une liste affectée à la variable étoilée. | `python-reference-simple-stmts` | f5 | If the target list contains one target prefixed with an asterisk, called a “starred” target: The object must be an iterable with at least as many items as there are targets in the target list, minus one. The first items… | 38% |
| | |  | f4 | Else: The object must be an iterable with the same number of items as there are targets in the target list, and the items are assigned, from left to right, to the corresponding targets. | 0% |
| 11 | Deux règles encadrent toutefois cette écriture pour éviter toute ambiguïté : - Tu ne peux mettre qu'une seule étoile par affectation. | `pep-3132` | f6 | A tuple (or list) on the left side of a simple assignment (unpacking is not defined for augmented assignment) may contain at most one expression prepended with a single asterisk | 21% |
| | |  | f7 | It is also an error to use the starred expression as a lone assignment target, as in *a = range(5) This, however, is valid syntax: *a, = range(5) | 7% |
| 12 | - La variable étoilée reçoit toujours une , même s'il reste un seul élément ou aucun. | `python-reference-simple-stmts` | f5 | If the target list contains one target prefixed with an asterisk, called a “starred” target: The object must be an iterable with at least as many items as there are targets in the target list, minus one. The first items… | 10% |
| | |  | f4 | Else: The object must be an iterable with the same number of items as there are targets in the target list, and the items are assigned, from left to right, to the corresponding targets. | 0% |
| 13 | - S'il ne reste aucun élément, elle vaut simplement . | `python-reference-simple-stmts` | f4 | Else: The object must be an iterable with the same number of items as there are targets in the target list, and the items are assigned, from left to right, to the corresponding targets. | 0% |
| | |  | f5 | If the target list contains one target prefixed with an asterisk, called a “starred” target: The object must be an iterable with at least as many items as there are targets in the target list, minus one. The first items… | 0% |
| 14 | L'itérable doit toutefois contenir assez d'éléments pour toutes les variables sans étoile. | `python-reference-simple-stmts` | f4 | Else: The object must be an iterable with the same number of items as there are targets in the target list, and the items are assigned, from left to right, to the corresponding targets. | 11% |
| | |  | f5 | If the target list contains one target prefixed with an asterisk, called a “starred” target: The object must be an iterable with at least as many items as there are targets in the target list, minus one. The first items… | 11% |
| 15 | Même le déballage avec est autorisé dans une boucle . | `pep-3132` | f8 | Note that this proposal also applies to tuples in implicit assignment context, such as in a for statement: for a, *b in [(1, 2, 3), (4, 5, 6, 7)]: | 50% |
| | |  | f6 | A tuple (or list) on the left side of a simple assignment (unpacking is not defined for augmented assignment) may contain at most one expression prepended with a single asterisk | 0% |
| 16 | **Cause :** Sans étoile , le nombre de variables à gauche diffère du nombre d'éléments à droite. | `python-tutorial-datastructures` | f2 | Sequence unpacking requires that there are as many variables on the left side of the equals sign as there are elements in the sequence. | 50% |
| | |  | f3 | Note that multiple assignment is really just a combination of tuple packing and sequence unpacking. | 25% |
| 17 | **Cause :** On ne peut pas mettre deux étoiles dans la même affectation. | `pep-3132` | f6 | A tuple (or list) on the left side of a simple assignment (unpacking is not defined for augmented assignment) may contain at most one expression prepended with a single asterisk | 29% |
| | |  | f8 | Note that this proposal also applies to tuples in implicit assignment context, such as in a for statement: for a, *b in [(1, 2, 3), (4, 5, 6, 7)]: | 14% |
| 18 | De plus, une cible étoilée ne peut pas apparaître toute seule sans virgule. | `pep-3132` | f6 | A tuple (or list) on the left side of a simple assignment (unpacking is not defined for augmented assignment) may contain at most one expression prepended with a single asterisk | 57% |
| | |  | f7 | It is also an error to use the starred expression as a lone assignment target, as in *a = range(5) This, however, is valid syntax: *a, = range(5) | 57% |

## Termes en gras absents du glossaire

- unpacking

## Sorties de commande sans date de relevé

- aucune
