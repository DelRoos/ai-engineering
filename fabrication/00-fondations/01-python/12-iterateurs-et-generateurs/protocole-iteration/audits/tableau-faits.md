# Tableau des faits — protocole-iteration

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En arrière-plan, la boucle appelle d'abord pour obtenir un itérateur. | `python-tutorial-iterators-fr` | f11 | En arrière plan, l'instruction for appelle la fonction iter() sur l'objet conteneur. Cette fonction renvoie un objet itérateur qui définit la méthode __next__(), laquelle accède aux éléments du conteneur un par un. Lors… | 71% |
| 2 | Elle appelle ensuite sur cet itérateur à chaque tour. | `python-tutorial-iterators-fr` | f11 | En arrière plan, l'instruction for appelle la fonction iter() sur l'objet conteneur. Cette fonction renvoie un objet itérateur qui définit la méthode __next__(), laquelle accède aux éléments du conteneur un par un. Lors… | 33% |
| 3 | Quand il n'y a plus de valeur, l'itérateur lève pour arrêter la boucle. | `python-tutorial-iterators-fr` | f11 | En arrière plan, l'instruction for appelle la fonction iter() sur l'objet conteneur. Cette fonction renvoie un objet itérateur qui définit la méthode __next__(), laquelle accède aux éléments du conteneur un par un. Lors… | 43% |
| 4 | Python récupère d'abord l'itérateur dans une variable temporaire invisible. | `python-doc-glossary` | f12 | The for statement does that automatically for you, creating a temporary unnamed variable to hold the iterator for the duration of the loop. | 43% |
| | |  | f9 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 0% |
| 5 | Ensuite, appelle sur cet itérateur. | `python-doc-stdtypes` | f6 | Return the iterator object itself. This is required to allow both containers and iterators to be used with the for and in statements. | 25% |
| | |  | f7 | One method needs to be defined for container objects to provide iterable support: | 25% |
| 6 | Ensemble, et forment le **protocole d'itération** (*iterator protocol*). | `python-doc-stdtypes` | f5 | The iterator objects themselves are required to support the following two methods, which together form the iterator protocol: | 50% |
| | |  | f6 | Return the iterator object itself. This is required to allow both containers and iterators to be used with the for and in statements. | 17% |
| 7 | Tirer le ticket suivant avec revient à appeler . | `python-tutorial-iterators-en` | f1 | Behind the scenes, the for statement calls iter() on the container object. The function returns an iterator object that defines the method __next__() which accesses elements in the container one at a time. | 0% |
| | |  | f2 | When there are no more elements, __next__() raises a StopIteration exception which tells the for loop to terminate. | 0% |
| 8 | Quand le rouleau est vide, le distributeur signale la fin en levant . | `python-doc-exceptions` | f10 | Raised by built-in function next() and an iterator's __next__() method to signal that there are no further items produced by the iterator. | 0% |
| 9 | À l'inverse, un carnet de comptes réutilisable peut être relu plusieurs fois depuis la première page. | `python-doc-glossary` | f9 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 0% |
| | |  | f12 | The for statement does that automatically for you, creating a temporary unnamed variable to hold the iterator for the duration of the loop. | 0% |
| 10 | Si ta classe définit , sa méthode peut simplement renvoyer . | `python-tutorial-iterators-en` | f4 | Define an __iter__() method which returns an object with a __next__() method. If the class defines __next__(), then __iter__() can just return self: | 83% |
| | |  | f3 | You can call the __next__() method using the next() built-in function | 17% |
| 11 | Cette méthode est obligatoire pour que l'itérateur fonctionne dans ou . | `python-doc-stdtypes` | f6 | Return the iterator object itself. This is required to allow both containers and iterators to be used with the for and in statements. | 25% |
| | |  | f5 | The iterator objects themselves are required to support the following two methods, which together form the iterator protocol: | 0% |
| 12 | S'il n'y en a plus, tu arrêtes le parcours avec l'instruction . | `python-tutorial-iterators-en` | f2 | When there are no more elements, __next__() raises a StopIteration exception which tells the for loop to terminate. | 20% |
| | |  | f1 | Behind the scenes, the for statement calls iter() on the container object. The function returns an iterator object that defines the method __next__() which accesses elements in the container one at a time. | 0% |
| 13 | Si tu lances une deuxième boucle sur , renvoie le même objet déjà vide. | `python-doc-glossary` | f9 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 62% |
| | |  | f12 | The for statement does that automatically for you, creating a temporary unnamed variable to hold the iterator for the duration of the loop. | 12% |
| 14 | La deuxième boucle n'affiche donc rien. | `python-doc-glossary` | f9 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 20% |
| | |  | f12 | The for statement does that automatically for you, creating a temporary unnamed variable to hold the iterator for the duration of the loop. | 20% |
| 15 | À l'inverse, un conteneur comme une liste produit un *nouvel* itérateur à chaque boucle . | `python-doc-glossary` | f9 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 67% |
| | |  | f12 | The for statement does that automatically for you, creating a temporary unnamed variable to hold the iterator for the duration of the loop. | 11% |
| 16 | Pour rendre ton objet réutilisable, tu dois séparer le conteneur de son itérateur. | `python-doc-stdtypes` | f7 | One method needs to be defined for container objects to provide iterable support: | 43% |
| | |  | f6 | Return the iterator object itself. This is required to allow both containers and iterators to be used with the for and in statements. | 14% |
| 17 | Sa méthode fabrique et renvoie un itérateur tout neuf à chaque appel. | `python-doc-glossary` | f9 | A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop. Attempting this with an iterator will just return the same exhausted iterator objec… | 50% |
| | |  | f12 | The for statement does that automatically for you, creating a temporary unnamed variable to hold the iterator for the duration of the loop. | 0% |
| 18 | Une fois que a levé , il doit continuer à lever à chaque appel suivant. | `python-doc-stdtypes` | f8 | Once an iterator’s __next__() method raises StopIteration, it must continue to do so on subsequent calls. Implementations that do not obey this property are deemed broken. | 62% |
| | |  | f6 | Return the iterator object itself. This is required to allow both containers and iterators to be used with the for and in statements. | 12% |
| 19 | Un itérateur qui repartirait de zéro ou renverrait après la fin est considéré comme cassé. | `python-doc-stdtypes` | f6 | Return the iterator object itself. This is required to allow both containers and iterators to be used with the for and in statements. | 11% |
| | |  | f7 | One method needs to be defined for container objects to provide iterable support: | 11% |
| 20 | Pour un itérateur simple à usage unique, une fonction génératrice avec reste plus courte qu'une classe. | `python-tutorial-iterators-en` | f3 | You can call the __next__() method using the next() built-in function | 20% |
| | |  | f1 | Behind the scenes, the for statement calls iter() on the container object. The function returns an iterator object that defines the method __next__() which accesses elements in the container one at a time. | 10% |
| 21 | Python crée alors et automatiquement pour toi. | `python-tutorial-iterators-en` | f13 | What makes generators so compact is that the __iter__() and __next__() methods are created automatically. | 20% |
| | |  | f1 | Behind the scenes, the for statement calls iter() on the container object. The function returns an iterator object that defines the method __next__() which accesses elements in the container one at a time. | 0% |

## Termes en gras absents du glossaire

- protocole d'itération
- `self`

## Sorties de commande sans date de relevé

- aucune
