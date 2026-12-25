# Tableau des faits — booleens

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python représente cette réponse à l'aide d'un type de valeur dédié : le **booléen** (*boolean*), noté **bool**. | `python-stdtypes` | f2 | The built-in function bool() converts any value to a boolean, if the value can be interpreted as a truth value (see section Truth Value Testing above). | 33% |
| | |  | f1 | Booleans represent truth values. The bool type has exactly two constant instances: True and False. | 17% |
| 2 | Au contraire, le type ne possède que deux constantes : (vrai) et (faux). | `python-stdtypes` | f1 | Booleans represent truth values. The bool type has exactly two constant instances: True and False. | 57% |
| | |  | f3 | constants defined to be false: None and False | 29% |
| 3 | En Python, un booléen tranche toujours : sa valeur vaut soit , soit . | `python-stdtypes` | f2 | The built-in function bool() converts any value to a boolean, if the value can be interpreted as a truth value (see section Truth Value Testing above). | 29% |
| | |  | f7 | There are eight comparison operations in Python. They all have the same priority (which is higher than that of the Boolean operations). | 14% |
| 4 | Si tu veux convertir un booléen en nombre, utilise explicitement . | `python-stdtypes` | f2 | The built-in function bool() converts any value to a boolean, if the value can be interpreted as a truth value (see section Truth Value Testing above). | 17% |
| | |  | f1 | Booleans represent truth values. The bool type has exactly two constant instances: True and False. | 0% |
| 5 | Python propose six opérateurs pour comparer des valeurs : \| Opérateur \| Signification \| Exemple \| Résultat \| \| --- \| --- \| --- \| --- \| \| \| égal à \| \| \| \| \| différent de \| \| \| \| \| strictement inféri… | `python-expressions` | f11 | The operators <, >, ==, >=, <=, and != compare the values of two objects. The objects do not need to have the same type. | 20% |
| | |  | f10 | Comparisons yield boolean values: True or False. | 5% |
| 6 | Les calculs arithmétiques ( , , , ) s'exécutent toujours avant les comparaisons. | `python-expressions` | f10 | Comparisons yield boolean values: True or False. | 17% |
| | |  | f12 | Comparisons can be chained arbitrarily, e.g., x < y <= z is equivalent to x < y and y <= z, except that y is evaluated only once (but in both cases z is not evaluated at all when x < y is found to be false). | 17% |
| 7 | Python accepte exactement cette écriture ! | `python-expressions` | f15 | Unlike C, all comparison operations in Python have the same priority, which is lower than that of any arithmetic, shifting or bitwise operation. | 25% |
| | |  | f10 | Comparisons yield boolean values: True or False. | 0% |
| 8 | Python l'interprète comme deux comparaisons liées par un « et » logique : et . | `python-expressions` | f10 | Comparisons yield boolean values: True or False. | 14% |
| | |  | f11 | The operators <, >, ==, >=, <=, and != compare the values of two objects. The objects do not need to have the same type. | 14% |
| 9 | Il s'arrête même tout de suite si la première partie est déjà fausse. | `python-expressions` | f11 | The operators <, >, ==, >=, <=, and != compare the values of two objects. The objects do not need to have the same type. | 12% |
| | |  | f15 | Unlike C, all comparison operations in Python have the same priority, which is lower than that of any arithmetic, shifting or bitwise operation. | 12% |
| 10 | Quand tu compares un entier ( ) et un nombre décimal ( ), Python compare leurs valeurs mathématiques exactes. | `python-stdtypes` | f9 | A comparison between numbers of different types behaves as though the exact values of those numbers were being compared. | 27% |
| | |  | f1 | Booleans represent truth values. The bool type has exactly two constant instances: True and False. | 9% |
| 11 | Il utilise le code numérique Unicode de chaque caractère (celui que renvoie la fonction ). | `python-expressions` | f13 | Strings (instances of str) compare lexicographically using the numerical Unicode code points (the result of the built-in function ord()) of their characters. | 22% |
| | |  | f10 | Comparisons yield boolean values: True or False. | 0% |
| 12 | Sauf exceptions prévues comme et , deux objets de types différents ne sont jamais égaux. | `python-stdtypes` | f8 | Unless stated otherwise, objects of different types never compare equal. | 70% |
| | |  | f9 | A comparison between numbers of different types behaves as though the exact values of those numbers were being compared. | 30% |
| 13 | Python refuse de deviner et lève immédiatement une . | `python-expressions` | f14 | A default order comparison (<, >, <=, and >=) is not provided; an attempt raises TypeError. | 20% |
| | |  | f15 | Unlike C, all comparison operations in Python have the same priority, which is lower than that of any arithmetic, shifting or bitwise operation. | 20% |
| 14 | ### Convertir une valeur en booléen avec Python fournit la fonction intégrée , qui convertit une valeur en booléen si cette valeur peut être interprétée comme une valeur de vérité. | `python-stdtypes` | f2 | The built-in function bool() converts any value to a boolean, if the value can be interpreted as a truth value (see section Truth Value Testing above). | 77% |
| | |  | f4 | zero of any numeric type: 0, 0.0, 0j, Decimal(0), | 15% |
| 15 | Dans Python, certaines valeurs précises sont considérées comme fausses lors d'un test de vérité : - les constantes et ; - le zéro de tout type numérique, comme ( ) ou ( ) ; - les chaînes de caractères vides et les colle… | `python-stdtypes` | f3 | constants defined to be false: None and False | 35% |
| | |  | f4 | zero of any numeric type: 0, 0.0, 0j, Decimal(0), | 35% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
