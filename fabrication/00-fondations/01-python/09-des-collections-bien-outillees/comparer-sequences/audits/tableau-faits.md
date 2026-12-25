# Tableau des faits — comparer-sequences

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Comparer pour l'égalité avec et Pour vérifier si deux séquences sont égales avec , Python applique trois règles strictes. | `python-doc-expressions-en` | f10 | For two collections to compare equal, they must be of the same type, have the same length, and each pair of corresponding elements must compare equal (for example, [1,2] == (1,2) is false because the type is not the sam… | 18% |
| | |  | f9 | Sequences (instances of tuple, list, or range) can be compared only within each of their types, with the restriction that ranges do not support order comparison. Equality comparison across these types results in inequal… | 9% |
| 2 | Enfin, Python compare chaque paire d'éléments placés à la même position, de gauche à droite. | `python-doc-expressions-en` | f10 | For two collections to compare equal, they must be of the same type, have the same length, and each pair of corresponding elements must compare equal (for example, [1,2] == (1,2) is false because the type is not the sam… | 18% |
| | |  | f11 | Collections that support order comparison are ordered the same as their first unequal elements (for example, [1,2,x] <= [1,2,y] has the same value as x <= y). If a corresponding element does not exist, the shorter colle… | 9% |
| 3 | En Python, vaut car leurs valeurs numériques sont égales. | `python-doc-datastructures-en` | f4 | If all items of two sequences compare equal, the sequences are considered equal. | 29% |
| | |  | f2 | The comparison uses lexicographical ordering: first the first two items are compared, and if they differ this determines the outcome of the comparison; if they are equal, the next two items are compared, and so on, unti… | 14% |
| 4 | ### L'ordre lexicographique avec , , et Pour classer deux listes ou deux tuples, Python utilise un **ordre lexicographique** (*lexicographical order*). | `python-doc-datastructures-fr` | f13 | La comparaison utilise un ordre lexicographique : les deux premiers éléments de chaque séquence sont comparés et, s'ils diffèrent, cela détermine le résultat de la comparaison ; s'ils sont égaux, les deux éléments suiva… | 45% |
| 5 | Il compare d'abord les deux éléments à l'indice . | `python-doc-datastructures-en` | f4 | If all items of two sequences compare equal, the sequences are considered equal. | 60% |
| | |  | f2 | The comparison uses lexicographical ordering: first the first two items are compared, and if they differ this determines the outcome of the comparison; if they are equal, the next two items are compared, and so on, unti… | 40% |
| 6 | S'ils sont différents, leur comparaison décide immédiatement du résultat final, sans regarder la suite. | `python-doc-datastructures-en` | f2 | The comparison uses lexicographical ordering: first the first two items are compared, and if they differ this determines the outcome of the comparison; if they are equal, the next two items are compared, and so on, unti… | 30% |
| | |  | f7 | Note that comparing objects of different types with < or > is legal provided that the objects have appropriate comparison methods. For example, mixed numeric types are compared according to their numeric value, so 0 equ… | 30% |
| 7 | S'ils sont égaux, Python passe à l'indice , puis à l'indice , et ainsi de suite. | `python-doc-datastructures-en` | f2 | The comparison uses lexicographical ordering: first the first two items are compared, and if they differ this determines the outcome of the comparison; if they are equal, the next two items are compared, and so on, unti… | 50% |
| | |  | f7 | Note that comparing objects of different types with < or > is legal provided that the objects have appropriate comparison methods. For example, mixed numeric types are compared according to their numeric value, so 0 equ… | 25% |
| 8 | Si une séquence s'épuise avant l'autre, la plus courte est considérée comme la plus petite. | `python-doc-datastructures-en` | f5 | If one sequence is an initial sub-sequence of the other, the shorter sequence is the smaller (lesser) one. | 75% |
| | |  | f1 | Sequence objects typically may be compared to other objects with the same sequence type. | 12% |
| 9 | Pour les chaînes de caractères, Python compare chaque caractère selon son numéro Unicode. | `python-doc-datastructures-en` | f6 | Lexicographical ordering for strings uses the Unicode code point number to order individual characters. | 67% |
| | |  | f2 | The comparison uses lexicographical ordering: first the first two items are compared, and if they differ this determines the outcome of the comparison; if they are equal, the next two items are compared, and so on, unti… | 22% |
| 10 | Python applique la comparaison lexicographique de façon récursive. | `python-doc-datastructures-en` | f2 | The comparison uses lexicographical ordering: first the first two items are compared, and if they differ this determines the outcome of the comparison; if they are equal, the next two items are compared, and so on, unti… | 50% |
| | |  | f3 | If two items to be compared are themselves sequences of the same type, the lexicographical comparison is carried out recursively. | 50% |
| 11 | En effet, Python reste très strict sur les types des conteneurs comparés. | `python-doc-expressions-en` | f9 | Sequences (instances of tuple, list, or range) can be compared only within each of their types, with the restriction that ranges do not support order comparison. Equality comparison across these types results in inequal… | 12% |
| | |  | f10 | For two collections to compare equal, they must be of the same type, have the same length, and each pair of corresponding elements must compare equal (for example, [1,2] == (1,2) is false because the type is not the sam… | 0% |
| 12 | Au lieu d'inventer un ordre arbitraire, Python lève une . | `python-doc-datastructures-en` | f7 | Note that comparing objects of different types with < or > is legal provided that the objects have appropriate comparison methods. For example, mixed numeric types are compared according to their numeric value, so 0 equ… | 33% |
| | |  | f2 | The comparison uses lexicographical ordering: first the first two items are compared, and if they differ this determines the outcome of the comparison; if they are equal, the next two items are compared, and so on, unti… | 17% |
| 13 | C'est le cas entre et . | `python-doc-datastructures-en` | f1 | Sequence objects typically may be compared to other objects with the same sequence type. | 0% |
| | |  | f2 | The comparison uses lexicographical ordering: first the first two items are compared, and if they differ this determines the outcome of the comparison; if they are equal, the next two items are compared, and so on, unti… | 0% |
| 14 | Mais si Python doit trancher entre un nombre et une chaîne de caractères, il s'arrête avec une . | `python-doc-datastructures-en` | f2 | The comparison uses lexicographical ordering: first the first two items are compared, and if they differ this determines the outcome of the comparison; if they are equal, the next two items are compared, and so on, unti… | 11% |
| | |  | f6 | Lexicographical ordering for strings uses the Unicode code point number to order individual characters. | 11% |
| 15 | L'opérateur vérifie si deux séquences ont le même type et les mêmes valeurs. | `python-doc-expressions-en` | f10 | For two collections to compare equal, they must be of the same type, have the same length, and each pair of corresponding elements must compare equal (for example, [1,2] == (1,2) is false because the type is not the sam… | 38% |
| | |  | f9 | Sequences (instances of tuple, list, or range) can be compared only within each of their types, with the restriction that ranges do not support order comparison. Equality comparison across these types results in inequal… | 12% |
| 16 | De son côté, l'opérateur vérifie l'**identité** (*identity*) des objets. | `python-doc-expressions-en` | f12 | The operators is and is not test for an object’s identity: x is y is true if and only if x and y are the same object. | 17% |
| | |  | f9 | Sequences (instances of tuple, list, or range) can be compared only within each of their types, with the restriction that ranges do not support order comparison. Equality comparison across these types results in inequal… | 0% |
| 17 | Il renvoie uniquement si les deux variables désignent le même objet en mémoire. | `python-doc-datastructures-en` | f8 | The operators is and is not compare whether two objects are really the same object. | 75% |
| | |  | f3 | If two items to be compared are themselves sequences of the same type, the lexicographical comparison is carried out recursively. | 25% |

## Termes en gras absents du glossaire

- ordre lexicographique
- identité

## Sorties de commande sans date de relevé

- aucune
