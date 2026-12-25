# Tableau des faits — parametres-speciaux

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Trois zones dans une signature Par défaut, en Python, un appelant passe chaque argument par position ou en écrivant son nom. | `python-doc-controlflow-en` | f1 | By default, arguments may be passed to a Python function either by position or explicitly by keyword. | 33% |
| | |  | f2 | where / and * are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. | 17% |
| 2 | Deux symboles facultatifs, et , fixent des règles directement dans la ligne . | `python-doc-controlflow-en` | f2 | where / and * are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. | 29% |
| | |  | f1 | By default, arguments may be passed to a Python function either by position or explicitly by keyword. | 0% |
| 3 | Ces deux marqueurs découpent les paramètres en trois zones fixes, toujours dans le même ordre : Voici comment lire cette signature de gauche à droite : - Avant : ce sont des **paramètres seulement positionnels** (*posit… | `python-doc-controlflow-en` | f3 | If positional-only, the parameters’ order matters, and the parameters cannot be passed by keyword. Positional-only parameters are placed before a / (forward-slash). | 32% |
| | |  | f11 | In other words, the names of positional-only parameters can be used in **kwds without ambiguity. | 27% |
| 4 | L'appelant les passe dans l'ordre, sans écrire leur nom. | `python-doc-controlflow-en` | f1 | By default, arguments may be passed to a Python function either by position or explicitly by keyword. | 17% |
| | |  | f3 | If positional-only, the parameters’ order matters, and the parameters cannot be passed by keyword. Positional-only parameters are placed before a / (forward-slash). | 17% |
| 5 | L'appelant choisit librement comment les fournir. | `python-doc-controlflow-en` | f2 | where / and * are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. | 20% |
| | |  | f13 | Use keyword-only when names have meaning and the function definition is more understandable by being explicit with names or you want to prevent users relying on the position of the argument being passed. | 20% |
| 6 | L'appelant doit écrire . | `python-doc-controlflow-en` | f13 | Use keyword-only when names have meaning and the function definition is more understandable by being explicit with names or you want to prevent users relying on the position of the argument being passed. | 33% |
| | |  | f1 | By default, arguments may be passed to a Python function either by position or explicitly by keyword. | 0% |
| 7 | Une fonction peut contenir uniquement , uniquement , les deux, ou aucun des deux. | `python-doc-controlflow-en` | f2 | where / and * are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. | 50% |
| | |  | f4 | If there is no / in the function definition, there are no positional-only parameters. Parameters following the / may be positional-or-keyword or keyword-only. | 33% |
| 8 | Il se met juste avant le premier paramètre concerné. | `python-doc-controlflow-en` | f5 | To mark parameters as keyword-only, indicating the parameters must be passed by keyword argument, place an * in the arguments list just before the first keyword-only parameter. | 67% |
| | |  | f9 | TypeError: pos_only_arg() got some positional-only arguments passed as keyword arguments: 'arg' | 33% |
| 9 | Ce agit comme une barrière : il interdit de passer les paramètres suivants par position. | `pep-3102` | f8 | Keyword-only arguments are not required to have a default value. Since Python requires that all arguments be bound to a value, and since the only way to bind a value to a keyword-only argument is via keyword, such argum… | 12% |
| | |  | f7 | As a convenient shortcut, we can simply omit the ‘ignore’ name, meaning ‘don’t allow any positional arguments beyond this point’. | 0% |
| 10 | Par exemple, t'oblige à nommer et . | `python-doc-functions-en` | f16 | sorted(iterable, /, *, key=None, reverse=False) | 0% |
| | |  | f17 | Return the length (the number of items) of an object. | 0% |
| 11 | Tout paramètre écrit après devient lui aussi automatiquement seulement nommé. | `python-doc-controlflow-en` | f6 | Any formal parameters which occur after the *args parameter are ‘keyword-only’ arguments, meaning that they can only be used as keywords rather than positional arguments. | 60% |
| | |  | f10 | TypeError: kwd_only_arg() takes 0 positional arguments but 1 was given | 30% |
| 12 | Écrire tout seul pose le même mur sans capturer d'arguments supplémentaires. | `pep-3102` | f7 | As a convenient shortcut, we can simply omit the ‘ignore’ name, meaning ‘don’t allow any positional arguments beyond this point’. | 11% |
| | |  | f8 | Keyword-only arguments are not required to have a default value. Since Python requires that all arguments be bound to a value, and since the only way to bind a value to a keyword-only argument is via keyword, such argum… | 0% |
| 13 | S'il n'a pas de valeur par défaut, il devient un paramètre nommé obligatoire. | `pep-3102` | f8 | Keyword-only arguments are not required to have a default value. Since Python requires that all arguments be bound to a value, and since the only way to bind a value to a keyword-only argument is via keyword, such argum… | 25% |
| | |  | f7 | As a convenient shortcut, we can simply omit the ‘ignore’ name, meaning ‘don’t allow any positional arguments beyond this point’. | 0% |
| 14 | L'appelant doit alors le fournir et doit écrire son nom. | `pep-3102` | f7 | As a convenient shortcut, we can simply omit the ‘ignore’ name, meaning ‘don’t allow any positional arguments beyond this point’. | 17% |
| | |  | f8 | Keyword-only arguments are not required to have a default value. Since Python requires that all arguments be bound to a value, and since the only way to bind a value to a keyword-only argument is via keyword, such argum… | 0% |
| 15 | ### Protéger des paramètres avec Pour rendre des paramètres **seulement positionnels**, place le symbole juste après eux dans le . | `python-doc-controlflow-en` | f5 | To mark parameters as keyword-only, indicating the parameters must be passed by keyword argument, place an * in the arguments list just before the first keyword-only parameter. | 30% |
| | |  | f3 | If positional-only, the parameters’ order matters, and the parameters cannot be passed by keyword. Positional-only parameters are placed before a / (forward-slash). | 20% |
| 16 | Tout paramètre à gauche de perd son nom vis-à-vis de l'appelant. | `python-doc-controlflow-en` | f6 | Any formal parameters which occur after the *args parameter are ‘keyword-only’ arguments, meaning that they can only be used as keywords rather than positional arguments. | 29% |
| | |  | f9 | TypeError: pos_only_arg() got some positional-only arguments passed as keyword arguments: 'arg' | 29% |
| 17 | S'il n'y a pas de dans la signature, aucun paramètre n'est seulement positionnel. | `python-doc-controlflow-en` | f4 | If there is no / in the function definition, there are no positional-only parameters. Parameters following the / may be positional-or-keyword or keyword-only. | 75% |
| | |  | f9 | TypeError: pos_only_arg() got some positional-only arguments passed as keyword arguments: 'arg' | 25% |
| 18 | Cette syntaxe existe depuis Python 3.8 grâce à la PEP 570. | `pep-570` | f14 | Python-Version: 3.8 | 57% |
| 19 | Tu la vois souvent dans l'aide de fonctions intégrées comme . | `python-doc-functions-en` | f16 | sorted(iterable, /, *, key=None, reverse=False) | 0% |
| | |  | f17 | Return the length (the number of items) of an object. | 0% |
| 20 | Il y a quatre raisons principales : 1. | `python-doc-controlflow-en` | f1 | By default, arguments may be passed to a Python function either by position or explicitly by keyword. | 0% |
| | |  | f2 | where / and * are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. | 0% |
| 21 | Si personne ne peut écrire , tu peux le renommer en sans casser les anciens appels. | `python-doc-controlflow-en` | f2 | where / and * are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. | 12% |
| | |  | f12 | Use positional-only if you want the name of the parameters to not be available to the user. This is useful when parameter names have no real meaning, if you want to enforce the order of the arguments when the function i… | 12% |
| 22 | L'appelant ne peut pas inverser les paramètres en utilisant leurs noms. | `python-doc-controlflow-en` | f13 | Use keyword-only when names have meaning and the function definition is more understandable by being explicit with names or you want to prevent users relying on the position of the argument being passed. | 43% |
| | |  | f11 | In other words, the names of positional-only parameters can be used in **kwds without ambiguity. | 29% |
| 23 | Tu veux éviter les collisions avec . | `python-doc-controlflow-en` | f12 | Use positional-only if you want the name of the parameters to not be available to the user. This is useful when parameter names have no real meaning, if you want to enforce the order of the arguments when the function i… | 33% |
| | |  | f1 | By default, arguments may be passed to a Python function either by position or explicitly by keyword. | 0% |
| 24 | Python essaie d'associer au premier paramètre et à , puis plante avec . | `python-doc-controlflow-en` | f5 | To mark parameters as keyword-only, indicating the parameters must be passed by keyword argument, place an * in the arguments list just before the first keyword-only parameter. | 29% |
| | |  | f1 | By default, arguments may be passed to a Python function either by position or explicitly by keyword. | 14% |
| 25 | La clé peut alors entrer tranquillement dans . | `python-doc-controlflow-en` | f2 | where / and * are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. | 20% |
| | |  | f1 | By default, arguments may be passed to a Python function either by position or explicitly by keyword. | 0% |
| 26 | ### Combiner les trois zones et choisir la bonne règle Dans une même fonction, tu peux combiner les trois zones. | `python-doc-controlflow-en` | f1 | By default, arguments may be passed to a Python function either by position or explicitly by keyword. | 11% |
| | |  | f2 | where / and * are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. | 11% |
| 27 | Tu places les seulement positionnels avant , les standards au milieu, et les seulement nommés après . | `python-doc-controlflow-en` | f3 | If positional-only, the parameters’ order matters, and the parameters cannot be passed by keyword. Positional-only parameters are placed before a / (forward-slash). | 38% |
| | |  | f4 | If there is no / in the function definition, there are no positional-only parameters. Parameters following the / may be positional-or-keyword or keyword-only. | 25% |
| 28 | Avec et , l'ordre reste fixe : . | `python-doc-compound-stmts-en` | f18 | parameter_list: defparameter ("," defparameter)* "," "/" ["," [parameter_list_no_posonly]] | 33% |
| | |  | f19 | \| "*" ("," defparameter)+ ["," [parameter_star_kwargs]] | 0% |
| 29 | D'abord, on ne met jamais après , car joue déjà le rôle de barrière. | `python-doc-controlflow-en` | f6 | Any formal parameters which occur after the *args parameter are ‘keyword-only’ arguments, meaning that they can only be used as keywords rather than positional arguments. | 11% |
| | |  | f10 | TypeError: kwd_only_arg() takes 0 positional arguments but 1 was given | 11% |
| 30 | Ensuite, doit être suivi d'au moins un paramètre, et précédé d'au moins un paramètre. | `python-doc-compound-stmts-en` | f18 | parameter_list: defparameter ("," defparameter)* "," "/" ["," [parameter_list_no_posonly]] | 88% |
| | |  | f19 | \| "*" ("," defparameter)+ ["," [parameter_star_kwargs]] | 12% |
| 31 | Voici une règle simple pour choisir entre , standard et quand tu conçois une fonction : - Place un paramètre avant si son rôle est évident par sa position. | `python-doc-controlflow-en` | f5 | To mark parameters as keyword-only, indicating the parameters must be passed by keyword argument, place an * in the arguments list just before the first keyword-only parameter. | 20% |
| | |  | f13 | Use keyword-only when names have meaning and the function definition is more understandable by being explicit with names or you want to prevent users relying on the position of the argument being passed. | 20% |
| 32 | Symptôme : Python lève en indiquant qu'un paramètre seulement positionnel a été passé comme argument nommé. | `python-doc-controlflow-en` | f2 | where / and * are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. | 31% |
| | |  | f5 | To mark parameters as keyword-only, indicating the parameters must be passed by keyword argument, place an * in the arguments list just before the first keyword-only parameter. | 31% |
| 33 | Symptôme : Python lève en disant que la fonction attend moins d'arguments positionnels que tu n'en as donnés. | `python-doc-controlflow-en` | f1 | By default, arguments may be passed to a Python function either by position or explicitly by keyword. | 18% |
| | |  | f2 | where / and * are optional. If used, these symbols indicate the kind of parameter by how the arguments may be passed to the function: positional-only, positional-or-keyword, and keyword-only. | 9% |

## Termes en gras absents du glossaire

- paramètres seulement positionnels
- paramètres seulement nommés
- seulement nommés
- seulement positionnels
- seulement positionnel
- seulement nommé

## Sorties de commande sans date de relevé

- aucune
