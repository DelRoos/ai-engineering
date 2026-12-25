# Tableau des faits — methodes-listes

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Avec une liste, c'est l'inverse : une liste est **mutable** (*mutable*). | `python-library-stdtypes` | f8 | Some collection classes are mutable. The methods that add, subtract, or rearrange their members in place, and don’t return a specific item, never return the collection instance itself but None. | 25% |
| | |  | f9 | Lists are mutable sequences, typically used to store collections of homogeneous items (where the precise degree of similarity will vary by application). | 25% |
| 2 | Elles renvoient par défaut. | `python-tutorial-datastructures` | f7 | You might have noticed that methods like insert, remove or sort that only modify the list have no return value printed – they return the default None. | 100% |
| | |  | f1 | Add an item to the end of the list. | 0% |
| 3 | Elle ajoute un seul élément tout à la fin de la liste. | `python-tutorial-datastructures` | f1 | Add an item to the end of the list. | 83% |
| | |  | f2 | Extend the list by appending all the items from the iterable. | 33% |
| 4 | Elle parcourt un autre itérable et ajoute chacun de ses éléments à la fin. | `python-tutorial-datastructures` | f2 | Extend the list by appending all the items from the iterable. | 43% |
| | |  | f1 | Add an item to the end of the list. | 29% |
| 5 | Elle place un élément juste avant la position donnée par . | `python-tutorial-datastructures` | f3 | Insert an item at a given position. The first argument is the index of the element before which to insert, so a.insert(0, x) inserts at the front of the list, and a.insert(len(a), x) is equivalent to a.append(x). | 50% |
| | |  | f5 | Remove the item at the given position in the list, and return it. If no index is specified, a.pop() removes and returns the last item in the list. It raises an IndexError if the list is empty or the index is outside the… | 50% |
| 6 | Avec comme indice, l'élément se glisse tout au début de la liste. | `python-tutorial-datastructures` | f5 | Remove the item at the given position in the list, and return it. If no index is specified, a.pop() removes and returns the last item in the list. It raises an IndexError if the list is empty or the index is outside the… | 43% |
| | |  | f1 | Add an item to the end of the list. | 14% |
| 7 | Utiliser avec la longueur de la liste revient au même que . | `python-tutorial-datastructures` | f1 | Add an item to the end of the list. | 20% |
| | |  | f2 | Extend the list by appending all the items from the iterable. | 20% |
| 8 | Elle cherche le premier élément égal à et le supprime. | `python-tutorial-datastructures` | f4 | Remove the first item from the list whose value is equal to value. It raises a ValueError if there is no such item. | 60% |
| | |  | f1 | Add an item to the end of the list. | 20% |
| 9 | Si la valeur manque dans la liste, Python lève une erreur . | `python-tutorial-datastructures` | f5 | Remove the item at the given position in the list, and return it. If no index is specified, a.pop() removes and returns the last item in the list. It raises an IndexError if the list is empty or the index is outside the… | 33% |
| | |  | f1 | Add an item to the end of the list. | 17% |
| 10 | Cette méthode supprime l'élément à l'indice donné et te le renvoie. | `python-tutorial-datastructures` | f5 | Remove the item at the given position in the list, and return it. If no index is specified, a.pop() removes and returns the last item in the list. It raises an IndexError if the list is empty or the index is outside the… | 67% |
| | |  | f3 | Insert an item at a given position. The first argument is the index of the element before which to insert, so a.insert(0, x) inserts at the front of the list, and a.insert(len(a), x) is equivalent to a.append(x). | 50% |
| 11 | Sans argument, retire et renvoie le dernier élément de la liste. | `python-tutorial-datastructures` | f5 | Remove the item at the given position in the list, and return it. If no index is specified, a.pop() removes and returns the last item in the list. It raises an IndexError if the list is empty or the index is outside the… | 83% |
| | |  | f1 | Add an item to the end of the list. | 33% |
| 12 | Si la liste est vide ou l'indice hors limites, lève une erreur . | `python-tutorial-datastructures` | f5 | Remove the item at the given position in the list, and return it. If no index is specified, a.pop() removes and returns the last item in the list. It raises an IndexError if the list is empty or the index is outside the… | 86% |
| | |  | f1 | Add an item to the end of the list. | 14% |
| 13 | Enfin, la méthode vide complètement la liste d'un seul coup. | `python-tutorial-datastructures` | f1 | Add an item to the end of the list. | 38% |
| | |  | f2 | Extend the list by appending all the items from the iterable. | 38% |
| 14 | Les méthodes qui modifient une liste en place sans renvoyer d'élément précis renvoient toujours . | `python-library-stdtypes` | f8 | Some collection classes are mutable. The methods that add, subtract, or rearrange their members in place, and don’t return a specific item, never return the collection instance itself but None. | 67% |
| | |  | f9 | Lists are mutable sequences, typically used to store collections of homogeneous items (where the precise degree of similarity will vary by application). | 0% |
| 15 | Elles ne renvoient jamais la liste elle-même. | `python-library-stdtypes` | f8 | Some collection classes are mutable. The methods that add, subtract, or rearrange their members in place, and don’t return a specific item, never return the collection instance itself but None. | 50% |
| | |  | f9 | Lists are mutable sequences, typically used to store collections of homogeneous items (where the precise degree of similarity will vary by application). | 0% |

## Termes en gras absents du glossaire

- mutable
- en place

## Sorties de commande sans date de relevé

- aucune
