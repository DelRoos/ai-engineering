# Tableau des faits — and-or-not

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python propose trois mots-clés pour combiner plusieurs conditions en une seule ligne : , et . | `python-stdtypes` | f10 | Comparisons can be chained arbitrarily; for example, x < y <= z is equivalent to x < y and y <= z, except that y is evaluated only once (but in both cases z is not evaluated at all when x < y is found to be false). | 10% |
| | |  | f1 | These are the Boolean operations, ordered by ascending priority: | 0% |
| 2 | En Python, le fonctionnement suit exactement cette logique : - est vrai seulement si et sont tous les deux vrais. | `python-stdtypes` | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 10% |
| | |  | f3 | This is a short-circuit operator, so it only evaluates the second argument if the first one is true. | 10% |
| 3 | En Python, le fonctionnement suit exactement cette logique : - est vrai seulement si et sont tous les deux vrais. | `python-expressions` | f4 | The operator not yields True if its argument is false, False otherwise. | 0% |
| | |  | f6 | Note that neither and nor or restrict the value and type they return to False and True, but rather return the last evaluated argument. | 0% |
| 4 | En Python, il existe aussi une **priorité des opérateurs** (*operator precedence*). | `python-stdtypes` | f5 | not has a lower priority than non-Boolean operators, so not a == b is interpreted as not (a == b), and a == not b is a syntax error. | 29% |
| | |  | f1 | These are the Boolean operations, ordered by ascending priority: | 14% |
| 5 | Python suit cet ordre précis, du plus prioritaire au moins prioritaire : 1. | `python-stdtypes` | f1 | These are the Boolean operations, ordered by ascending priority: | 0% |
| | |  | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 0% |
| 6 | Python suit cet ordre précis, du plus prioritaire au moins prioritaire : 1. | `python-expressions` | f4 | The operator not yields True if its argument is false, False otherwise. | 0% |
| | |  | f6 | Note that neither and nor or restrict the value and type they return to False and True, but rather return the last evaluated argument. | 0% |
| 7 | C'est pour cela que veut dire . | `python-stdtypes` | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 25% |
| | |  | f3 | This is a short-circuit operator, so it only evaluates the second argument if the first one is true. | 25% |
| 8 | Sans parenthèses, ne porterait que sur , car passe avant . | `python-stdtypes` | f1 | These are the Boolean operations, ordered by ascending priority: | 0% |
| | |  | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 0% |
| 9 | C'est équivalent à , mais n'est évalué qu'une seule fois. | `python-stdtypes` | f10 | Comparisons can be chained arbitrarily; for example, x < y <= z is equivalent to x < y and y <= z, except that y is evaluated only once (but in both cases z is not evaluated at all when x < y is found to be false). | 62% |
| | |  | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 12% |
| 10 | Python fait pareil grâce à l'évaluation en **court-circuit** (*short-circuit*). | `python-stdtypes` | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 38% |
| | |  | f3 | This is a short-circuit operator, so it only evaluates the second argument if the first one is true. | 38% |
| 11 | Avec , Python évalue en premier. | `python-stdtypes` | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 33% |
| | |  | f3 | This is a short-circuit operator, so it only evaluates the second argument if the first one is true. | 33% |
| 12 | Avec , Python évalue aussi en premier. | `python-stdtypes` | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 25% |
| | |  | f3 | This is a short-circuit operator, so it only evaluates the second argument if the first one is true. | 25% |
| 13 | Les valeurs considérées comme fausses sont , , zéro ( , ) et les chaînes ou conteneurs vides comme . | `python-expressions` | f8 | In the context of Boolean operations, and also when expressions are used by control flow statements, the following values are interpreted as false: False, None, numeric zero of all types, and empty strings and container… | 62% |
| | |  | f9 | All other values are interpreted as true. | 25% |
| 14 | Toutes les autres valeurs sont considérées comme vraies. | `python-expressions` | f9 | All other values are interpreted as true. | 83% |
| | |  | f8 | In the context of Boolean operations, and also when expressions are used by control flow statements, the following values are interpreted as false: False, None, numeric zero of all types, and empty strings and container… | 17% |
| 15 | Ils renvoient tout simplement le dernier **opérande** (*operand*) qu'ils ont évalué. | `python-expressions` | f6 | Note that neither and nor or restrict the value and type they return to False and True, but rather return the last evaluated argument. | 38% |
| | |  | f8 | In the context of Boolean operations, and also when expressions are used by control flow statements, the following values are interpreted as false: False, None, numeric zero of all types, and empty strings and container… | 12% |
| 16 | Pour , si est faux, Python renvoie ; sinon, il renvoie . | `python-stdtypes` | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 75% |
| | |  | f3 | This is a short-circuit operator, so it only evaluates the second argument if the first one is true. | 75% |
| 17 | Pour , si est vrai, Python renvoie ; sinon, il renvoie . | `python-stdtypes` | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 75% |
| | |  | f3 | This is a short-circuit operator, so it only evaluates the second argument if the first one is true. | 75% |
| 18 | Seul fabrique une nouvelle valeur et renvoie toujours ou . | `python-expressions` | f7 | Because not has to create a new value, it returns a boolean value regardless of the type of its argument (for example, not 'foo' produces False rather than ''.) | 67% |
| | |  | f4 | The operator not yields True if its argument is false, False otherwise. | 17% |
| 19 | Cela permet une astuce très pratique en Python pour donner une valeur par défaut. | `python-expressions` | f6 | Note that neither and nor or restrict the value and type they return to False and True, but rather return the last evaluated argument. | 11% |
| | |  | f7 | Because not has to create a new value, it returns a boolean value regardless of the type of its argument (for example, not 'foo' produces False rather than ''.) | 11% |
| 20 | Si un client a une remise de FCFA, vaut , car est considéré comme faux. | `python-expressions` | f8 | In the context of Boolean operations, and also when expressions are used by control flow statements, the following values are interpreted as false: False, None, numeric zero of all types, and empty strings and container… | 25% |
| | |  | f4 | The operator not yields True if its argument is false, False otherwise. | 12% |
| 21 | Or la chaîne n'est pas vide, donc elle est toujours considérée comme vraie. | `python-expressions` | f7 | Because not has to create a new value, it returns a boolean value regardless of the type of its argument (for example, not 'foo' produces False rather than ''.) | 12% |
| | |  | f8 | In the context of Boolean operations, and also when expressions are used by control flow statements, the following values are interpreted as false: False, None, numeric zero of all types, and empty strings and container… | 12% |
| 22 | Si tu écris , Python s'arrête avant même de lancer le script avec une . | `python-stdtypes` | f1 | These are the Boolean operations, ordered by ascending priority: | 0% |
| | |  | f2 | This is a short-circuit operator, so it only evaluates the second argument if the first one is false. | 0% |
| 23 | La cause vient de la priorité : est plus prioritaire que . | `python-stdtypes` | f1 | These are the Boolean operations, ordered by ascending priority: | 25% |
| | |  | f5 | not has a lower priority than non-Boolean operators, so not a == b is interpreted as not (a == b), and a == not b is a syntax error. | 25% |
| 24 | L'opérateur renvoie toujours un booléen inversé, soit . | `python-expressions` | f7 | Because not has to create a new value, it returns a boolean value regardless of the type of its argument (for example, not 'foo' produces False rather than ''.) | 67% |
| | |  | f4 | The operator not yields True if its argument is false, False otherwise. | 17% |

## Termes en gras absents du glossaire

- court-circuit

## Sorties de commande sans date de relevé

- aucune
