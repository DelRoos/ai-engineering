# Tableau des faits — trier

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Trier sans casser la liste d'origine : Pour ranger des éléments dans l'ordre, Python propose la fonction intégrée . | `python-functions` | f5 | The built-in sorted() function is guaranteed to be stable. A sort is stable if it guarantees not to change the relative order of elements that compare equal | 36% |
| | |  | f1 | Return a new sorted list from the items in iterable. | 18% |
| 2 | Elle renvoie alors une nouvelle liste triée. | `python-functions` | f1 | Return a new sorted list from the items in iterable. | 80% |
| | |  | f2 | Has two optional arguments which must be specified as keyword arguments. | 0% |
| 3 | De plus, accepte n'importe quel itérable, comme une chaîne de caractères ou un . | `python-sorting` | f7 | Another difference is that the list.sort() method is only defined for lists. In contrast, the sorted() function accepts any iterable. | 57% |
| | |  | f6 | You can also use the list.sort() method. It modifies the list in-place (and returns None to avoid confusion). Usually it’s less convenient than sorted() - but if you don’t need the original list, it’s slightly more effi… | 0% |
| 4 | Remarque que la fonction renvoie toujours une liste, même quand l'entrée est un texte. | `python-functions` | f1 | Return a new sorted list from the items in iterable. | 22% |
| | |  | f3 | key specifies a function of one argument that is used to extract a comparison key from each element in iterable (for example, key=str.lower). The default value is None (compare the elements directly). | 11% |
| 5 | Par défaut, range les nombres du plus petit au plus grand. | `python-functions` | f3 | key specifies a function of one argument that is used to extract a comparison key from each element in iterable (for example, key=str.lower). The default value is None (compare the elements directly). | 20% |
| | |  | f1 | Return a new sorted list from the items in iterable. | 0% |
| 6 | Pour du texte, elle classe les mots selon le numéro Unicode de chaque caractère. | `python-datastructures` | f12 | Lexicographical ordering for strings uses the Unicode code point number to order individual characters. | 50% |
| 7 | Cette méthode réalise un **tri en place** (*in-place sort*) : elle modifie la liste existante et renvoie . | `python-sorting` | f6 | You can also use the list.sort() method. It modifies the list in-place (and returns None to avoid confusion). Usually it’s less convenient than sorted() - but if you don’t need the original list, it’s slightly more effi… | 67% |
| | |  | f9 | The reverse parameter still maintains sort stability (so that records with equal keys retain the original order). | 22% |
| 8 | Par ailleurs, n'existe que pour les listes. | `python-sorting` | f7 | Another difference is that the list.sort() method is only defined for lists. In contrast, the sorted() function accepts any iterable. | 67% |
| | |  | f6 | You can also use the list.sort() method. It modifies the list in-place (and returns None to avoid confusion). Usually it’s less convenient than sorted() - but if you don’t need the original list, it’s slightly more effi… | 0% |
| 9 | Si tu n'as pas besoin de garder l'ordre initial, économise un peu de mémoire. | `python-sorting` | f6 | You can also use the list.sort() method. It modifies the list in-place (and returns None to avoid confusion). Usually it’s less convenient than sorted() - but if you don’t need the original list, it’s slightly more effi… | 25% |
| | |  | f9 | The reverse parameter still maintains sort stability (so that records with equal keys retain the original order). | 12% |
| 10 | ### Inverser l'ordre avec Pour classer les recettes de la plus élevée à la plus basse, ajoute l'argument nommé . | `python-functions` | f5 | The built-in sorted() function is guaranteed to be stable. A sort is stable if it guarantees not to change the relative order of elements that compare equal | 11% |
| | |  | f1 | Return a new sorted list from the items in iterable. | 0% |
| 11 | Par défaut, ce paramètre vaut . | `python-functions` | f3 | key specifies a function of one argument that is used to extract a comparison key from each element in iterable (for example, key=str.lower). The default value is None (compare the elements directly). | 67% |
| | |  | f4 | reverse is a boolean value. If set to True, then the list elements are sorted as if each comparison were reversed. | 67% |
| 12 | Quand tu passes , Python renverse les comparaisons et trie en ordre décroissant. | `python-functions` | f1 | Return a new sorted list from the items in iterable. | 0% |
| | |  | f2 | Has two optional arguments which must be specified as keyword arguments. | 0% |
| 13 | Les paramètres et doivent obligatoirement être écrits avec leur nom suivi du signe . | `python-functions` | f2 | Has two optional arguments which must be specified as keyword arguments. | 33% |
| | |  | f1 | Return a new sorted list from the items in iterable. | 0% |
| 14 | Python refuserait cet appel avec une . | `python-functions` | f1 | Return a new sorted list from the items in iterable. | 0% |
| | |  | f2 | Has two optional arguments which must be specified as keyword arguments. | 0% |
| 15 | C'est le rôle de la **key** (en français : clé de tri). | `python-functions` | f3 | key specifies a function of one argument that is used to extract a comparison key from each element in iterable (for example, key=str.lower). The default value is None (compare the elements directly). | 33% |
| | |  | f2 | Has two optional arguments which must be specified as keyword arguments. | 17% |
| 16 | Tu lui donnes le nom d'une fonction à un seul argument. | `python-functions` | f3 | key specifies a function of one argument that is used to extract a comparison key from each element in iterable (for example, key=str.lower). The default value is None (compare the elements directly). | 29% |
| | |  | f5 | The built-in sorted() function is guaranteed to be stable. A sort is stable if it guarantees not to change the relative order of elements that compare equal | 14% |
| 17 | Pendant le tri, Python appelle cette fonction une seule fois sur chaque élément pour obtenir sa clé. | `python-sorting` | f8 | This technique is fast because the key function is called exactly once for each input record. | 27% |
| | |  | f9 | The reverse parameter still maintains sort stability (so that records with equal keys retain the original order). | 18% |
| 18 | Ensuite, il compare ces clés entre elles et range les éléments d'origine dans l'ordre obtenu. | `python-functions` | f5 | The built-in sorted() function is guaranteed to be stable. A sort is stable if it guarantees not to change the relative order of elements that compare equal | 33% |
| | |  | f1 | Return a new sorted list from the items in iterable. | 11% |
| 19 | - trie des chaînes sans tenir compte des majuscules ni des minuscules. | `python-functions` | f1 | Return a new sorted list from the items in iterable. | 0% |
| | |  | f2 | Has two optional arguments which must be specified as keyword arguments. | 0% |
| 20 | Tu peux aussi utiliser pour comparer sans tenir compte de la casse. | `python-sorting` | f11 | For example, here’s a case-insensitive string comparison using str.casefold(): | 43% |
| | |  | f10 | This is needed because most cross-type comparisons raise a TypeError. | 14% |
| 21 | Parce que garantit un **tri stable** (*stable sort*). | `python-functions` | f5 | The built-in sorted() function is guaranteed to be stable. A sort is stable if it guarantees not to change the relative order of elements that compare equal | 40% |
| | |  | f1 | Return a new sorted list from the items in iterable. | 0% |
| 22 | Quand deux éléments ont la même clé, Python garde leur ordre d'arrivée d'origine. | `python-functions` | f1 | Return a new sorted list from the items in iterable. | 9% |
| | |  | f2 | Has two optional arguments which must be specified as keyword arguments. | 9% |
| 23 | Cette règle reste vraie même quand tu ajoutes . | `python-sorting` | f9 | The reverse parameter still maintains sort stability (so that records with equal keys retain the original order). | 17% |
| | |  | f6 | You can also use the list.sort() method. It modifies the list in-place (and returns None to avoid confusion). Usually it’s less convenient than sorted() - but if you don’t need the original list, it’s slightly more effi… | 0% |
| 24 | Python lève une exception . | `python-sorting` | f10 | This is needed because most cross-type comparisons raise a TypeError. | 67% |
| | |  | f6 | You can also use the list.sort() method. It modifies the list in-place (and returns None to avoid confusion). Usually it’s less convenient than sorted() - but if you don’t need the original list, it’s slightly more effi… | 0% |

## Termes en gras absents du glossaire

- tri en place
- tri stable

## Sorties de commande sans date de relevé

- aucune
