# Tableau des faits — in-appartenance

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Tester si une valeur fait partie d'un groupe L'opérateur vérifie si une valeur appartient à un ensemble de valeurs. | `python-expressions` | f2 | The operator not in is defined to have the inverse truth value of in. | 18% |
| | |  | f4 | For container types such as list, tuple, set, frozenset, dict, or collections.deque, the expression x in y is equivalent to any(x is e or x == e for e in y). | 18% |
| 2 | Il renvoie un booléen : si la valeur est présente, et dans le cas contraire. | `python-expressions` | f2 | The operator not in is defined to have the inverse truth value of in. | 33% |
| | |  | f3 | All built-in sequences and set types support this as well as dictionary, for which in tests whether the dictionary has a given key. | 17% |
| 3 | Il parcourt les éléments un par un et vérifie si l'un d'eux est égal à ta valeur. | `python-expressions` | f2 | The operator not in is defined to have the inverse truth value of in. | 14% |
| | |  | f4 | For container types such as list, tuple, set, frozenset, dict, or collections.deque, the expression x in y is equivalent to any(x is e or x == e for e in y). | 14% |
| 4 | Sur une simple **chaîne de caractères** (*string*), ne cherche pas un mot entier mais une **sous-chaîne** (*substring*). | `python-expressions` | f5 | For the string and bytes types, x in y is True if and only if x is a substring of y. | 50% |
| | |  | f6 | Empty strings are always considered to be a substring of any other string, so "" in "abc" will return True. | 40% |
| 5 | ### Comment agit selon le type à droite Python n'utilise pas la même règle selon ce que tu places à droite de . | `python-stdtypes` | f8 | The in and not in operations have the same priorities as the comparison operations. | 10% |
| | |  | f9 | While the in and not in operations are used only for simple containment testing in the general case, some specialised sequences (such as str, bytes and bytearray) also use them for subsequence testing: | 0% |
| 6 | Python appelle ces regroupements des **conteneurs** (*containers*), comme les listes ou les tuples. | `python-expressions` | f4 | For container types such as list, tuple, set, frozenset, dict, or collections.deque, the expression x in y is equivalent to any(x is e or x == e for e in y). | 25% |
| | |  | f6 | Empty strings are always considered to be a substring of any other string, so "" in "abc" will return True. | 12% |
| 7 | Ici, retiens simplement que Python compare chaque élément entier du groupe avec la valeur de gauche. | `python-expressions` | f2 | The operator not in is defined to have the inverse truth value of in. | 9% |
| | |  | f4 | For container types such as list, tuple, set, frozenset, dict, or collections.deque, the expression x in y is equivalent to any(x is e or x == e for e in y). | 9% |
| 8 | L'opérateur vérifie alors si le texte de gauche apparaît n'importe où dans le texte de droite. | `python-expressions` | f2 | The operator not in is defined to have the inverse truth value of in. | 12% |
| | |  | f4 | For container types such as list, tuple, set, frozenset, dict, or collections.deque, the expression x in y is equivalent to any(x is e or x == e for e in y). | 12% |
| 9 | De plus, Python considère toujours la chaîne vide comme présente dans n'importe quel texte. | `python-expressions` | f6 | Empty strings are always considered to be a substring of any other string, so "" in "abc" will return True. | 40% |
| | |  | f3 | All built-in sequences and set types support this as well as dictionary, for which in tests whether the dictionary has a given key. | 10% |
| 10 | Python compare chaque élément avec l'égalité . | `python-expressions` | f4 | For container types such as list, tuple, set, frozenset, dict, or collections.deque, the expression x in y is equivalent to any(x is e or x == e for e in y). | 20% |
| | |  | f10 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 20% |
| 11 | L'opérateur renvoie exactement l'inverse de . | `python-expressions` | f2 | The operator not in is defined to have the inverse truth value of in. | 50% |
| | |  | f6 | Empty strings are always considered to be a substring of any other string, so "" in "abc" will return True. | 25% |
| 12 | Si vaut , alors vaut , et inversement. | `python-expressions` | f1 | The operators in and not in test for membership. x in s evaluates to True if x is a member of s, and False otherwise. | 33% |
| | |  | f5 | For the string and bytes types, x in y is True if and only if x is a substring of y. | 33% |
| 13 | Les opérateurs et ont exactement la même priorité que les comparaisons ( , , , ). | `python-stdtypes` | f8 | The in and not in operations have the same priorities as the comparison operations. | 40% |
| | |  | f9 | While the in and not in operations are used only for simple containment testing in the general case, some specialised sequences (such as str, bytes and bytearray) also use them for subsequence testing: | 0% |
| 14 | Cette priorité est plus élevée que celle des opérateurs logiques , et . | `python-expressions` | f10 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 40% |
| | |  | f1 | The operators in and not in test for membership. x in s evaluates to True if x is a member of s, and False otherwise. | 20% |
| 15 | L'opérateur attend à droite un texte ( ) ou un groupe de valeurs, comme un tuple ou une liste. | `python-expressions` | f4 | For container types such as list, tuple, set, frozenset, dict, or collections.deque, the expression x in y is equivalent to any(x is e or x == e for e in y). | 22% |
| | |  | f2 | The operator not in is defined to have the inverse truth value of in. | 11% |
| 16 | #### À retenir - renvoie si appartient à , et sinon. | `python-expressions` | f1 | The operators in and not in test for membership. x in s evaluates to True if x is a member of s, and False otherwise. | 25% |
| | |  | f2 | The operator not in is defined to have the inverse truth value of in. | 25% |
| 17 | - teste l'absence et reste plus lisible que . | `python-expressions` | f3 | All built-in sequences and set types support this as well as dictionary, for which in tests whether the dictionary has a given key. | 25% |
| | |  | f1 | The operators in and not in test for membership. x in s evaluates to True if x is a member of s, and False otherwise. | 0% |
| 18 | - Dans un groupe de valeurs, compare chaque élément entier ; dans une chaîne , il cherche une sous-chaîne. | `python-expressions` | f5 | For the string and bytes types, x in y is True if and only if x is a substring of y. | 22% |
| | |  | f6 | Empty strings are always considered to be a substring of any other string, so "" in "abc" will return True. | 22% |
| 19 | - et ont la même priorité que et s'évaluent avant , et . | `python-expressions` | f7 | Note that comparisons, membership tests, and identity tests, all have the same precedence and have a left-to-right chaining feature as described in the Comparisons section. | 50% |
| | |  | f10 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 25% |

## Termes en gras absents du glossaire

- test d'appartenance
- conteneurs

## Sorties de commande sans date de relevé

- aucune
