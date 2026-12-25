# Tableau des faits — iterateurs

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | C'est un objet capable de fournir ses éléments un par un. | `python-glossary` | f5 | An object capable of returning its members one at a time. Examples of iterables include all sequence types (such as list, str, and tuple) and some non-sequence types like dict, file objects | 40% |
| | |  | f8 | An object representing a stream of data. Repeated calls to the iterator’s __next__() method (or passing it to the built-in function next()) return successive items in the stream. When no more data are available a StopIt… | 20% |
| 2 | Les listes ( ), les textes ( ) et les tuples ( ) sont des itérables. | `python-glossary` | f5 | An object capable of returning its members one at a time. Examples of iterables include all sequence types (such as list, str, and tuple) and some non-sequence types like dict, file objects | 0% |
| | |  | f6 | When an iterable object is passed as an argument to the built-in function iter(), it returns an iterator for the object. This iterator is good for one pass over the set of values. | 0% |
| 3 | Les dictionnaires ( ) et les objets fichiers le sont aussi. | `python-glossary` | f5 | An object capable of returning its members one at a time. Examples of iterables include all sequence types (such as list, str, and tuple) and some non-sequence types like dict, file objects | 25% |
| | |  | f6 | When an iterable object is passed as an argument to the built-in function iter(), it returns an iterator for the object. This iterator is good for one pass over the set of values. | 0% |
| 4 | Il appelle pour cela la fonction intégrée . | `python-doc-classes-en` | f4 | You can call the __next__() method using the next() built-in function | 50% |
| | |  | f1 | Behind the scenes, the for statement calls iter() on the container object. | 25% |
| 5 | Cet appel fabrique un nouvel objet appelé un **itérateur** (*iterator*). | `python-glossary` | f10 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 50% |
| | |  | f6 | When an iterable object is passed as an argument to the built-in function iter(), it returns an iterator for the object. This iterator is good for one pass over the set of values. | 25% |
| 6 | L'itérateur représente un flux de données avec une position courante. | `python-glossary` | f8 | An object representing a stream of data. Repeated calls to the iterator’s __next__() method (or passing it to the built-in function next()) return successive items in the stream. When no more data are available a StopIt… | 50% |
| | |  | f7 | The for statement does that automatically for you, creating a temporary unnamed variable to hold the iterator for the duration of the loop. | 17% |
| 7 | Si tu passes à un objet non parcourable, comme un entier , Python lève . | `python-doc-functions` | f11 | Without a second argument, the single argument must be a collection object which supports the iterable protocol (the __iter__() method), or it must support the sequence protocol (the __getitem__() method with integer ar… | 12% |
| | |  | f12 | Retrieve the next item from the iterator by calling its __next__() method. If default is given, it is returned if the iterator is exhausted, otherwise StopIteration is raised. | 0% |
| 8 | Tu utilises pour cela la fonction intégrée . | `python-doc-classes-en` | f4 | You can call the __next__() method using the next() built-in function | 50% |
| | |  | f1 | Behind the scenes, the for statement calls iter() on the container object. | 0% |
| 9 | À chaque appel, appelle en interne la méthode de l'itérateur. | `python-doc-functions` | f12 | Retrieve the next item from the iterator by calling its __next__() method. If default is given, it is returned if the iterator is exhausted, otherwise StopIteration is raised. | 17% |
| | |  | f11 | Without a second argument, the single argument must be a collection object which supports the iterable protocol (the __iter__() method), or it must support the sequence protocol (the __getitem__() method with integer ar… | 0% |
| 10 | L'itérateur avance alors d'un cran et renvoie la valeur suivante. | `python-doc-classes-en` | f2 | The function returns an iterator object that defines the method __next__() which accesses elements in the container one at a time. | 12% |
| | |  | f4 | You can call the __next__() method using the next() built-in function | 12% |
| 11 | Au prochain appel à , il lève l'exception **StopIteration** pour signaler la fin du flux. | `python-doc-exceptions` | f13 | Raised by built-in function next() and an iterator's __next__() method to signal that there are no further items produced by the iterator. | 38% |
| 12 | Tout nouvel appel à lèvera de nouveau . | `python-glossary` | f10 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 40% |
| | |  | f9 | Iterators are required to have an __iter__() method that returns the iterator object itself so every iterator is also iterable and may be used in most places where other iterables are accepted. | 20% |
| 13 | La fonction accepte donc un deuxième argument optionnel : une valeur par défaut. | `python-doc-functions` | f12 | Retrieve the next item from the iterator by calling its __next__() method. If default is given, it is returned if the iterator is exhausted, otherwise StopIteration is raised. | 62% |
| | |  | f11 | Without a second argument, the single argument must be a collection object which supports the iterable protocol (the __iter__() method), or it must support the sequence protocol (the __getitem__() method with integer ar… | 12% |
| 14 | Sinon, il renvoie au lieu de lever . | `python-doc-functions` | f12 | Retrieve the next item from the iterator by calling its __next__() method. If default is given, it is returned if the iterator is exhausted, otherwise StopIteration is raised. | 50% |
| | |  | f11 | Without a second argument, the single argument must be a collection object which supports the iterable protocol (the __iter__() method), or it must support the sequence protocol (the __getitem__() method with integer ar… | 25% |
| 15 | C'est exactement ce duo et qui anime chaque boucle en arrière-plan. | `python-doc-classes-en` | f1 | Behind the scenes, the for statement calls iter() on the container object. | 38% |
| | |  | f3 | When there are no more elements, __next__() raises a StopIteration exception which tells the for loop to terminate. | 12% |
| 16 | Il garde l'itérateur obtenu dans une variable interne cachée. | `python-glossary` | f7 | The for statement does that automatically for you, creating a temporary unnamed variable to hold the iterator for the duration of the loop. | 33% |
| | |  | f9 | Iterators are required to have an __iter__() method that returns the iterator object itself so every iterator is also iterable and may be used in most places where other iterables are accepted. | 17% |
| 17 | À chaque tour, il appelle sur cet itérateur et range la valeur dans ta variable de boucle. | `python-doc-classes-en` | f1 | Behind the scenes, the for statement calls iter() on the container object. | 33% |
| | |  | f3 | When there are no more elements, __next__() raises a StopIteration exception which tells the for loop to terminate. | 11% |
| 18 | Dès que lève , la boucle attrape ce signal et s'arrête proprement. | `python-doc-classes-en` | f3 | When there are no more elements, __next__() raises a StopIteration exception which tells the for loop to terminate. | 29% |
| | |  | f1 | Behind the scenes, the for statement calls iter() on the container object. | 14% |
| 19 | Un conteneur comme une liste crée un nouvel itérateur à chaque appel à . | `python-glossary` | f10 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 88% |
| | |  | f5 | An object capable of returning its members one at a time. Examples of iterables include all sequence types (such as list, str, and tuple) and some non-sequence types like dict, file objects | 12% |
| 20 | Il fait de même à chaque nouvelle boucle . | `python-glossary` | f10 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 60% |
| | |  | f7 | The for statement does that automatically for you, creating a temporary unnamed variable to hold the iterator for the duration of the loop. | 20% |
| 21 | Un itérateur fonctionne à l'opposé : il ne sert que pour un seul parcours. | `python-glossary` | f6 | When an iterable object is passed as an argument to the built-in function iter(), it returns an iterator for the object. This iterator is good for one pass over the set of values. | 50% |
| | |  | f8 | An object representing a stream of data. Repeated calls to the iterator’s __next__() method (or passing it to the built-in function next()) return successive items in the stream. When no more data are available a StopIt… | 17% |
| 22 | Tout itérateur possède aussi une méthode qui le renvoie lui-même. | `python-glossary` | f9 | Iterators are required to have an __iter__() method that returns the iterator object itself so every iterator is also iterable and may be used in most places where other iterables are accepted. | 88% |
| | |  | f10 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 38% |
| 23 | Si tu appelles sur un itérateur , Python te rend exactement le même objet . | `python-glossary` | f9 | Iterators are required to have an __iter__() method that returns the iterator object itself so every iterator is also iterable and may be used in most places where other iterables are accepted. | 43% |
| | |  | f10 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 29% |
| 24 | Grâce à cette règle, un itérateur est aussi un itérable, et tu peux le passer à . | `python-glossary` | f6 | When an iterable object is passed as an argument to the built-in function iter(), it returns an iterator for the object. This iterator is good for one pass over the set of values. | 43% |
| | |  | f9 | Iterators are required to have an __iter__() method that returns the iterator object itself so every iterator is also iterable and may be used in most places where other iterables are accepted. | 29% |
| 25 | Elle reçoit tout de suite et n'exécute aucun tour. | `python-glossary` | f9 | Iterators are required to have an __iter__() method that returns the iterator object itself so every iterator is also iterable and may be used in most places where other iterables are accepted. | 17% |
| | |  | f5 | An object capable of returning its members one at a time. Examples of iterables include all sequence types (such as list, str, and tuple) and some non-sequence types like dict, file objects | 0% |
| 26 | Avec un seul argument, vérifie si l'objet possède la méthode . | `python-doc-functions` | f11 | Without a second argument, the single argument must be a collection object which supports the iterable protocol (the __iter__() method), or it must support the sequence protocol (the __getitem__() method with integer ar… | 50% |
| | |  | f12 | Retrieve the next item from the iterator by calling its __next__() method. If default is given, it is returned if the iterator is exhausted, otherwise StopIteration is raised. | 17% |
| 27 | S'il ne l'a pas, Python vérifie s'il sait répondre aux indices entiers à partir de . | `python-doc-functions` | f11 | Without a second argument, the single argument must be a collection object which supports the iterable protocol (the __iter__() method), or it must support the sequence protocol (the __getitem__() method with integer ar… | 11% |
| | |  | f12 | Retrieve the next item from the iterator by calling its __next__() method. If default is given, it is returned if the iterator is exhausted, otherwise StopIteration is raised. | 0% |
| 28 | Si aucune des deux conditions n'est remplie, lève . | `python-doc-functions` | f11 | Without a second argument, the single argument must be a collection object which supports the iterable protocol (the __iter__() method), or it must support the sequence protocol (the __getitem__() method with integer ar… | 17% |
| | |  | f12 | Retrieve the next item from the iterator by calling its __next__() method. If default is given, it is returned if the iterator is exhausted, otherwise StopIteration is raised. | 0% |

## Termes en gras absents du glossaire

- StopIteration

## Sorties de commande sans date de relevé

- aucune
