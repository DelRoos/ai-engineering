# Tableau des faits — docstrings

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elle est une chaîne de texte placée tout au début d'une fonction pour décrire son usage. | `pep-0257` | f1 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 44% |
| | |  | f10 | The docstring for a function or method should summarize its behavior and document its arguments, return value(s), side effects, exceptions raised, and restrictions on when it can be called (all if applicable). | 22% |
| 2 | Si cette instruction est une simple chaîne de caractères isolée, Python la reconnaît comme sa docstring. | `python-doc-glossary` | f2 | While ignored when the suite is executed, it is recognized by the compiler and put into the __doc__ attribute of the enclosing class, function or module. | 33% |
| 3 | Il la range directement dans un attribut spécial de la fonction nommé . | `python-doc-glossary` | f2 | While ignored when the suite is executed, it is recognized by the compiler and put into the __doc__ attribute of the enclosing class, function or module. | 17% |
| 4 | La convention officielle **PEP 257** recommande d'entourer toute docstring avec trois guillemets doubles ( ). | `pep-0257` | f3 | For consistency, always use """triple double quotes""" around docstrings. Use r"""raw triple double quotes""" if you use any backslashes in your docstrings. | 45% |
| | |  | f14 | Triple quotes are used even though the string fits on one line. This makes it easy to later expand it. | 36% |
| 5 | Ainsi, il devient facile d'ajouter d'autres lignes plus tard sans changer de délimiteurs. | `pep-0257` | f1 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 11% |
| | |  | f4 | There are two forms of docstrings: one-liners and multi-line docstrings. | 11% |
| 6 | Si ta docstring contient des antislashs ( ), écris devant le texte. | `pep-0257` | f3 | For consistency, always use """triple double quotes""" around docstrings. Use r"""raw triple double quotes""" if you use any backslashes in your docstrings. | 50% |
| | |  | f1 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 17% |
| 7 | Comme Python la garde dans , la fonction intégrée peut la lire et afficher une page d'aide propre. | `python-doc-functions` | f13 | If the argument is any other kind of object, a help page on the object is generated. | 36% |
| 8 | ### Docstring sur une ligne ou sur plusieurs lignes La norme PEP 257 distingue deux formes de docstrings selon la complexité de la fonction. | `pep-0257` | f4 | There are two forms of docstrings: one-liners and multi-line docstrings. | 43% |
| | |  | f9 | Multi-line docstrings consist of a summary line just like a one-line docstring, followed by a blank line, followed by a more elaborate description. | 36% |
| 9 | Pour une fonction courte et évidente, une docstring sur une seule ligne suffit. | `pep-0257` | f15 | The one-line docstring should NOT be a “signature” reiterating the function/method parameters (which can be obtained by introspection). | 43% |
| | |  | f1 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 29% |
| 10 | Les guillemets ouvrants et fermants restent sur la même ligne, sans ligne vide avant ni après. | `pep-0257` | f5 | The closing quotes are on the same line as the opening quotes. This looks better for one-liners. | 89% |
| | |  | f6 | There’s no blank line either before or after the docstring. | 44% |
| 11 | La phrase commence par une majuscule et se termine par un point. | `python-doc-controlflow-en` | f8 | The first line should always be a short, concise summary of the object’s purpose. For brevity, it should not explicitly state the object’s name or type, since these are available by other means (except if the name happe… | 60% |
| | |  | f12 | The Python parser strips indentation from multi-line string literals when they serve as module, class, or function docstrings. | 0% |
| 12 | Elle emploie l'impératif pour donner un ordre court, comme « Calcule le total » plutôt que « Cette fonction calcule le total ». | `pep-0257` | f7 | The docstring is a phrase ending in a period. It prescribes the function or method’s effect as a command (“Do this”, “Return that”), not as a description; e.g. don’t write “Returns the pathname …”. | 30% |
| | |  | f1 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 20% |
| 13 | Elle ne répète ni le nom de la fonction ni ses paramètres, car les outils les connaissent déjà. | `python-doc-controlflow-en` | f8 | The first line should always be a short, concise summary of the object’s purpose. For brevity, it should not explicitly state the object’s name or type, since these are available by other means (except if the name happe… | 12% |
| | |  | f12 | The Python parser strips indentation from multi-line string literals when they serve as module, class, or function docstrings. | 12% |
| 14 | Elle ne répète ni le nom de la fonction ni ses paramètres, car les outils les connaissent déjà. | `pep-0257` | f15 | The one-line docstring should NOT be a “signature” reiterating the function/method parameters (which can be obtained by introspection). | 25% |
| | |  | f1 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 12% |
| 15 | Pour une fonction plus riche, on utilise une docstring sur plusieurs lignes. | `pep-0257` | f9 | Multi-line docstrings consist of a summary line just like a one-line docstring, followed by a blank line, followed by a more elaborate description. | 50% |
| | |  | f1 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 33% |
| 16 | Elle est suivie d'une ligne vide pour la séparer visuellement du reste. | `pep-0257` | f9 | Multi-line docstrings consist of a summary line just like a one-line docstring, followed by a blank line, followed by a more elaborate description. | 57% |
| | |  | f5 | The closing quotes are on the same line as the opening quotes. This looks better for one-liners. | 29% |
| 17 | Après cette ligne vide, tu détailles ce qui s'applique à ta fonction : - Arguments : le rôle de chaque paramètre, son unité (FCFA, grammes, pourcentage) et s'il est optionnel. | `pep-0257` | f5 | The closing quotes are on the same line as the opening quotes. This looks better for one-liners. | 19% |
| | |  | f6 | There’s no blank line either before or after the docstring. | 19% |
| 18 | On termine toujours une docstring sur plusieurs lignes en plaçant les trois guillemets fermants seuls sur leur propre ligne. | `pep-0257` | f11 | Unless the entire docstring fits on a line, place the closing quotes on a line by themselves. | 54% |
| | |  | f3 | For consistency, always use """triple double quotes""" around docstrings. Use r"""raw triple double quotes""" if you use any backslashes in your docstrings. | 31% |
| 19 | Python supprime automatiquement l'indentation uniforme des lignes suivantes lorsqu'il lit la docstring. | `python-doc-controlflow-en` | f12 | The Python parser strips indentation from multi-line string literals when they serve as module, class, or function docstrings. | 50% |
| | |  | f8 | The first line should always be a short, concise summary of the object’s purpose. For brevity, it should not explicitly state the object’s name or type, since these are available by other means (except if the name happe… | 0% |
| 20 | Tu peux en placer une en haut d'un fichier pour documenter un module. | `pep-0257` | f1 | A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object. | 29% |
| | |  | f3 | For consistency, always use """triple double quotes""" around docstrings. Use r"""raw triple double quotes""" if you use any backslashes in your docstrings. | 0% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
