# Tableau des faits — generateurs

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il transforme une fonction ordinaire en **fonction génératrice** (*generator function*). | `python-doc-stdtypes-en` | f1 | A function that contains one or more yield expressions is a generator function. | 67% |
| | |  | f2 | Generator functions behave as regular user-defined functions (for example, they have the same attributes), except that calling a generator function returns a generator iterator: | 67% |
| 2 | ### De la fonction ordinaire au générateur Dans une fonction classique, l'instruction évalue une valeur et quitte la fonction tout de suite. | `python-doc-simple-stmts-en` | f8 | return leaves the current function call with the expression list (or None) as return value. | 40% |
| | |  | f9 | In a generator function, the return statement indicates that the generator is done and will cause StopIteration to be raised. The returned value (if any) is used as an argument to construct StopIteration and becomes the… | 40% |
| 3 | Dès que tu places au moins un dans une fonction, Python change son comportement. | `python-doc-stdtypes-en` | f1 | A function that contains one or more yield expressions is a generator function. | 29% |
| | |  | f2 | Generator functions behave as regular user-defined functions (for example, they have the same attributes), except that calling a generator function returns a generator iterator: | 14% |
| 4 | Quand tu appelles cette fonction génératrice, Python n'exécute pas encore les lignes qu'elle contient. | `python-doc-stdtypes-en` | f1 | A function that contains one or more yield expressions is a generator function. | 30% |
| | |  | f2 | Generator functions behave as regular user-defined functions (for example, they have the same attributes), except that calling a generator function returns a generator iterator: | 20% |
| 5 | À la place, il crée et renvoie un objet appelé **générateur** (*generator*). | `python-doc-glossary-en` | f10 | Informally used to mean either a generator function or a generator iterator, depending on context. | 29% |
| 6 | Python fabrique automatiquement pour lui les méthodes et . | `python-doc-tutorial-classes-en` | f6 | What makes generators so compact is that the __iter__() and __next__() methods are created automatically. | 40% |
| | |  | f7 | In addition to automatic method creation and saving program state, when generators terminate, they automatically raise StopIteration. | 20% |
| 7 | Tu peux donc l'utiliser directement avec ou dans une boucle , sans rien écrire de plus. | `python-doc-tutorial-classes-en` | f6 | What makes generators so compact is that the __iter__() and __next__() methods are created automatically. | 29% |
| | |  | f3 | Each time next() is called on it, the generator resumes where it left off (it remembers all the data values and which statement was last executed). | 0% |
| 8 | ### Comment met la fonction en pause L'exécution du code démarre au premier appel à , ou au premier tour d'une boucle . | `python-doc-expressions-en` | f4 | The execution starts when one of the generator’s methods is called. At that time, the execution proceeds to the first yield expression, where it is suspended again, returning the value of yield_list to the generator’s c… | 42% |
| | |  | f5 | By suspended, we mean that all local state is retained, including the current bindings of local variables, the instruction pointer, the internal evaluation stack, and the state of any exception handling. | 0% |
| 9 | Python lit alors les instructions de haut en bas jusqu'au premier . | `python-doc-expressions-en` | f4 | The execution starts when one of the generator’s methods is called. At that time, the execution proceeds to the first yield expression, where it is suspended again, returning the value of yield_list to the generator’s c… | 25% |
| | |  | f5 | By suspended, we mean that all local state is retained, including the current bindings of local variables, the instruction pointer, the internal evaluation stack, and the state of any exception handling. | 0% |
| 10 | Ensuite, il met la fonction en pause. | `python-doc-expressions-en` | f4 | The execution starts when one of the generator’s methods is called. At that time, the execution proceeds to the first yield expression, where it is suspended again, returning the value of yield_list to the generator’s c… | 0% |
| | |  | f5 | By suspended, we mean that all local state is retained, including the current bindings of local variables, the instruction pointer, the internal evaluation stack, and the state of any exception handling. | 0% |
| 11 | Si tu écris sans valeur derrière, le générateur renvoie . | `python-doc-expressions-en` | f4 | The execution starts when one of the generator’s methods is called. At that time, the execution proceeds to the first yield expression, where it is suspended again, returning the value of yield_list to the generator’s c… | 60% |
| | |  | f5 | By suspended, we mean that all local state is retained, including the current bindings of local variables, the instruction pointer, the internal evaluation stack, and the state of any exception handling. | 0% |
| 12 | Il conserve aussi l'état des boucles et des blocs en cours. | `python-doc-expressions-en` | f5 | By suspended, we mean that all local state is retained, including the current bindings of local variables, the instruction pointer, the internal evaluation stack, and the state of any exception handling. | 33% |
| | |  | f4 | The execution starts when one of the generator’s methods is called. At that time, the execution proceeds to the first yield expression, where it is suspended again, returning the value of yield_list to the generator’s c… | 0% |
| 13 | Quand tu appelles une nouvelle fois, la fonction reprend juste après ce , avec ses variables intactes. | `python-doc-tutorial-classes-en` | f3 | Each time next() is called on it, the generator resumes where it left off (it remembers all the data values and which statement was last executed). | 10% |
| | |  | f7 | In addition to automatic method creation and saving program state, when generators terminate, they automatically raise StopIteration. | 10% |
| 14 | Quand le code atteint la dernière ligne de la fonction, le générateur lève automatiquement l'exception . | `python-doc-tutorial-classes-en` | f7 | In addition to automatic method creation and saving program state, when generators terminate, they automatically raise StopIteration. | 50% |
| | |  | f3 | Each time next() is called on it, the generator resumes where it left off (it remembers all the data values and which statement was last executed). | 20% |
| 15 | Il signale que le générateur est terminé et provoque la levée de . | `python-doc-simple-stmts-en` | f9 | In a generator function, the return statement indicates that the generator is done and will cause StopIteration to be raised. The returned value (if any) is used as an argument to construct StopIteration and becomes the… | 100% |
| | |  | f8 | return leaves the current function call with the expression list (or None) as return value. | 0% |
| 16 | Si tu écris une valeur après ce , Python la range dans l'attribut de l'exception . | `python-doc-simple-stmts-en` | f9 | In a generator function, the return statement indicates that the generator is done and will cause StopIteration to be raised. The returned value (if any) is used as an argument to construct StopIteration and becomes the… | 43% |
| | |  | f8 | return leaves the current function call with the expression list (or None) as return value. | 14% |
| 17 | La variable locale garde sa valeur entre deux tours, car Python sauvegarde l'état de la fonction. | `python-doc-expressions-en` | f4 | The execution starts when one of the generator’s methods is called. At that time, the execution proceeds to the first yield expression, where it is suspended again, returning the value of yield_list to the generator’s c… | 8% |
| | |  | f5 | By suspended, we mean that all local state is retained, including the current bindings of local variables, the instruction pointer, the internal evaluation stack, and the state of any exception handling. | 8% |
| 18 | Elle lève alors , ce qui arrête proprement la boucle . | `python-doc-tutorial-classes-en` | f6 | What makes generators so compact is that the __iter__() and __next__() methods are created automatically. | 20% |
| | |  | f7 | In addition to automatic method creation and saving program state, when generators terminate, they automatically raise StopIteration. | 20% |
| 19 | **Cause** : appeler une fonction génératrice crée seulement l'objet générateur sans lancer son code. | `python-doc-stdtypes-en` | f2 | Generator functions behave as regular user-defined functions (for example, they have the same attributes), except that calling a generator function returns a generator iterator: | 50% |
| | |  | f1 | A function that contains one or more yield expressions is a generator function. | 20% |

## Termes en gras absents du glossaire

- yield
- fonction génératrice
- générateur

## Sorties de commande sans date de relevé

- aucune
