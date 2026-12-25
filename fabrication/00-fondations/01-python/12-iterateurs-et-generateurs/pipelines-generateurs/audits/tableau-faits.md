# Tableau des faits — pipelines-generateurs

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Assembler des générateurs en chaîne Tu sais déjà qu'un itérateur représente un **flux** (*stream*) de données. | `python-doc-functional-en` | f1 | An iterator is an object representing a stream of data; this object returns the data one element at a time. | 45% |
| | |  | f2 | Often you’ll assemble new programs by arranging existing functions in a new configuration and writing a few functions specialized for the current task. | 9% |
| 2 | Il livre ses éléments un par un, sans tout charger d'un bloc. | `python-doc-functional-en` | f1 | An iterator is an object representing a stream of data; this object returns the data one element at a time. | 17% |
| | |  | f2 | Often you’ll assemble new programs by arranging existing functions in a new configuration and writing a few functions specialized for the current task. | 0% |
| 3 | Tu sais aussi qu'un générateur produit une valeur avec , puis met son exécution en pause. | `python-doc-tutorial-classes-en` | f4 | Each time next() is called on it, the generator resumes where it left off (it remembers all the data values and which statement was last executed). | 10% |
| | |  | f3 | Generator expressions are more compact but less versatile than full generator definitions and tend to be more memory friendly than equivalent list comprehensions. | 0% |
| 4 | Il reprend ensuite au même endroit lors du prochain appel à . | `python-doc-tutorial-classes-en` | f4 | Each time next() is called on it, the generator resumes where it left off (it remembers all the data values and which statement was last executed). | 29% |
| | |  | f3 | Generator expressions are more compact but less versatile than full generator definitions and tend to be more memory friendly than equivalent list comprehensions. | 0% |
| 5 | Les expressions génératrices ont généralement besoin de bien moins de mémoire que des listes complètes. | `python-doc-tutorial-classes-en` | f3 | Generator expressions are more compact but less versatile than full generator definitions and tend to be more memory friendly than equivalent list comprehensions. | 44% |
| | |  | f4 | Each time next() is called on it, the generator resumes where it left off (it remembers all the data values and which statement was last executed). | 0% |
| 6 | L'idée clé consiste à brancher plusieurs petites fonctions génératrices les unes derrière les autres. | `python-doc-functional-en` | f1 | An iterator is an object representing a stream of data; this object returns the data one element at a time. | 0% |
| | |  | f2 | Often you’ll assemble new programs by arranging existing functions in a new configuration and writing a few functions specialized for the current task. | 0% |
| 7 | En Python, les flux basés sur suivent le protocole d'itération. | `python-doc-io-en` | f5 | IOBase (and its subclasses) supports the iterator protocol, meaning that an IOBase object can be iterated over yielding the lines in a stream. | 50% |
| | |  | f6 | A text stream using an in-memory text buffer. It inherits from TextIOBase. | 17% |
| 8 | Une boucle les parcourt donc ligne par ligne sans tout copier en RAM. | `python-doc-io-en` | f6 | A text stream using an in-memory text buffer. It inherits from TextIOBase. | 14% |
| | |  | f5 | IOBase (and its subclasses) supports the iterator protocol, meaning that an IOBase object can be iterated over yielding the lines in a stream. | 0% |
| 9 | Pour tester tes pipelines dès maintenant sans créer de fichier, utilise . | `python-doc-io-en` | f5 | IOBase (and its subclasses) supports the iterator protocol, meaning that an IOBase object can be iterated over yielding the lines in a stream. | 0% |
| | |  | f6 | A text stream using an in-memory text buffer. It inherits from TextIOBase. | 0% |
| 10 | Cet outil de la bibliothèque standard crée un flux texte en mémoire. | `python-doc-io-en` | f6 | A text stream using an in-memory text buffer. It inherits from TextIOBase. | 50% |
| | |  | f5 | IOBase (and its subclasses) supports the iterator protocol, meaning that an IOBase object can be iterated over yielding the lines in a stream. | 12% |
| 11 | Utilise plutôt . | `python-doc-itertools-en` | f9 | Make an iterator that returns selected elements from the iterable. Works like sequence slicing but does not support negative values for start, stop, or step. | 0% |
| 12 | Cette fonction crée un itérateur qui s'arrête après éléments. | `python-doc-itertools-en` | f9 | Make an iterator that returns selected elements from the iterable. Works like sequence slicing but does not support negative values for start, stop, or step. | 50% |
| 13 | Python propose la syntaxe ** ** pour raccourcir ce relais. | `python-doc-expressions-en` | f7 | When yield from <expr> is used, the supplied expression must be an iterable. The values produced by iterating that iterable are passed directly to the caller of the current generator’s methods. | 0% |
| | |  | f8 | When the underlying iterator is complete, the value attribute of the raised StopIteration instance becomes the value of the yield expression. | 0% |
| 14 | Dans , l'expression doit être un itérable. | `python-doc-expressions-en` | f7 | When yield from <expr> is used, the supplied expression must be an iterable. The values produced by iterating that iterable are passed directly to the caller of the current generator’s methods. | 100% |
| | |  | f8 | When the underlying iterator is complete, the value attribute of the raised StopIteration instance becomes the value of the yield expression. | 25% |
| 15 | Les valeurs produites par cet itérable passent directement à l'appelant du générateur courant. | `python-doc-expressions-en` | f7 | When yield from <expr> is used, the supplied expression must be an iterable. The values produced by iterating that iterable are passed directly to the caller of the current generator’s methods. | 78% |
| | |  | f8 | When the underlying iterator is complete, the value attribute of the raised StopIteration instance becomes the value of the yield expression. | 0% |

## Termes en gras absents du glossaire

- flux
- `yield from`

## Sorties de commande sans date de relevé

- aucune
