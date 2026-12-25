# Tableau des faits — defaut-modifiable

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python évalue les valeurs par défaut au moment du , et non à chaque appel. | `python-doc-controlflow-en` | f1 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 25% |
| | |  | f7 | If you don’t want the default to be shared between subsequent calls, you can write the function like this instead: def f(a, L=None): if L is None: L = [] L.append(a) return L | 0% |
| 2 | ### Pourquoi la liste est partagée entre les appels Beaucoup de programmeurs pensent que Python fabrique une liste neuve à chaque appel. | `python-doc-faq-en` | f6 | Instead, use None as the default value and inside the function, check if the parameter is None and create a new list/dictionary/whatever if it is. | 23% |
| | |  | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 15% |
| 3 | En réalité, il ne le fait pas. | `python-doc-faq-en` | f2 | It is often expected that a function call creates new objects for default values. This is not what happens. Default values are created exactly once, when the function is defined. | 0% |
| | |  | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 0% |
| 4 | Quand il exécute la ligne , Python crée l'objet par défaut une seule fois. | `python-doc-compound-stmts-en` | f5 | This is especially important to understand when a default parameter value is a mutable object, such as a list or a dictionary: if the function modifies the object (e.g. by appending an item to a list), the default param… | 22% |
| 5 | Chaque appel qui omet le deuxième argument reçoit une référence vers ce même objet. | `python-doc-faq-en` | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 30% |
| | |  | f2 | It is often expected that a function call creates new objects for default values. This is not what happens. Default values are created exactly once, when the function is defined. | 10% |
| 6 | Si la fonction appelle , elle modifie cet objet unique. | `python-doc-compound-stmts-en` | f5 | This is especially important to understand when a default parameter value is a mutable object, such as a list or a dictionary: if the function modifies the object (e.g. by appending an item to a list), the default param… | 33% |
| 7 | Il réutilise cette liste qui contient déjà les anciens éléments. | `python-doc-faq-en` | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 33% |
| | |  | f2 | It is often expected that a function call creates new objects for default values. This is not what happens. Default values are created exactly once, when the function is defined. | 0% |
| 8 | Il crée une liste vide et l'attache au paramètre . | `python-doc-compound-stmts-en` | f5 | This is especially important to understand when a default parameter value is a mutable object, such as a list or a dictionary: if the function modifies the object (e.g. by appending an item to a list), the default param… | 20% |
| 9 | Python pointe vers la même liste, qui contient déjà . | `python-doc-faq-en` | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 57% |
| | |  | f2 | It is often expected that a function call creates new objects for default values. This is not what happens. Default values are created exactly once, when the function is defined. | 0% |
| 10 | ### Modifiable contre immuable Ce piège touche uniquement tout objet **modifiable** (*mutable*), dont le contenu change en place. | `python-doc-faq-en` | f4 | By definition, immutable objects such as numbers, strings, tuples, and None, are safe from change. Changes to mutable objects such as dictionaries, lists, and class instances can lead to confusion. | 31% |
| | |  | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 8% |
| 11 | Les listes ( ) et les dictionnaires ( ) en font partie. | `python-doc-faq-en` | f4 | By definition, immutable objects such as numbers, strings, tuples, and None, are safe from change. Changes to mutable objects such as dictionaries, lists, and class instances can lead to confusion. | 50% |
| | |  | f2 | It is often expected that a function call creates new objects for default values. This is not what happens. Default values are created exactly once, when the function is defined. | 0% |
| 12 | Si tu modifies l'objet par défaut, tous les appels suivants verront ce changement. | `python-doc-compound-stmts-en` | f5 | This is especially important to understand when a default parameter value is a mutable object, such as a list or a dictionary: if the function modifies the object (e.g. by appending an item to a list), the default param… | 62% |
| 13 | À l'inverse, un objet **immuable** (*immutable*) comme un entier, une chaîne, un tuple ou est protégé. | `python-doc-faq-en` | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 22% |
| | |  | f6 | Instead, use None as the default value and inside the function, check if the parameter is None and create a new list/dictionary/whatever if it is. | 22% |
| 14 | Tu ne peux pas modifier son contenu en place. | `python-doc-faq-en` | f4 | By definition, immutable objects such as numbers, strings, tuples, and None, are safe from change. Changes to mutable objects such as dictionaries, lists, and class instances can lead to confusion. | 25% |
| | |  | f2 | It is often expected that a function call creates new objects for default values. This is not what happens. Default values are created exactly once, when the function is defined. | 0% |
| 15 | Tous les objets modifiables ( , , , ou instances de classes) demandent le patron avec . | `python-doc-faq-en` | f4 | By definition, immutable objects such as numbers, strings, tuples, and None, are safe from change. Changes to mutable objects such as dictionaries, lists, and class instances can lead to confusion. | 57% |
| | |  | f2 | It is often expected that a function call creates new objects for default values. This is not what happens. Default values are created exactly once, when the function is defined. | 14% |
| 16 | Python propose pour cela un patron standard dans sa documentation officielle. | `python-doc-controlflow-en` | f1 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 0% |
| | |  | f7 | If you don’t want the default to be shared between subsequent calls, you can write the function like this instead: def f(a, L=None): if L is None: L = [] L.append(a) return L | 0% |
| 17 | ### La solution officielle : comme valeur sentinelle La bonne pratique consiste à mettre comme valeur par défaut. | `python-doc-faq-en` | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 30% |
| | |  | f6 | Instead, use None as the default value and inside the function, check if the parameter is None and create a new list/dictionary/whatever if it is. | 30% |
| 18 | L'objet est toujours sûr comme valeur par défaut. | `python-doc-faq-en` | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 67% |
| | |  | f6 | Instead, use None as the default value and inside the function, check if the parameter is None and create a new list/dictionary/whatever if it is. | 50% |
| 19 | Au début de la fonction, tu testes donc . | `python-doc-controlflow-en` | f1 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 25% |
| | |  | f7 | If you don’t want the default to be shared between subsequent calls, you can write the function like this instead: def f(a, L=None): if L is None: L = [] L.append(a) return L | 25% |
| 20 | Si le test est vrai, tu crées une nouvelle liste vide . | `python-doc-controlflow-en` | f7 | If you don’t want the default to be shared between subsequent calls, you can write the function like this instead: def f(a, L=None): if L is None: L = [] L.append(a) return L | 50% |
| | |  | f1 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 0% |
| 21 | C'est la preuve que la liste a été créée une seule fois lors du . | `python-doc-controlflow-en` | f1 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 25% |
| | |  | f7 | If you don’t want the default to be shared between subsequent calls, you can write the function like this instead: def f(a, L=None): if L is None: L = [] L.append(a) return L | 12% |
| 22 | Ce patron fonctionne aussi bien pour les nouveaux appels que pour les appels avec une collection déjà prête. | `python-doc-controlflow-en` | f1 | Important warning: The default value is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. | 0% |
| | |  | f7 | If you don’t want the default to be shared between subsequent calls, you can write the function like this instead: def f(a, L=None): if L is None: L = [] L.append(a) return L | 0% |
| 23 | La documentation explique que cela vient directement de l'évaluation au . | `python-doc-faq-en` | f2 | It is often expected that a function call creates new objects for default values. This is not what happens. Default values are created exactly once, when the function is defined. | 0% |
| | |  | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 0% |
| 24 | Ce comportement peut même servir volontairement. | `python-doc-faq-en` | f8 | This feature can be useful. When you have a function that’s time-consuming to compute, a common technique is to cache the parameters and the resulting value of each call to the function, and return the cached value if t… | 40% |
| | |  | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 20% |
| 25 | Pour une fonction lente, certains développeurs placent un dictionnaire privé par défaut pour garder les résultats déjà calculés. | `python-doc-faq-en` | f8 | This feature can be useful. When you have a function that’s time-consuming to compute, a common technique is to cache the parameters and the resulting value of each call to the function, and return the cached value if t… | 33% |
| | |  | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 25% |
| 26 | Si les mêmes arguments reviennent plus tard, la fonction renvoie la réponse enregistrée sans tout recalculer. | `python-doc-faq-en` | f2 | It is often expected that a function call creates new objects for default values. This is not what happens. Default values are created exactly once, when the function is defined. | 10% |
| | |  | f6 | Instead, use None as the default value and inside the function, check if the parameter is None and create a new list/dictionary/whatever if it is. | 10% |
| 27 | Cette technique s'appelle la mise en cache (*memoizing*). | `python-doc-faq-en` | f8 | This feature can be useful. When you have a function that’s time-consuming to compute, a common technique is to cache the parameters and the resulting value of each call to the function, and return the cached value if t… | 60% |
| | |  | f2 | It is often expected that a function call creates new objects for default values. This is not what happens. Default values are created exactly once, when the function is defined. | 0% |
| 28 | **Cause :** tous les conteneurs modifiables suivent la même règle que les listes. | `python-doc-faq-en` | f4 | By definition, immutable objects such as numbers, strings, tuples, and None, are safe from change. Changes to mutable objects such as dictionaries, lists, and class instances can lead to confusion. | 25% |
| | |  | f3 | If that object is changed, like the dictionary in this example, subsequent calls to the function will refer to this changed object. | 12% |

## Termes en gras absents du glossaire

- mutable default
- valeur sentinelle

## Sorties de commande sans date de relevé

- aucune
