# Tableau des faits — arguments

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Si tu l'omets à l'appel, Python utilise la valeur prévue par défaut. | `python-doc-controlflow-en` | f1 | The most useful form is to specify a default value for one or more arguments. This creates a function that can be called with fewer arguments than it is defined to allow. | 29% |
| | |  | f6 | This also includes non-optional arguments (e.g. parrot(voltage=1000) is valid too). | 29% |
| 2 | Tu peux donc appeler la fonction avec moins d'arguments que sa définition n'en prévoit. | `python-doc-controlflow-en` | f1 | The most useful form is to specify a default value for one or more arguments. This creates a function that can be called with fewer arguments than it is defined to allow. | 67% |
| | |  | f3 | Functions can also be called using keyword arguments of the form kwarg=value. | 11% |
| 3 | Dans une définition classique, si un paramètre a une valeur par défaut, tous les suivants doivent en avoir une. | `python-doc-compound-stmts-en` | f2 | If a parameter has a default value, all following parameters up until the “*” must also have a default value — this is a syntactic restriction that is not expressed by the grammar. | 78% |
| | |  | f10 | Default parameter values are evaluated from left to right when the function definition is executed. This means that the expression is evaluated once, when the function is defined, and that the same “pre-computed” value … | 22% |
| 4 | On appelle cela un **argument nommé** (*keyword argument*). | `python-doc-controlflow-en` | f5 | All the keyword arguments passed must match one of the arguments accepted by the function (e.g. actor is not a valid argument for the parrot function), and their order is not important. | 60% |
| | |  | f3 | Functions can also be called using keyword arguments of the form kwarg=value. | 20% |
| 5 | Avec des arguments nommés, leur ordre entre eux n'a aucune importance. | `python-doc-controlflow-en` | f5 | All the keyword arguments passed must match one of the arguments accepted by the function (e.g. actor is not a valid argument for the parrot function), and their order is not important. | 56% |
| | |  | f3 | Functions can also be called using keyword arguments of the form kwarg=value. | 22% |
| 6 | Tu peux même passer un paramètre obligatoire par son nom, comme . | `python-doc-controlflow-en` | f7 | No argument may receive a value more than once. | 29% |
| | |  | f3 | Functions can also be called using keyword arguments of the form kwarg=value. | 14% |
| 7 | En revanche, les arguments positionnels doivent toujours précéder les arguments nommés dans un appel. | `python-doc-controlflow-en` | f4 | In a function call, keyword arguments must follow positional arguments. | 62% |
| | |  | f3 | Functions can also be called using keyword arguments of the form kwarg=value. | 25% |
| 8 | De plus, chaque nom utilisé doit correspondre à un paramètre défini par la fonction. | `python-doc-controlflow-en` | f5 | All the keyword arguments passed must match one of the arguments accepted by the function (e.g. actor is not a valid argument for the parrot function), and their order is not important. | 50% |
| | |  | f3 | Functions can also be called using keyword arguments of the form kwarg=value. | 25% |
| 9 | Pour comprendre ce qui se passe, imagine que Python prépare une case vide par paramètre. | `python-doc-expressions-en` | f9 | If there are any unfilled slots for which no default value is specified, a TypeError exception is raised. | 38% |
| | |  | f8 | First, a list of unfilled slots is created for the formal parameters. If there are N positional arguments, they are placed in the first N slots. Next, for each keyword argument, the identifier is used to determine the c… | 25% |
| 10 | D'abord, il place les arguments positionnels dans les premières cases. | `python-doc-expressions-en` | f8 | First, a list of unfilled slots is created for the formal parameters. If there are N positional arguments, they are placed in the first N slots. Next, for each keyword argument, the identifier is used to determine the c… | 100% |
| | |  | f14 | If there are more positional arguments than there are formal parameter slots, a TypeError exception is raised, unless a formal parameter using the syntax *identifier is present | 50% |
| 11 | Ensuite, pour chaque argument nommé, il cherche la case du même nom et y range la valeur. | `python-doc-expressions-en` | f8 | First, a list of unfilled slots is created for the formal parameters. If there are N positional arguments, they are placed in the first N slots. Next, for each keyword argument, the identifier is used to determine the c… | 40% |
| | |  | f9 | If there are any unfilled slots for which no default value is specified, a TypeError exception is raised. | 40% |
| 12 | Enfin, il remplit les cases encore vides avec les valeurs par défaut du . | `python-doc-expressions-en` | f8 | First, a list of unfilled slots is created for the formal parameters. If there are N positional arguments, they are placed in the first N slots. Next, for each keyword argument, the identifier is used to determine the c… | 86% |
| | |  | f13 | Otherwise, the argument is placed in the slot, filling it (even if the expression is None, it fills the slot). | 29% |
| 13 | Ce système de cases explique quatre erreurs fréquentes : - En cas de doublon : aucun paramètre ne peut recevoir deux valeurs à la fois. | `python-doc-controlflow-en` | f7 | No argument may receive a value more than once. | 33% |
| | |  | f3 | Functions can also be called using keyword arguments of the form kwarg=value. | 7% |
| 14 | Si une case déjà remplie par position reçoit aussi un argument nommé, Python lève . | `python-doc-expressions-en` | f9 | If there are any unfilled slots for which no default value is specified, a TypeError exception is raised. | 50% |
| | |  | f8 | First, a list of unfilled slots is created for the formal parameters. If there are N positional arguments, they are placed in the first N slots. Next, for each keyword argument, the identifier is used to determine the c… | 40% |
| 15 | - En cas d'oubli : s'il reste une case vide sans valeur par défaut, Python lève . | `python-doc-expressions-en` | f9 | If there are any unfilled slots for which no default value is specified, a TypeError exception is raised. | 80% |
| | |  | f8 | First, a list of unfilled slots is created for the formal parameters. If there are N positional arguments, they are placed in the first N slots. Next, for each keyword argument, the identifier is used to determine the c… | 30% |
| 16 | - En cas d'excès : si tu passes plus d'arguments positionnels qu'il n'y a de cases, Python lève . | `python-doc-expressions-en` | f14 | If there are more positional arguments than there are formal parameter slots, a TypeError exception is raised, unless a formal parameter using the syntax *identifier is present | 50% |
| | |  | f9 | If there are any unfilled slots for which no default value is specified, a TypeError exception is raised. | 40% |
| 17 | - En cas de nom inconnu : si un argument nommé ne correspond à aucun paramètre, Python lève . | `python-doc-expressions-en` | f15 | If any keyword argument does not correspond to a formal parameter name, a TypeError exception is raised, unless a formal parameter using the syntax **identifier is present | 80% |
| | |  | f9 | If there are any unfilled slots for which no default value is specified, a TypeError exception is raised. | 50% |
| 18 | Si tu passes explicitement pour un paramètre optionnel, Python place dans la case. | `python-doc-expressions-en` | f8 | First, a list of unfilled slots is created for the formal parameters. If there are N positional arguments, they are placed in the first N slots. Next, for each keyword argument, the identifier is used to determine the c… | 43% |
| | |  | f13 | Otherwise, the argument is placed in the slot, filling it (even if the expression is None, it fills the slot). | 43% |
| 19 | Il n'utilise pas la valeur par défaut, car la case n'est plus vide. | `python-doc-expressions-en` | f9 | If there are any unfilled slots for which no default value is specified, a TypeError exception is raised. | 57% |
| | |  | f13 | Otherwise, the argument is placed in the slot, filling it (even if the expression is None, it fills the slot). | 43% |
| 20 | Pour déclencher la valeur par défaut, il faut vraiment omettre l'argument. | `python-doc-controlflow-en` | f1 | The most useful form is to specify a default value for one or more arguments. This creates a function that can be called with fewer arguments than it is defined to allow. | 29% |
| | |  | f6 | This also includes non-optional arguments (e.g. parrot(voltage=1000) is valid too). | 29% |
| 21 | Il l'évalue une seule fois, de gauche à droite, lorsqu'il exécute l'instruction . | `python-doc-compound-stmts-en` | f10 | Default parameter values are evaluated from left to right when the function definition is executed. This means that the expression is evaluated once, when the function is defined, and that the same “pre-computed” value … | 50% |
| | |  | f2 | If a parameter has a default value, all following parameters up until the “*” must also have a default value — this is a syntactic restriction that is not expressed by the grammar. | 0% |
| 22 | Cette évaluation se fait dans la portée où la fonction est définie. | `python-doc-controlflow-en` | f11 | The default values are evaluated at the point of function definition in the defining scope | 60% |
| | |  | f1 | The most useful form is to specify a default value for one or more arguments. This creates a function that can be called with fewer arguments than it is defined to allow. | 20% |
| 23 | La valeur obtenue reste ensuite stockée sur la fonction et réutilisée à chaque appel. | `python-doc-compound-stmts-en` | f2 | If a parameter has a default value, all following parameters up until the “*” must also have a default value — this is a syntactic restriction that is not expressed by the grammar. | 11% |
| | |  | f10 | Default parameter values are evaluated from left to right when the function definition is executed. This means that the expression is evaluated once, when the function is defined, and that the same “pre-computed” value … | 11% |
| 24 | Modifier cette variable plus tard ne change pas la valeur par défaut de la fonction. | `python-doc-controlflow-en` | f1 | The most useful form is to specify a default value for one or more arguments. This creates a function that can be called with fewer arguments than it is defined to allow. | 43% |
| | |  | f11 | The default values are evaluated at the point of function definition in the defining scope | 43% |
| 25 | Ce mécanisme a aussi un effet particulier pour les objets modifiables, comme une liste ou un dictionnaire. | `python-doc-controlflow-en` | f12 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 22% |
| | |  | f6 | This also includes non-optional arguments (e.g. parrot(voltage=1000) is valid too). | 11% |

## Termes en gras absents du glossaire

- argument positionnel

## Sorties de commande sans date de relevé

- aucune
