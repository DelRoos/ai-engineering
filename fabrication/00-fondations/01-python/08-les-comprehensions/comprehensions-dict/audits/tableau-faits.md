# Tableau des faits — comprehensions-dict

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python propose le même raccourci avec des accolades et pour deux autres collections. | `python-pep-274` | f11 | Dict comprehensions are just like list comprehensions, except that you group the expression using curly braces instead of square braces. Also, the left part before the for keyword expresses both a key and a value, separ… | 25% |
| | |  | f12 | However, Python 2.7 and 3.0 introduces this exact feature, as well as the closely related set comprehensions. | 12% |
| 2 | Une **compréhension d'ensemble** (*set comprehension*) fabrique un ensemble sans doublons. | `python-tutorial-datastructures` | f3 | Similarly to list comprehensions, set comprehensions are also supported, including comprehensions with unpacking: | 29% |
| | |  | f15 | You can’t use lists as keys, since lists can be modified in place using index assignments, slice assignments, or methods like append() and extend(). | 0% |
| 3 | Une **compréhension de dictionnaire** (*dict comprehension*) fabrique un dictionnaire qui associe chaque clé à une valeur. | `python-ref-expressions` | f14 | At run time, this corresponds roughly to: def make_dict_mapping_names_to_functions(iterable): result = {} for func in iterable: result[func.__name__] = func return result | 56% |
| | |  | f6 | As in other kinds of dictionary displays, the same key may be specified multiple times. Earlier values are overwritten by ones that are evaluated later. | 44% |
| 4 | Il regarde ce que tu écris juste avant le mot-clé . | `python-ref-expressions` | f7 | Starting with 3.8, the key is evaluated before the value, as proposed by PEP 572. | 33% |
| | |  | f1 | Dictionary comprehensions start with a colon-separated key-value pair instead of an expression. | 17% |
| 5 | Si tu écris une seule expression sans deux-points, Python construit un ensemble. | `python-ref-expressions` | f1 | Dictionary comprehensions start with a colon-separated key-value pair instead of an expression. | 38% |
| | |  | f10 | There is no special syntax for the empty set. The {} literal is a dictionary display that constructs an empty dictionary. Call set() with no arguments to get an empty set. | 25% |
| 6 | Si tu écris une clé et une valeur séparées par deux-points , Python construit un dictionnaire. | `python-pep-274` | f11 | Dict comprehensions are just like list comprehensions, except that you group the expression using curly braces instead of square braces. Also, the left part before the for keyword expresses both a key and a value, separ… | 67% |
| | |  | f12 | However, Python 2.7 and 3.0 introduces this exact feature, as well as the closely related set comprehensions. | 22% |
| 7 | En Python, des accolades vides créent toujours un dictionnaire vide, jamais un ensemble vide. | `python-ref-expressions` | f10 | There is no special syntax for the empty set. The {} literal is a dictionary display that constructs an empty dictionary. Call set() with no arguments to get an empty set. | 44% |
| | |  | f1 | Dictionary comprehensions start with a colon-separated key-value pair instead of an expression. | 22% |
| 8 | ### Comment fonctionne une compréhension d'ensemble Une compréhension d'ensemble suit exactement la même logique qu'une boucle qui remplit un ensemble avec . | `python-ref-expressions` | f2 | Set comprehensions work similarly. For example, here is a set of lowercase letters: | 33% |
| | |  | f13 | At run time, this corresponds roughly to calling this function: def make_lowercase_set(iterable): result = set() for x in iterable: result.add(x.lower()) return result | 33% |
| 9 | Pour chaque élément, il calcule ton expression et l'ajoute dans l'ensemble. | `python-ref-expressions` | f5 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 50% |
| | |  | f13 | At run time, this corresponds roughly to calling this function: def make_lowercase_set(iterable): result = set() for x in iterable: result.add(x.lower()) return result | 33% |
| 10 | ### Comment fonctionne une compréhension de dictionnaire Une compréhension de dictionnaire fonctionne comme une boucle qui crée un dictionnaire vide et remplit chaque entrée. | `python-ref-expressions` | f14 | At run time, this corresponds roughly to: def make_dict_mapping_names_to_functions(iterable): result = {} for func in iterable: result[func.__name__] = func return result | 55% |
| | |  | f13 | At run time, this corresponds roughly to calling this function: def make_lowercase_set(iterable): result = set() for x in iterable: result.add(x.lower()) return result | 45% |
| 11 | Depuis Python 3.8, Python calcule toujours l'expression de la clé en premier, puis celle de la valeur. | `python-ref-expressions` | f7 | Starting with 3.8, the key is evaluated before the value, as proposed by PEP 572. | 40% |
| | |  | f1 | Dictionary comprehensions start with a colon-separated key-value pair instead of an expression. | 20% |
| 12 | Comme dans tout dictionnaire, chaque clé produite doit être hachable. | `python-tutorial-datastructures` | f15 | You can’t use lists as keys, since lists can be modified in place using index assignments, slice assignments, or methods like append() and extend(). | 22% |
| | |  | f3 | Similarly to list comprehensions, set comprehensions are also supported, including comprehensions with unpacking: | 11% |
| 13 | En revanche, si tu tentes de mettre une liste comme clé, Python lève une erreur . | `python-tutorial-datastructures` | f3 | Similarly to list comprehensions, set comprehensions are also supported, including comprehensions with unpacking: | 22% |
| | |  | f15 | You can’t use lists as keys, since lists can be modified in place using index assignments, slice assignments, or methods like append() and extend(). | 22% |
| 14 | Python remplace alors l'ancienne valeur par la nouvelle, évaluée plus tard dans le parcours. | `python-ref-expressions` | f7 | Starting with 3.8, the key is evaluated before the value, as proposed by PEP 572. | 33% |
| | |  | f6 | As in other kinds of dictionary displays, the same key may be specified multiple times. Earlier values are overwritten by ones that are evaluated later. | 22% |
| 15 | Tu peux ajouter une condition après la clause , exactement comme dans une compréhension de liste. | `python-ref-expressions` | f2 | Set comprehensions work similarly. For example, here is a set of lowercase letters: | 33% |
| | |  | f8 | Aside from the iterable expression in the leftmost for clause, the comprehension is executed in a separate implicitly nested scope. This ensures that names assigned to in the target list don’t “leak” into the enclosing … | 22% |
| 16 | À chaque tour, Python teste d'abord la condition avant d'ajouter l'élément. | `python-ref-expressions` | f5 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 44% |
| | |  | f7 | Starting with 3.8, the key is evaluated before the value, as proposed by PEP 572. | 22% |
| 17 | Si le test est faux, Python saute cet élément et passe directement au suivant. | `python-ref-expressions` | f5 | At run time, the expression after if is evaluated before each element is added to the resulting container, and if it is false, the element is skipped. | 11% |
| | |  | f7 | Starting with 3.8, the key is evaluated before the value, as proposed by PEP 572. | 11% |
| 18 | En Python, une compréhension s'exécute dans sa propre portée isolée. | `python-ref-expressions` | f8 | Aside from the iterable expression in the leftmost for clause, the comprehension is executed in a separate implicitly nested scope. This ensures that names assigned to in the target list don’t “leak” into the enclosing … | 50% |
| | |  | f7 | Starting with 3.8, the key is evaluated before the value, as proposed by PEP 572. | 33% |
| 19 | Si une variable existe déjà dans ton script, la variable de la compréhension ne l'écrase pas. | `python-ref-expressions` | f2 | Set comprehensions work similarly. For example, here is a set of lowercase letters: | 17% |
| | |  | f6 | As in other kinds of dictionary displays, the same key may be specified multiple times. Earlier values are overwritten by ones that are evaluated later. | 17% |
| 20 | Pour créer un dictionnaire vide, tu écris . | `python-ref-expressions` | f10 | There is no special syntax for the empty set. The {} literal is a dictionary display that constructs an empty dictionary. Call set() with no arguments to get an empty set. | 50% |
| | |  | f14 | At run time, this corresponds roughly to: def make_dict_mapping_names_to_functions(iterable): result = {} for func in iterable: result[func.__name__] = func return result | 50% |
| 21 | En revanche, pour créer un ensemble vide, tu dois impérativement appeler . | `python-ref-expressions` | f10 | There is no special syntax for the empty set. The {} literal is a dictionary display that constructs an empty dictionary. Call set() with no arguments to get an empty set. | 43% |
| | |  | f13 | At run time, this corresponds roughly to calling this function: def make_lowercase_set(iterable): result = set() for x in iterable: result.add(x.lower()) return result | 29% |
| 22 | En réalité, il n'existe pas de compréhension de tuple en Python. | `python-ref-expressions` | f9 | There are no tuple comprehensions. A similar syntax is instead used for generator expressions, from which you can construct a tuple like this: | 60% |
| | |  | f7 | Starting with 3.8, the key is evaluated before the value, as proposed by PEP 572. | 40% |
| 23 | Écrire crée une expression génératrice, un objet paresseux que tu verras plus tard. | `python-ref-expressions` | f9 | There are no tuple comprehensions. A similar syntax is instead used for generator expressions, from which you can construct a tuple like this: | 38% |
| | |  | f1 | Dictionary comprehensions start with a colon-separated key-value pair instead of an expression. | 12% |
| 24 | Pour obtenir un tuple, passe cette expression directement à la fonction . | `python-ref-expressions` | f9 | There are no tuple comprehensions. A similar syntax is instead used for generator expressions, from which you can construct a tuple like this: | 33% |
| | |  | f1 | Dictionary comprehensions start with a colon-separated key-value pair instead of an expression. | 17% |
| 25 | Les parenthèses autour d'un créent une expression génératrice, pas un tuple. | `python-ref-expressions` | f9 | There are no tuple comprehensions. A similar syntax is instead used for generator expressions, from which you can construct a tuple like this: | 57% |
| | |  | f1 | Dictionary comprehensions start with a colon-separated key-value pair instead of an expression. | 14% |

## Termes en gras absents du glossaire

- compréhension d'ensemble
- compréhension de dictionnaire

## Sorties de commande sans date de relevé

- aucune
