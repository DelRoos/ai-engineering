# Tableau des faits — args-kwargs

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Quand tu appelles la fonction, Python rassemble tous les arguments positionnels en surplus dans un seul **tuple**. | `python-doc-controlflow-en` | f1 | Finally, the least frequently used option is to specify that a function can be called with an arbitrary number of arguments. These arguments will be wrapped up in a tuple (see Tuples and Sequences). Before the variable … | 36% |
| | |  | f4 | When a final formal parameter of the form **name is present, it receives a dictionary (see Mapping types — dict, frozendict) containing all keyword arguments except for those corresponding to a formal parameter. This ma… | 27% |
| 2 | Si l'appelant ne passe aucun argument supplémentaire, ce tuple est simplement vide, soit . | `python-doc-compound-stmts-en` | f2 | If the form “*identifier” is present, it is initialized to a tuple receiving any excess positional parameters, defaulting to the empty tuple. | 56% |
| 3 | Tu peux placer zéro, un ou plusieurs paramètres normaux avant . | `python-doc-controlflow-en` | f1 | Finally, the least frequently used option is to specify that a function can be called with an arbitrary number of arguments. These arguments will be wrapped up in a tuple (see Tuples and Sequences). Before the variable … | 57% |
| | |  | f3 | Any formal parameters which occur after the *args parameter are ‘keyword-only’ arguments, meaning that they can only be used as keywords rather than positional arguments. | 0% |
| 4 | Ensuite, aspire tout le reste des arguments positionnels dans son tuple. | `python-doc-controlflow-fr` | f14 | Normalement, ces arguments variadiques sont les derniers paramètres, parce qu'ils agrègent toutes les valeurs suivantes. | 14% |
| 5 | Un paramètre placé après lui ne peut donc être rempli que par son nom. | `python-doc-controlflow-en` | f3 | Any formal parameters which occur after the *args parameter are ‘keyword-only’ arguments, meaning that they can only be used as keywords rather than positional arguments. | 67% |
| | |  | f1 | Finally, the least frequently used option is to specify that a function can be called with an arbitrary number of arguments. These arguments will be wrapped up in a tuple (see Tuples and Sequences). Before the variable … | 22% |
| 6 | Python les rassemble alors dans un nouveau dictionnaire. | `python-doc-controlflow-en` | f4 | When a final formal parameter of the form **name is present, it receives a dictionary (see Mapping types — dict, frozendict) containing all keyword arguments except for those corresponding to a formal parameter. This ma… | 20% |
| | |  | f6 | Note that the order in which the keyword arguments are printed is guaranteed to match the order in which they were provided in the function call. | 20% |
| 7 | Chaque nom d'argument devient une clé texte, et chaque valeur devient la valeur associée dans ce dictionnaire. | `python-doc-expressions-en` | f11 | When **expression is used, each key in this mapping must be a string. | 33% |
| | |  | f5 | in this case, that formal parameter receives a dictionary containing the excess keyword arguments (using the keywords as keys and the argument values as corresponding values), or a (new) empty dictionary if there were n… | 11% |
| 8 | S'il n'y a aucun argument nommé supplémentaire, reçoit un nouveau dictionnaire vide . | `python-doc-expressions-en` | f5 | in this case, that formal parameter receives a dictionary containing the excess keyword arguments (using the keywords as keys and the argument values as corresponding values), or a (new) empty dictionary if there were n… | 100% |
| | |  | f12 | If a parameter matching a key has already been given a value (by an explicit keyword argument, or from another unpacking), a TypeError exception is raised. | 20% |
| 9 | Elles restent rangées dans l'ordre exact où l'appelant les a écrites. | `python-doc-controlflow-en` | f6 | Note that the order in which the keyword arguments are printed is guaranteed to match the order in which they were provided in the function call. | 17% |
| | |  | f1 | Finally, the least frequently used option is to specify that a function can be called with an arbitrary number of arguments. These arguments will be wrapped up in a tuple (see Tuples and Sequences). Before the variable … | 0% |
| 10 | Leur ordre dans est alors strict : les paramètres normaux d'abord, puis , et toujours en dernier. | `python-doc-controlflow-en` | f1 | Finally, the least frequently used option is to specify that a function can be called with an arbitrary number of arguments. These arguments will be wrapped up in a tuple (see Tuples and Sequences). Before the variable … | 20% |
| | |  | f4 | When a final formal parameter of the form **name is present, it receives a dictionary (see Mapping types — dict, frozendict) containing all keyword arguments except for those corresponding to a formal parameter. This ma… | 10% |
| 11 | Pour ouvrir la liste, place devant la variable lors de l'appel. | `python-doc-controlflow-en` | f7 | If they are not available separately, write the function call with the *-operator to unpack the arguments out of a list or tuple: | 43% |
| | |  | f6 | Note that the order in which the keyword arguments are printed is guaranteed to match the order in which they were provided in the function call. | 29% |
| 12 | Python passe alors chaque élément comme un argument positionnel distinct. | `python-doc-controlflow-en` | f7 | If they are not available separately, write the function call with the *-operator to unpack the arguments out of a list or tuple: | 11% |
| | |  | f8 | In the same fashion, dictionaries can deliver keyword arguments with the **-operator: | 11% |
| 13 | Ce mécanisme fonctionne avec toute collection **itérable** (liste, tuple, ensemble ou ). | `python-doc-expressions-en` | f9 | If the syntax *expression appears in the function call, expression must evaluate to an iterable. Elements from these iterables are treated as if they were additional positional arguments. | 12% |
| | |  | f5 | in this case, that formal parameter receives a dictionary containing the excess keyword arguments (using the keywords as keys and the argument values as corresponding values), or a (new) empty dictionary if there were n… | 0% |
| 14 | Place devant ce dictionnaire dans l'appel. | `python-doc-controlflow-en` | f6 | Note that the order in which the keyword arguments are printed is guaranteed to match the order in which they were provided in the function call. | 50% |
| | |  | f8 | In the same fashion, dictionaries can deliver keyword arguments with the **-operator: | 50% |
| 15 | Python déballe chaque paire clé-valeur comme un argument nommé. | `python-doc-controlflow-en` | f8 | In the same fashion, dictionaries can deliver keyword arguments with the **-operator: | 33% |
| | |  | f7 | If they are not available separately, write the function call with the *-operator to unpack the arguments out of a list or tuple: | 22% |
| 16 | Chaque clé du dictionnaire doit impérativement être une chaîne de caractères ( ). | `python-doc-expressions-en` | f11 | When **expression is used, each key in this mapping must be a string. | 88% |
| | |  | f5 | in this case, that formal parameter receives a dictionary containing the excess keyword arguments (using the keywords as keys and the argument values as corresponding values), or a (new) empty dictionary if there were n… | 12% |
| 17 | Depuis Python 3.5, tu peux même utiliser plusieurs et plusieurs dans un même appel. | `python-doc-expressions-en` | f10 | Function calls accept any number of * and ** unpackings, positional arguments may follow iterable unpackings (*), and keyword arguments may follow dictionary unpackings (**). | 57% |
| | |  | f12 | If a parameter matching a key has already been given a value (by an explicit keyword argument, or from another unpacking), a TypeError exception is raised. | 14% |
| 18 | Tu peux aussi placer des arguments positionnels après , ou des arguments nommés après . | `python-doc-expressions-en` | f10 | Function calls accept any number of * and ** unpackings, positional arguments may follow iterable unpackings (*), and keyword arguments may follow dictionary unpackings (**). | 71% |
| | |  | f9 | If the syntax *expression appears in the function call, expression must evaluate to an iterable. Elements from these iterables are treated as if they were additional positional arguments. | 29% |
| 19 | ### Deux subtilités à connaître Premier point : si un paramètre s'appelle , tu ne peux pas écrire lors de l'appel. | `python-doc-expressions-en` | f9 | If the syntax *expression appears in the function call, expression must evaluate to an iterable. Elements from these iterables are treated as if they were additional positional arguments. | 9% |
| | |  | f11 | When **expression is used, each key in this mapping must be a string. | 9% |
| 20 | Python ne reconnaît pas ni comme des noms de paramètres normaux. | `python-doc-expressions-en` | f13 | Formal parameters using the syntax *identifier or **identifier cannot be used as positional argument slots or as keyword argument names. | 50% |
| | |  | f9 | If the syntax *expression appears in the function call, expression must evaluate to an iterable. Elements from these iterables are treated as if they were additional positional arguments. | 17% |
| 21 | Deuxième point : avec plusieurs déballages , aucune clé ne doit apparaître deux fois. | `python-doc-expressions-en` | f10 | Function calls accept any number of * and ** unpackings, positional arguments may follow iterable unpackings (*), and keyword arguments may follow dictionary unpackings (**). | 20% |
| | |  | f11 | When **expression is used, each key in this mapping must be a string. | 20% |
| 22 | Un paramètre ne peut pas non plus recevoir une valeur explicite et une valeur déballée en même temps. | `python-doc-expressions-en` | f12 | If a parameter matching a key has already been given a value (by an explicit keyword argument, or from another unpacking), a TypeError exception is raised. | 22% |
| | |  | f5 | in this case, that formal parameter receives a dictionary containing the excess keyword arguments (using the keywords as keys and the argument values as corresponding values), or a (new) empty dictionary if there were n… | 0% |
| 23 | **Cause :** Une clé du dictionnaire déballé par correspond à un paramètre déjà rempli. | `python-doc-expressions-en` | f12 | If a parameter matching a key has already been given a value (by an explicit keyword argument, or from another unpacking), a TypeError exception is raised. | 62% |
| | |  | f11 | When **expression is used, each key in this mapping must be a string. | 25% |
| 24 | Ou bien le dictionnaire contient une clé qui n'est pas de type (par exemple un entier). | `python-doc-expressions-en` | f11 | When **expression is used, each key in this mapping must be a string. | 25% |
| | |  | f5 | in this case, that formal parameter receives a dictionary containing the excess keyword arguments (using the keywords as keys and the argument values as corresponding values), or a (new) empty dictionary if there were n… | 12% |
| 25 | Dans , doit toujours fermer la liste des paramètres. | `python-doc-controlflow-en` | f1 | Finally, the least frequently used option is to specify that a function can be called with an arbitrary number of arguments. These arguments will be wrapped up in a tuple (see Tuples and Sequences). Before the variable … | 20% |
| | |  | f4 | When a final formal parameter of the form **name is present, it receives a dictionary (see Mapping types — dict, frozendict) containing all keyword arguments except for those corresponding to a formal parameter. This ma… | 20% |

## Termes en gras absents du glossaire

- kwargs`

## Sorties de commande sans date de relevé

- aucune
