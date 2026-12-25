# Tableau des faits — def

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Pour éviter ces répétitions, Python te permet de créer ta propre **fonction** (*function*) avec le mot-clé **def**. | `python-doc-controlflow-en` | f1 | The keyword def introduces a function definition. It must be followed by the function name and the parenthesized list of formal parameters. | 45% |
| | |  | f2 | The statements that form the body of the function start at the next line, and must be indented. | 18% |
| 2 | Tu écris d'abord , suivi du nom de la fonction et de parenthèses. | `python-doc-controlflow-fr` | f7 | Le mot-clé def introduit une définition de fonction. Il doit être suivi du nom de la fonction et d'une liste, entre parenthèses, de ses paramètres. | 67% |
| 3 | Selon le guide de style PEP 8, ce nom s'écrit en , en minuscules avec des tirets bas. | `python-doc-controlflow-en` | f6 | The convention is to use UpperCamelCase for classes and lowercase_with_underscores for functions and methods. | 56% |
| | |  | f1 | The keyword def introduces a function definition. It must be followed by the function name and the parenthesized list of formal parameters. | 11% |
| 4 | Entre les parenthèses, tu places la liste des paramètres de la fonction, séparés par des virgules. | `python-doc-controlflow-en` | f1 | The keyword def introduces a function definition. It must be followed by the function name and the parenthesized list of formal parameters. | 62% |
| | |  | f2 | The statements that form the body of the function start at the next line, and must be indented. | 12% |
| 5 | Un **paramètre** (*parameter*) est un nom réservé dans la définition pour recevoir une valeur plus tard. | `python-faq-programming` | f8 | Parameters are defined by the names that appear in a function definition, whereas arguments are the values actually passed to a function when calling it. Parameters define what kind of arguments a function can accept. | 12% |
| 6 | Toutes ces lignes doivent être décalées vers la droite par une indentation de quatre espaces. | `python-doc-controlflow-en` | f2 | The statements that form the body of the function start at the next line, and must be indented. | 20% |
| | |  | f3 | The first statement of the function body can optionally be a string literal; this string literal is the function’s documentation string, or docstring. | 10% |
| 7 | ### Ajouter une docstring pour documenter la fonction La toute première instruction du corps peut être une chaîne de caractères entre triples guillemets doubles ( ). | `python-doc-controlflow-en` | f3 | The first statement of the function body can optionally be a string literal; this string literal is the function’s documentation string, or docstring. | 56% |
| | |  | f2 | The statements that form the body of the function start at the next line, and must be indented. | 19% |
| 8 | ### Ajouter une docstring pour documenter la fonction La toute première instruction du corps peut être une chaîne de caractères entre triples guillemets doubles ( ). | `pep-0257` | f10 | For consistency, always use """triple double quotes""" around docstrings. | 19% |
| | |  | f9 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 12% |
| 9 | On l'appelle une **docstring** (chaîne de documentation). | `python-doc-controlflow-en` | f3 | The first statement of the function body can optionally be a string literal; this string literal is the function’s documentation string, or docstring. | 75% |
| | |  | f1 | The keyword def introduces a function definition. It must be followed by the function name and the parenthesized list of formal parameters. | 0% |
| 10 | Pour une fonction simple, PEP 257 recommande de la faire tenir sur une seule ligne, terminée par un point. | `pep-0257` | f11 | One-liners are for really obvious cases. They should really fit on one line. | 27% |
| | |  | f12 | The docstring is a phrase ending in a period. It prescribes the function or method’s effect as a command (“Do this”, “Return that”), not as a description | 27% |
| 11 | Cette phrase décrit l'action à l'impératif, par exemple . | `pep-0257` | f12 | The docstring is a phrase ending in a period. It prescribes the function or method’s effect as a command (“Do this”, “Return that”), not as a description | 40% |
| | |  | f9 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 0% |
| 12 | Python range automatiquement ce texte dans l'attribut spécial de la fonction. | `pep-0257` | f9 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 43% |
| | |  | f12 | The docstring is a phrase ending in a period. It prescribes the function or method’s effect as a command (“Do this”, “Return that”), not as a description | 14% |
| 13 | Il associe simplement le nom de la fonction à ce bloc d'instructions dans sa table des noms. | `python-doc-controlflow-en` | f4 | A function definition associates the function name with the function object in the current symbol table. | 50% |
| | |  | f1 | The keyword def introduces a function definition. It must be followed by the function name and the parenthesized list of formal parameters. | 25% |
| 14 | Lors de l'appel, tu fournis des valeurs entre les parenthèses : ce sont les arguments. | `python-faq-programming` | f8 | Parameters are defined by the names that appear in a function definition, whereas arguments are the values actually passed to a function when calling it. Parameters define what kind of arguments a function can accept. | 57% |
| 15 | Les paramètres sont les noms écrits dans l'en-tête . | `python-faq-programming` | f8 | Parameters are defined by the names that appear in a function definition, whereas arguments are the values actually passed to a function when calling it. Parameters define what kind of arguments a function can accept. | 40% |
| 16 | Les arguments sont les valeurs concrètes que tu envoies lors de l'appel. | `python-faq-programming` | f8 | Parameters are defined by the names that appear in a function definition, whereas arguments are the values actually passed to a function when calling it. Parameters define what kind of arguments a function can accept. | 67% |
| 17 | En Python, même une fonction sans renvoie quand même une valeur à la fin : . | `python-doc-controlflow-en` | f5 | In fact, even functions without a return statement do return a value, albeit a rather boring one. This value is called None (it’s a built-in name). | 57% |
| | |  | f1 | The keyword def introduces a function definition. It must be followed by the function name and the parenthesized list of formal parameters. | 14% |

## Termes en gras absents du glossaire

- docstring
- paramètres
- arguments

## Sorties de commande sans date de relevé

- aucune
