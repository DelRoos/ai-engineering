# Tableau des faits — copie-listes

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python, une affectation avec ne copie jamais un objet. | `python-copy` | f9 | Assignment statements in Python do not copy objects, they create bindings between a target and an object. | 100% |
| | |  | f10 | A shallow copy constructs a new compound object and then (to the extent possible) inserts references into it to the objects found in the original. | 40% |
| 2 | Une variable est simplement un nom qui désigne un objet. | `python-faq` | f1 | Variables are simply names that refer to objects. Doing y = x doesn’t create a copy of the list – it creates a new variable y that refers to the same object x refers to. | 60% |
| | |  | f3 | Since both the variables refer to the same object, using either name accesses the modified value [10]. | 20% |
| 3 | Il crée simplement un second nom, , qui pointe vers la même liste que . | `python-faq` | f1 | Variables are simply names that refer to objects. Doing y = x doesn’t create a copy of the list – it creates a new variable y that refers to the same object x refers to. | 75% |
| | |  | f3 | Since both the variables refer to the same object, using either name accesses the modified value [10]. | 50% |
| 4 | Tant que deux noms pointent vers la même liste, toute modification faite par un nom est visible par l'autre. | `python-faq` | f3 | Since both the variables refer to the same object, using either name accesses the modified value [10]. | 77% |
| | |  | f1 | Variables are simply names that refer to objects. Doing y = x doesn’t create a copy of the list – it creates a new variable y that refers to the same object x refers to. | 38% |
| 5 | Les listes sont modifiables : on peut changer leur contenu après leur création. | `python-faq` | f2 | Lists are mutable, which means that you can change their content. | 75% |
| | |  | f4 | because integers are immutable, and when we do x = x + 1 we are not mutating the int 5 by incrementing its value; instead, we are creating a new object (the int 6) and assigning it to x | 12% |
| 6 | Python ne crée pas de nouvelle liste, donc tous les noms qui pointent vers elle voient le nouveau contenu. | `python-faq` | f1 | Variables are simply names that refer to objects. Doing y = x doesn’t create a copy of the list – it creates a new variable y that refers to the same object x refers to. | 42% |
| | |  | f3 | Since both the variables refer to the same object, using either name accesses the modified value [10]. | 33% |
| 7 | À l'inverse, un nombre entier est **immuable** (*immutable*), c'est-à-dire impossible à modifier sur place. | `python-faq` | f4 | because integers are immutable, and when we do x = x + 1 we are not mutating the int 5 by incrementing its value; instead, we are creating a new object (the int 6) and assigning it to x | 20% |
| | |  | f2 | Lists are mutable, which means that you can change their content. | 10% |
| 8 | Il fabrique un nouvel objet en mémoire et déplace l'étiquette vers ce nouvel objet. | `python-faq` | f4 | because integers are immutable, and when we do x = x + 1 we are not mutating the int 5 by incrementing its value; instead, we are creating a new object (the int 6) and assigning it to x | 57% |
| | |  | f1 | Variables are simply names that refer to objects. Doing y = x doesn’t create a copy of the list – it creates a new variable y that refers to the same object x refers to. | 29% |
| 9 | L'opérateur vérifie autre chose : il teste l'identité de l'objet. | `python-stdtypes` | f7 | is object identity is not negated object identity | 57% |
| | |  | f5 | Create a shallow copy of sequence. This is equivalent to writing sequence[:]. | 0% |
| 10 | Elle renvoie un entier unique et constant pour chaque objet pendant toute sa durée de vie. | `python-functions` | f8 | Return the “identity” of an object. This is an integer which is guaranteed to be unique and constant for this object during its lifetime. | 90% |
| 11 | Tu écris . | `python-copy` | f9 | Assignment statements in Python do not copy objects, they create bindings between a target and an object. | 0% |
| | |  | f10 | A shallow copy constructs a new compound object and then (to the extent possible) inserts references into it to the objects found in the original. | 0% |
| 12 | La deuxième écriture utilise le découpage complet de la liste avec : . | `python-stdtypes` | f6 | If iterable is already a list, a copy is made and returned, similar to iterable[:]. | 17% |
| | |  | f5 | Create a shallow copy of sequence. This is equivalent to writing sequence[:]. | 0% |
| 13 | Les deux écritures et produisent exactement le même résultat. | `python-stdtypes` | f7 | is object identity is not negated object identity | 33% |
| | |  | f5 | Create a shallow copy of sequence. This is equivalent to writing sequence[:]. | 0% |
| 14 | Quand tu passes une liste existante à , Python en fabrique et en renvoie une copie, comme avec . | `python-stdtypes` | f6 | If iterable is already a list, a copy is made and returned, similar to iterable[:]. | 56% |
| | |  | f5 | Create a shallow copy of sequence. This is equivalent to writing sequence[:]. | 11% |
| 15 | Si Ibrahima écrit , il obtient une **copie superficielle** (*shallow copy*). | `python-copy` | f10 | A shallow copy constructs a new compound object and then (to the extent possible) inserts references into it to the objects found in the original. | 57% |
| | |  | f12 | Shallow copies of many collections can be made using the corresponding copy() method (such as list.copy(), dict.copy() or set.copy()), and of sequences (such as lists or bytearrays) by making a slice of the entire seque… | 57% |
| 16 | Mais elle y insère des références vers les objets trouvés dans l'originale. | `python-copy` | f10 | A shallow copy constructs a new compound object and then (to the extent possible) inserts references into it to the objects found in the original. | 57% |
| | |  | f11 | A deep copy constructs a new compound object and then, recursively, inserts copies into it of the objects found in the original. | 29% |
| 17 | Les trois écritures , et font toutes une copie superficielle. | `python-stdtypes` | f5 | Create a shallow copy of sequence. This is equivalent to writing sequence[:]. | 33% |
| | |  | f6 | If iterable is already a list, a copy is made and returned, similar to iterable[:]. | 17% |
| 18 | Une copie profonde construit une nouvelle liste et recopie aussi, niveau après niveau, les objets contenus à l'intérieur. | `python-copy` | f11 | A deep copy constructs a new compound object and then, recursively, inserts copies into it of the objects found in the original. | 42% |
| | |  | f10 | A shallow copy constructs a new compound object and then (to the extent possible) inserts references into it to the objects found in the original. | 17% |
| 19 | Pour t'en servir, tu écris au début de ton script, puis tu appelles . | `python-copy` | f9 | Assignment statements in Python do not copy objects, they create bindings between a target and an object. | 0% |
| | |  | f10 | A shallow copy constructs a new compound object and then (to the extent possible) inserts references into it to the objects found in the original. | 0% |

## Termes en gras absents du glossaire

- référence
- copie superficielle
- copie profonde

## Sorties de commande sans date de relevé

- aucune
