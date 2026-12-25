# Tableau des faits — parcourir-dict

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Quand tu écris , Python parcourt directement les clés du dictionnaire. | `python-library-stdtypes` | f1 | Return an iterator over the keys of the dictionary. This is a shortcut for iter(d.keys()). | 43% |
| | |  | f7 | Changed in version 3.7: Dictionary order is guaranteed to be insertion order. | 43% |
| 2 | Pour travailler uniquement sur les montants, appelle la méthode sur le dictionnaire. | `python-library-stdtypes` | f2 | Return a new view of the dictionary’s keys. See the documentation of view objects. | 33% |
| | |  | f3 | Return a new view of the dictionary’s values. See the documentation of view objects. | 33% |
| 3 | Dans ce cas, utilise la méthode . | `python-tutorial-datastructures` | f5 | When looping through dictionaries, the key and corresponding value can be retrieved at the same time using the items() method. | 33% |
| 4 | Comme tu as déjà vu l'unpacking (déballage), tu peux écrire . | `python-tutorial-datastructures` | f5 | When looping through dictionaries, the key and corresponding value can be retrieved at the same time using the items() method. | 0% |
| 5 | Depuis Python 3.7, l'ordre d'insertion est garanti lors du parcours. | `python-library-stdtypes` | f7 | Changed in version 3.7: Dictionary order is guaranteed to be insertion order. | 71% |
| | |  | f1 | Return an iterator over the keys of the dictionary. This is a shortcut for iter(d.keys()). | 0% |
| 6 | Elles renvoient chacune une **vue** (*dictionary view*), un objet léger qui regarde directement le dictionnaire d'origine. | `python-library-stdtypes` | f6 | The objects returned by dict.keys(), dict.values() and dict.items() are view objects. They provide a dynamic view on the dictionary’s entries, which means that when the dictionary changes, the view reflects these change… | 36% |
| | |  | f1 | Return an iterator over the keys of the dictionary. This is a shortcut for iter(d.keys()). | 27% |
| 7 | En Python, ajouter ou supprimer des clés pendant le parcours d'une vue perturbe l'itération. | `python-library-stdtypes` | f8 | Iterating views while adding or deleting entries in the dictionary may raise a RuntimeError or fail to iterate over all entries. | 30% |
| | |  | f2 | Return a new view of the dictionary’s keys. See the documentation of view objects. | 20% |
| 8 | Elles restent liées au dictionnaire en direct, et elles acceptent le test d'appartenance . | `python-library-stdtypes` | f9 | Return True if x is in the underlying dictionary’s keys, values or items (in the latter case, x should be a (key, value) tuple). | 29% |
| | |  | f1 | Return an iterator over the keys of the dictionary. This is a shortcut for iter(d.keys()). | 14% |
| 9 | **Cause** : Python interdit d'ajouter ou de retirer des entrées pendant qu'une boucle parcourt le dictionnaire. | `python-library-stdtypes` | f8 | Iterating views while adding or deleting entries in the dictionary may raise a RuntimeError or fail to iterate over all entries. | 36% |
| | |  | f4 | Return a new view of the dictionary’s items ((key, value) pairs). See the documentation of view objects. | 18% |
| 10 | **Correction** : ajoute dès que tu veux récupérer la clé et la valeur dans deux variables après : . | `python-tutorial-datastructures` | f5 | When looping through dictionaries, the key and corresponding value can be retrieved at the same time using the items() method. | 30% |

## Termes en gras absents du glossaire

- RuntimeError

## Sorties de commande sans date de relevé

- aucune
