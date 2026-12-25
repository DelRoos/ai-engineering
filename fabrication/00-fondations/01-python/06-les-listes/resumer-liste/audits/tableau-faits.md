# Tableau des faits — resumer-liste

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Compter les éléments avec len() La fonction (de l'anglais *length*, longueur) compte le nombre d'éléments d'une séquence ou d'une collection. | `python-functions` | f1 | Return the length (the number of items) of an object. The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set). | 62% |
| | |  | f5 | If multiple items are minimal, the function returns the first one encountered. | 8% |
| 2 | Elle accepte une liste, une chaîne de caractères, un , mais aussi d'autres conteneurs que tu verras bientôt. | `python-functions` | f1 | Return the length (the number of items) of an object. The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set). | 20% |
| | |  | f7 | The iterable’s items are normally numbers, and the start value is not allowed to be a string. | 20% |
| 3 | ### Trouver le plus petit et le plus grand avec min() et max() La fonction parcourt un **itérable** (*iterable*), comme une liste ou un . | `python-functions` | f2 | Return the smallest item in an iterable or the smallest of two or more arguments. | 36% |
| | |  | f3 | Return the largest item in an iterable or the largest of two or more arguments. | 36% |
| 4 | Elle renvoie sa plus petite valeur. | `python-functions` | f1 | Return the length (the number of items) of an object. The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set). | 33% |
| | |  | f2 | Return the smallest item in an iterable or the smallest of two or more arguments. | 33% |
| 5 | À l'inverse, renvoie sa plus grande valeur. | `python-functions` | f1 | Return the length (the number of items) of an object. The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set). | 25% |
| | |  | f2 | Return the smallest item in an iterable or the smallest of two or more arguments. | 25% |
| 6 | Si plusieurs éléments sont ex aequo pour la plus petite ou la plus grande valeur, Python renvoie le premier rencontré. | `python-functions` | f10 | If multiple items are maximal, the function returns the first one encountered. | 50% |
| | |  | f5 | If multiple items are minimal, the function returns the first one encountered. | 40% |
| 7 | Tu peux aussi passer plusieurs arguments séparés par des virgules, comme . | `python-functions` | f2 | Return the smallest item in an iterable or the smallest of two or more arguments. | 25% |
| | |  | f3 | Return the largest item in an iterable or the largest of two or more arguments. | 25% |
| 8 | Il lève une erreur . | `python-functions` | f4 | The default argument specifies an object to return if the provided iterable is empty. If the iterable is empty and default is not provided, a ValueError is raised. | 50% |
| | |  | f1 | Return the length (the number of items) of an object. The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set). | 0% |
| 9 | Pour éviter ce plantage, utilise l'argument nommé . | `python-functions` | f4 | The default argument specifies an object to return if the provided iterable is empty. If the iterable is empty and default is not provided, a ValueError is raised. | 40% |
| | |  | f1 | Return the length (the number of items) of an object. The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set). | 0% |
| 10 | ### Additionner avec sum() et calculer une moyenne La fonction additionne les éléments d'un itérable de gauche à droite et renvoie le total. | `python-functions` | f6 | Sums start and the items of an iterable from left to right and returns the total. | 69% |
| | |  | f2 | Return the smallest item in an iterable or the smallest of two or more arguments. | 23% |
| 11 | Cette valeur de départ s'appelle et vaut par défaut. | `python-functions` | f6 | Sums start and the items of an iterable from left to right and returns the total. | 20% |
| | |  | f1 | Return the length (the number of items) of an object. The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set). | 0% |
| 12 | Tu peux changer ce point de départ avec le second argument . | `python-functions` | f1 | Return the length (the number of items) of an object. The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set). | 17% |
| | |  | f4 | The default argument specifies an object to return if the provided iterable is empty. If the iterable is empty and default is not provided, a ValueError is raised. | 17% |
| 13 | ### Ce que ces fonctions refusent Pour que et comparent deux éléments, la comparaison doit avoir un sens. | `python-stdtypes` | f9 | The <, <=, > and >= operators are only defined where they make sense; for example, they raise a TypeError exception when one of the arguments is a complex number. | 22% |
| 14 | Il lève alors une exception . | `python-stdtypes` | f9 | The <, <=, > and >= operators are only defined where they make sense; for example, they raise a TypeError exception when one of the arguments is a complex number. | 67% |
| 15 | De son côté, est prévue pour des nombres. | `python-functions` | f7 | The iterable’s items are normally numbers, and the start value is not allowed to be a string. | 33% |
| | |  | f1 | Return the length (the number of items) of an object. The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set). | 0% |
| 16 | Elle refuse explicitement d'additionner des chaînes de caractères, et ne peut pas non plus être une chaîne. | `python-functions` | f7 | The iterable’s items are normally numbers, and the start value is not allowed to be a string. | 56% |
| | |  | f8 | The preferred, fast way to concatenate a sequence of strings is by calling ''.join(sequence). | 22% |
| 17 | Pour coller plusieurs textes bout à bout, la méthode recommandée par Python est . | `python-functions` | f8 | The preferred, fast way to concatenate a sequence of strings is by calling ''.join(sequence). | 29% |
| | |  | f2 | Return the smallest item in an iterable or the smallest of two or more arguments. | 14% |

## Termes en gras absents du glossaire

- fonction intégrée
- valeur par défaut

## Sorties de commande sans date de relevé

- aucune
