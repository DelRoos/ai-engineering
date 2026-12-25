# Tableau des faits — decorateurs

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elle la transforme en renvoyant une nouvelle fonction. | `python-doc-glossary-en` | f1 | A function returning another function, usually applied as a function transformation using the @wrapper syntax. Common examples for decorators are @classmethod and @staticmethod. | 25% |
| | |  | f2 | The decorator syntax is merely syntactic sugar, the following two function definitions are semantically equivalent: | 0% |
| 2 | C'est une écriture courte pour quelque chose que Python sait déjà faire autrement. | `python-doc-glossary-en` | f1 | A function returning another function, usually applied as a function transformation using the @wrapper syntax. Common examples for decorators are @classmethod and @staticmethod. | 0% |
| | |  | f2 | The decorator syntax is merely syntactic sugar, the following two function definitions are semantically equivalent: | 0% |
| 3 | Ensuite, il évalue le décorateur et lui passe cet objet fonction comme unique argument. | `python-doc-compound-stmts-en` | f3 | A function definition may be wrapped by one or more decorator expressions. Decorator expressions are evaluated when the function is defined, in the scope that contains the function definition. The result must be a calla… | 36% |
| | |  | f4 | Multiple decorators are applied in nested fashion. For example, the following code @f1(arg) @f2 def func(): pass is roughly equivalent to def func(): pass func = f1(arg)(f2(func)) except that the original function is no… | 9% |
| 4 | Enfin, Python attache le nom à ce à la place de l'objet d'origine. | `python-doc-compound-stmts-en` | f3 | A function definition may be wrapped by one or more decorator expressions. Decorator expressions are evaluated when the function is defined, in the scope that contains the function definition. The result must be a calla… | 43% |
| | |  | f4 | Multiple decorators are applied in nested fashion. For example, the following code @f1(arg) @f2 def func(): pass is roughly equivalent to def func(): pass func = f1(arg)(f2(func)) except that the original function is no… | 14% |
| 5 | Écrire au-dessus de revient donc au même que d'écrire juste après . | `python-doc-glossary-en` | f2 | The decorator syntax is merely syntactic sugar, the following two function definitions are semantically equivalent: | 25% |
| | |  | f1 | A function returning another function, usually applied as a function transformation using the @wrapper syntax. Common examples for decorators are @classmethod and @staticmethod. | 0% |
| 6 | Dans ce cas, Python les applique de manière imbriquée, *de bas en haut*. | `python-doc-compound-stmts-en` | f4 | Multiple decorators are applied in nested fashion. For example, the following code @f1(arg) @f2 def func(): pass is roughly equivalent to def func(): pass func = f1(arg)(f2(func)) except that the original function is no… | 57% |
| | |  | f3 | A function definition may be wrapped by one or more decorator expressions. Decorator expressions are evaluated when the function is defined, in the scope that contains the function definition. The result must be a calla… | 0% |
| 7 | Il commence toujours par le décorateur le plus proche de . | `python-doc-compound-stmts-en` | f3 | A function definition may be wrapped by one or more decorator expressions. Decorator expressions are evaluated when the function is defined, in the scope that contains the function definition. The result must be a calla… | 25% |
| | |  | f4 | Multiple decorators are applied in nested fashion. For example, the following code @f1(arg) @f2 def func(): pass is roughly equivalent to def func(): pass func = f1(arg)(f2(func)) except that the original function is no… | 0% |
| 8 | Par exemple, placé au-dessus de et de équivaut à . | `python-doc-compound-stmts-en` | f4 | Multiple decorators are applied in nested fashion. For example, the following code @f1(arg) @f2 def func(): pass is roughly equivalent to def func(): pass func = f1(arg)(f2(func)) except that the original function is no… | 50% |
| | |  | f3 | A function definition may be wrapped by one or more decorator expressions. Decorator expressions are evaluated when the function is defined, in the scope that contains the function definition. The result must be a calla… | 0% |
| 9 | Si tu inspectes , Python affiche au lieu de . | `python-doc-functools-en` | f5 | This is a convenience function for invoking update_wrapper() as a function decorator when defining a wrapper function. | 0% |
| | |  | f6 | Without the use of this decorator factory, the name of the example function would have been 'wrapper', and the docstring of the original example() would have been lost. | 0% |
| 10 | La chaîne de documentation ( ) de la fonction d'origine est aussi perdue. | `python-doc-functools-en` | f6 | Without the use of this decorator factory, the name of the example function would have been 'wrapper', and the docstring of the original example() would have been lost. | 50% |
| | |  | f5 | This is a convenience function for invoking update_wrapper() as a function decorator when defining a wrapper function. | 17% |
| 11 | La bibliothèque standard propose une solution simple dans le module : l'outil . | `python-doc-functools-en` | f5 | This is a convenience function for invoking update_wrapper() as a function decorator when defining a wrapper function. | 0% |
| | |  | f6 | Without the use of this decorator factory, the name of the example function would have been 'wrapper', and the docstring of the original example() would have been lost. | 0% |
| 12 | Placé juste au-dessus de , il recopie le nom et la documentation d'origine sur l'enveloppe. | `python-doc-functools-en` | f6 | Without the use of this decorator factory, the name of the example function would have been 'wrapper', and the docstring of the original example() would have been lost. | 25% |
| | |  | f5 | This is a convenience function for invoking update_wrapper() as a function decorator when defining a wrapper function. | 0% |
| 13 | Avec , redevient et son texte d'aide reste intact. | `python-doc-functools-en` | f5 | This is a convenience function for invoking update_wrapper() as a function decorator when defining a wrapper function. | 0% |
| | |  | f6 | Without the use of this decorator factory, the name of the example function would have been 'wrapper', and the docstring of the original example() would have been lost. | 0% |
| 14 | Sans , afficherait et afficherait . | `python-doc-functools-en` | f5 | This is a convenience function for invoking update_wrapper() as a function decorator when defining a wrapper function. | 0% |
| | |  | f6 | Without the use of this decorator factory, the name of the example function would have been 'wrapper', and the docstring of the original example() would have been lost. | 0% |

## Termes en gras absents du glossaire

- décorateur
- wrapper
- sucre syntaxique

## Sorties de commande sans date de relevé

- aucune
