# Tableau des faits — range

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python règle ce problème avec , un outil conçu pour produire des suites de nombres entiers. | `python-stdtypes` | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 11% |
| | |  | f4 | The arguments to the range constructor must be integers (either built-in int or any object that implements the __index__() special method). | 11% |
| 2 | ### Un seul argument : compter à partir de zéro Dans Python, **range** est un type de **séquence** (*sequence*), c'est-à-dire une suite ordonnée d'éléments immuables. | `python-functions` | f2 | Rather than being a function, range is actually an immutable sequence type, as documented in Ranges and Sequence Types — list, tuple, range. | 25% |
| 3 | On l'appelle souvent avec un seul nombre entier entre parenthèses, appelé . | `python-stdtypes` | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 12% |
| | |  | f3 | If the step argument is omitted, it defaults to 1. If the start argument is omitted, it defaults to 0. | 0% |
| 4 | Par défaut, commence à et avance de en . | `python-stdtypes` | f3 | If the step argument is omitted, it defaults to 1. If the start argument is omitted, it defaults to 0. | 33% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 0% |
| 5 | Le point essentiel est que la valeur n'est jamais incluse dans la suite. | `python-controlflow` | f6 | The given end point is never part of the generated sequence; range(10) generates 10 values, the legal indices for items of a sequence of length 10. | 86% |
| | |  | f10 | To iterate over the indices of a sequence, you can combine range() and len() as follows: | 0% |
| 6 | Par exemple, produit exactement valeurs : , , , et . | `python-controlflow` | f6 | The given end point is never part of the generated sequence; range(10) generates 10 values, the legal indices for items of a sequence of length 10. | 75% |
| | |  | f13 | It is an object which returns the successive items of the desired sequence when you iterate over it, but it doesn’t really make the list, thus saving space. | 50% |
| 7 | Avec , tu obtiens donc directement tours de boucle et les indices valides. | `python-controlflow` | f6 | The given end point is never part of the generated sequence; range(10) generates 10 values, the legal indices for items of a sequence of length 10. | 29% |
| | |  | f10 | To iterate over the indices of a sequence, you can combine range() and len() as follows: | 14% |
| 8 | À chaque tour de boucle, Python calcule le numéro suivant et le donne à ta variable. | `python-stdtypes` | f11 | The advantage of the range type over a regular list or tuple is that a range object will always take the same (small) amount of memory, no matter the size of the range it represents (as it only stores the start, stop an… | 22% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 11% |
| 9 | Un vrai distributeur avance toujours de en , alors que peut sauter des nombres ou reculer. | `python-stdtypes` | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 11% |
| | |  | f11 | The advantage of the range type over a regular list or tuple is that a range object will always take the same (small) amount of memory, no matter the size of the range it represents (as it only stores the start, stop an… | 11% |
| 10 | Tu peux alors donner deux entiers à : (le départ) puis (la limite exclue). | `python-stdtypes` | f4 | The arguments to the range constructor must be integers (either built-in int or any object that implements the __index__() special method). | 11% |
| | |  | f12 | Test int objects for membership in constant time instead of iterating through all items. | 11% |
| 11 | Le premier nombre est toujours inclus, tandis que reste toujours exclu. | `python-stdtypes` | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 14% |
| | |  | f7 | For a positive step, the contents of a range r are determined by the formula r[i] = start + step*i where i >= 0 and r[i] < stop. | 14% |
| 12 | La règle reste identique : la boucle s'arrête dès qu'elle atteint . | `python-stdtypes` | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 12% |
| | |  | f7 | For a positive step, the contents of a range r are determined by the formula r[i] = start + step*i where i >= 0 and r[i] < stop. | 12% |
| 13 | Tu ajoutes alors un troisième argument : le **pas** (*step*), qui vaut par défaut. | `python-stdtypes` | f3 | If the step argument is omitted, it defaults to 1. If the start argument is omitted, it defaults to 0. | 57% |
| | |  | f5 | If step is zero, ValueError is raised. | 29% |
| 14 | À chaque tour, Python calcule l'élément suivant en ajoutant . | `python-stdtypes` | f11 | The advantage of the range type over a regular list or tuple is that a range object will always take the same (small) amount of memory, no matter the size of the range it represents (as it only stores the start, stop an… | 29% |
| | |  | f5 | If step is zero, ValueError is raised. | 14% |
| 15 | Plus précisément, l'élément à la position vaut , en partant de . | `python-stdtypes` | f3 | If the step argument is omitted, it defaults to 1. If the start argument is omitted, it defaults to 0. | 20% |
| | |  | f5 | If step is zero, ValueError is raised. | 20% |
| 16 | Avec un pas positif, chaque valeur générée reste strictement inférieure à . | `python-stdtypes` | f7 | For a positive step, the contents of a range r are determined by the formula r[i] = start + step*i where i >= 0 and r[i] < stop. | 57% |
| | |  | f8 | For a negative step, the contents of the range are still determined by the formula r[i] = start + step*i, but the constraints are i >= 0 and r[i] > stop. | 43% |
| 17 | Dès que le calcul atteint ou dépasse , la suite s'arrête immédiatement. | `python-stdtypes` | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 0% |
| | |  | f3 | If the step argument is omitted, it defaults to 1. If the start argument is omitted, it defaults to 0. | 0% |
| 18 | Tu peux aussi choisir un pas négatif pour compter à rebours. | `python-stdtypes` | f8 | For a negative step, the contents of the range are still determined by the formula r[i] = start + step*i, but the constraints are i >= 0 and r[i] > stop. | 17% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 0% |
| 19 | Dans ce cas, le départ doit être plus grand que la fin . | `python-stdtypes` | f4 | The arguments to the range constructor must be integers (either built-in int or any object that implements the __index__() special method). | 17% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 0% |
| 20 | Avec un pas négatif, chaque valeur générée reste strictement supérieure à . | `python-stdtypes` | f8 | For a negative step, the contents of the range are still determined by the formula r[i] = start + step*i, but the constraints are i >= 0 and r[i] > stop. | 57% |
| | |  | f7 | For a positive step, the contents of a range r are determined by the formula r[i] = start + step*i where i >= 0 and r[i] < stop. | 43% |
| 21 | Python n'affiche pas mille nombres à l'écran : il écrit simplement . | `python-controlflow` | f6 | The given end point is never part of the generated sequence; range(10) generates 10 values, the legal indices for items of a sequence of length 10. | 0% |
| | |  | f10 | To iterate over the indices of a sequence, you can combine range() and len() as follows: | 0% |
| 22 | Un objet ne fabrique pas toute la liste de nombres en mémoire. | `python-controlflow` | f13 | It is an object which returns the successive items of the desired sequence when you iterate over it, but it doesn’t really make the list, thus saving space. | 17% |
| | |  | f6 | The given end point is never part of the generated sequence; range(10) generates 10 values, the legal indices for items of a sequence of length 10. | 0% |
| 23 | Il garde seulement trois petits entiers : , et . | `python-stdtypes` | f4 | The arguments to the range constructor must be integers (either built-in int or any object that implements the __index__() special method). | 20% |
| | |  | f12 | Test int objects for membership in constant time instead of iterating through all items. | 20% |
| 24 | Qu'il représente nombres ou de nombres, il occupe toujours la même place minuscule en mémoire. | `python-stdtypes` | f11 | The advantage of the range type over a regular list or tuple is that a range object will always take the same (small) amount of memory, no matter the size of the range it represents (as it only stores the start, stop an… | 44% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 22% |
| 25 | Tu peux aussi combiner et pour lire les positions d'un texte. | `python-controlflow` | f10 | To iterate over the indices of a sequence, you can combine range() and len() as follows: | 14% |
| | |  | f6 | The given end point is never part of the generated sequence; range(10) generates 10 values, the legal indices for items of a sequence of length 10. | 0% |
| 26 | Comme commence à et s'arrête avant , il produit tous les indices valides d'une chaîne. | `python-controlflow` | f6 | The given end point is never part of the generated sequence; range(10) generates 10 values, the legal indices for items of a sequence of length 10. | 40% |
| | |  | f10 | To iterate over the indices of a sequence, you can combine range() and len() as follows: | 20% |
| 27 | Enfin, tu peux tester si un entier appartient à un avec l'opérateur . | `python-stdtypes` | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 0% |
| | |  | f3 | If the step argument is omitted, it defaults to 1. If the start argument is omitted, it defaults to 0. | 0% |
| 28 | Il n'a même pas besoin de parcourir tous les nombres un par un. | `python-stdtypes` | f12 | Test int objects for membership in constant time instead of iterating through all items. | 33% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 17% |
| 29 | ### Les limites : entiers obligatoires et suites vides Les arguments passés à doivent obligatoirement être des nombres entiers ( ). | `python-stdtypes` | f4 | The arguments to the range constructor must be integers (either built-in int or any object that implements the __index__() special method). | 36% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 9% |
| 30 | Si tu donnes un nombre décimal, Python lève une . | `python-stdtypes` | f5 | If step is zero, ValueError is raised. | 40% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 20% |
| 31 | Python refuse donc cette valeur et lève une . | `python-stdtypes` | f5 | If step is zero, ValueError is raised. | 40% |
| | |  | f11 | The advantage of the range type over a regular list or tuple is that a range object will always take the same (small) amount of memory, no matter the size of the range it represents (as it only stores the start, stop an… | 20% |
| 32 | Dès le départ, n'est pas inférieur à . | `python-stdtypes` | f7 | For a positive step, the contents of a range r are determined by the formula r[i] = start + step*i where i >= 0 and r[i] < stop. | 25% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 0% |
| 33 | Python ne lève pas d'erreur : il crée une séquence vide, et la boucle fait zéro tour. | `python-stdtypes` | f5 | If step is zero, ValueError is raised. | 30% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 20% |
| 34 | Or n'accepte que des entiers . | `python-stdtypes` | f4 | The arguments to the range constructor must be integers (either built-in int or any object that implements the __index__() special method). | 50% |
| | |  | f12 | Test int objects for membership in constant time instead of iterating through all items. | 50% |
| 35 | **Cause :** Le troisième argument ( ) vaut . | `python-stdtypes` | f3 | If the step argument is omitted, it defaults to 1. If the start argument is omitted, it defaults to 0. | 50% |
| | |  | f5 | If step is zero, ValueError is raised. | 25% |
| 36 | Le pas vaut alors par défaut et la séquence est vide. | `python-stdtypes` | f3 | If the step argument is omitted, it defaults to 1. If the start argument is omitted, it defaults to 0. | 40% |
| | |  | f1 | The range type represents an immutable sequence of numbers and is commonly used for looping a specific number of times in for loops. | 20% |

## Termes en gras absents du glossaire

- range
- séquence

## Sorties de commande sans date de relevé

- aucune
