# Tableau des faits — any-all

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python propose deux fonctions intégrées qui font ce travail en une seule ligne : ** ** et ** **. | `python-doc-functions` | f1 | Return True if any element of the iterable is true. If the iterable is empty, return False. | 0% |
| | |  | f2 | for element in iterable: if element: return True return False | 0% |
| 2 | Si aucun élément n'est vrai, elle renvoie . | `python-doc-functions` | f1 | Return True if any element of the iterable is true. If the iterable is empty, return False. | 60% |
| | |  | f2 | for element in iterable: if element: return True return False | 60% |
| 3 | Dès qu'elle rencontre un seul élément faux, elle renvoie . | `python-doc-functions` | f4 | for element in iterable: if not element: return False return True | 86% |
| | |  | f2 | for element in iterable: if element: return True return False | 71% |
| 4 | Un panier vide ne contient aucune mangue, pourtant renvoie en Python. | `python-doc-functions` | f1 | Return True if any element of the iterable is true. If the iterable is empty, return False. | 25% |
| | |  | f3 | Return True if all elements of the iterable are true (or if the iterable is empty). | 25% |
| 5 | Comme il n'y en a aucun dans une liste vide, renvoie . | `python-doc-functions` | f1 | Return True if any element of the iterable is true. If the iterable is empty, return False. | 33% |
| | |  | f3 | Return True if all elements of the iterable are true (or if the iterable is empty). | 33% |
| 6 | Elles utilisent le mécanisme de **court-circuit** (*short-circuit*), comme les opérateurs et . | `python-doc-stdtypes` | f5 | By default, an object is considered true unless its class defines either a __bool__() method that returns False or a __len__() method that returns zero, when called with the object. | 14% |
| | |  | f6 | constants defined to be false: None and False | 14% |
| 7 | Dès que la réponse finale est certaine, Python arrête la boucle interne sur-le-champ. | `python-doc-functions` | f2 | for element in iterable: if element: return True return False | 11% |
| | |  | f4 | for element in iterable: if not element: return False return True | 11% |
| 8 | Si le premier élément est , Python renvoie aussitôt. | `python-doc-functions` | f1 | Return True if any element of the iterable is true. If the iterable is empty, return False. | 40% |
| | |  | f2 | for element in iterable: if element: return True return False | 40% |
| 9 | Par défaut, tout objet est considéré comme vrai. | `python-doc-stdtypes` | f5 | By default, an object is considered true unless its class defines either a __bool__() method that returns False or a __len__() method that returns zero, when called with the object. | 83% |
| | |  | f10 | zero of any numeric type: 0, 0.0, 0j, Decimal(0), Fraction(0, 1) | 33% |
| 10 | Quelques valeurs précises font exception et sont considérées comme fausses : - les constantes et ; - les zéros numériques comme et ; - les textes et collections vides : , , , , , . | `python-doc-stdtypes` | f7 | empty sequences and collections: '', (), [], {}, set(), range(0) | 36% |
| | |  | f6 | constants defined to be false: None and False | 29% |
| 11 | Tout le reste est considéré comme vrai par Python. | `python-doc-stdtypes` | f5 | By default, an object is considered true unless its class defines either a __bool__() method that returns False or a __len__() method that returns zero, when called with the object. | 67% |
| | |  | f10 | zero of any numeric type: 0, 0.0, 0j, Decimal(0), Fraction(0, 1) | 33% |
| 12 | Tu peux éviter ce gaspillage en enlevant simplement les crochets : . | `python-tutorial-classes` | f8 | Generator expressions are more compact but less versatile than full generator definitions and tend to be more memory friendly than equivalent list comprehensions. | 17% |
| | |  | f9 | when provided as the sole argument to a function (as in the examples involving sum, set, max, and list above), the generator expression does not need to be wrapped in an additional set of parentheses. | 0% |
| 13 | Elle utilise donc moins de mémoire qu'une compréhension de liste. | `python-tutorial-classes` | f8 | Generator expressions are more compact but less versatile than full generator definitions and tend to be more memory friendly than equivalent list comprehensions. | 43% |
| | |  | f9 | when provided as the sole argument to a function (as in the examples involving sum, set, max, and list above), the generator expression does not need to be wrapped in an additional set of parentheses. | 0% |
| 14 | Tu écris directement au lieu de . | `python-tutorial-classes` | f8 | Generator expressions are more compact but less versatile than full generator definitions and tend to be more memory friendly than equivalent list comprehensions. | 33% |
| | |  | f9 | when provided as the sole argument to a function (as in the examples involving sum, set, max, and list above), the generator expression does not need to be wrapped in an additional set of parentheses. | 0% |
| 15 | En revanche, vaut car aucun élément n'est faux. | `python-doc-functions` | f4 | for element in iterable: if not element: return False return True | 29% |
| | |  | f1 | Return True if any element of the iterable is true. If the iterable is empty, return False. | 14% |
| 16 | **Cause** : Par définition, renvoie quand l'itérable ne contient aucun élément faux. | `python-doc-functions` | f4 | for element in iterable: if not element: return False return True | 44% |
| | |  | f1 | Return True if any element of the iterable is true. If the iterable is empty, return False. | 33% |
| 17 | : , et sont tous considérés comme faux par Python. | `python-doc-stdtypes` | f10 | zero of any numeric type: 0, 0.0, 0j, Decimal(0), Fraction(0, 1) | 60% |
| | |  | f5 | By default, an object is considered true unless its class defines either a __bool__() method that returns False or a __len__() method that returns zero, when called with the object. | 40% |
| 18 | : dès que lit (chaîne non vide, donc vraie), elle s'arrête et renvoie . | `python-doc-functions` | f1 | Return True if any element of the iterable is true. If the iterable is empty, return False. | 22% |
| | |  | f2 | for element in iterable: if element: return True return False | 22% |
| 19 | : et sont vrais, mais est faux. | `python-doc-stdtypes` | f10 | zero of any numeric type: 0, 0.0, 0j, Decimal(0), Fraction(0, 1) | 33% |
| | |  | f5 | By default, an object is considered true unless its class defines either a __bool__() method that returns False or a __len__() method that returns zero, when called with the object. | 0% |
| 20 | : sur un itérable vide, renvoie toujours car aucun élément faux n'est présent. | `python-doc-functions` | f1 | Return True if any element of the iterable is true. If the iterable is empty, return False. | 30% |
| | |  | f4 | for element in iterable: if not element: return False return True | 30% |

## Termes en gras absents du glossaire

- `any`
- `all`
- expression génératrice

## Sorties de commande sans date de relevé

- aucune
