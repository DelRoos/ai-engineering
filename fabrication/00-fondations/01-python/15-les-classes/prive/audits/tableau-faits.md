# Tableau des faits — prive

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python, il n'existe pas de variables d'instance véritablement privées inaccessibles hors de l'objet. | `python-doc-classes` | f1 | “Private” instance variables that cannot be accessed except from inside an object don’t exist in Python. | 67% |
| | |  | f2 | a name prefixed with an underscore (e.g. _spam) should be treated as a non-public part of the API (whether it is a function, a method or a data member). It should be considered an implementation detail and subject to ch… | 0% |
| 2 | Tu l'exposes aux utilisateurs externes de ta classe, avec l'engagement d'éviter les changements incompatibles avec l'existant. | `pep-0008` | f13 | Public attributes are those that you expect unrelated clients of your class to use, with your commitment to avoid backwards incompatible changes. | 44% |
| | |  | f7 | _single_leading_underscore: weak “internal use” indicator. E.g. from M import * does not import objects whose names start with an underscore. | 0% |
| 3 | Ce préfixe avertit les autres développeurs que cet élément est un détail interne, susceptible de changer sans préavis. | `python-doc-classes` | f2 | a name prefixed with an underscore (e.g. _spam) should be treated as a non-public part of the API (whether it is a function, a method or a data member). It should be considered an implementation detail and subject to ch… | 36% |
| | |  | f1 | “Private” instance variables that cannot be accessed except from inside an object don’t exist in Python. | 0% |
| 4 | Il a tout de même un effet technique : ignore les noms commençant par . | `pep-0008` | f11 | Generally, double leading underscores should be used only to avoid name conflicts with attributes in classes designed to be subclassed. | 14% |
| | |  | f7 | _single_leading_underscore: weak “internal use” indicator. E.g. from M import * does not import objects whose names start with an underscore. | 0% |
| 5 | Il est plus facile de rendre un attribut public plus tard que de faire l'inverse. | `pep-0008` | f10 | Always decide whether a class’s methods and instance variables (collectively: “attributes”) should be public or non-public. If in doubt, choose non-public; it’s easier to make it public later than to make a public attri… | 86% |
| | |  | f12 | For simple public data attributes, it is best to expose just the attribute name, without complicated accessor/mutator methods. Keep in mind that Python provides an easy path to future enhancement, should you find that a… | 29% |
| 6 | En effet, Python permet de cacher plus tard une logique de calcul derrière la même syntaxe d'accès. | `pep-0008` | f12 | For simple public data attributes, it is best to expose just the attribute name, without complicated accessor/mutator methods. Keep in mind that Python provides an easy path to future enhancement, should you find that a… | 55% |
| | |  | f8 | __double_leading_and_trailing_underscore__: “magic” objects or attributes that live in user-controlled namespaces. E.g. __init__, __import__ or __file__. Never invent such names; only use them as documented. | 9% |
| 7 | Cette convention du s'applique aussi hors des classes : une fonction dans un module signale un usage interne. | `python-doc-classes` | f2 | a name prefixed with an underscore (e.g. _spam) should be treated as a non-public part of the API (whether it is a function, a method or a data member). It should be considered an implementation detail and subject to ch… | 10% |
| | |  | f4 | Name mangling is helpful for letting subclasses override methods without breaking intraclass method calls. | 10% |
| 8 | Pour éviter ce conflit, Python propose le **name mangling** (en français : altération de nom). | `python-doc-classes` | f3 | Any identifier of the form __spam (at least two leading underscores, at most one trailing underscore) is textually replaced with _classname__spam, where classname is the current class name with leading underscore(s) str… | 33% |
| | |  | f4 | Name mangling is helpful for letting subclasses override methods without breaking intraclass method calls. | 33% |
| 9 | Python réécrit alors ce nom automatiquement à l'intérieur de la classe. | `python-doc-classes` | f3 | Any identifier of the form __spam (at least two leading underscores, at most one trailing underscore) is textually replaced with _classname__spam, where classname is the current class name with leading underscore(s) str… | 29% |
| | |  | f1 | “Private” instance variables that cannot be accessed except from inside an object don’t exist in Python. | 14% |
| 10 | Si le nom de la classe commence lui-même par des tirets bas, Python les retire dans le préfixe. | `python-doc-classes` | f3 | Any identifier of the form __spam (at least two leading underscores, at most one trailing underscore) is textually replaced with _classname__spam, where classname is the current class name with leading underscore(s) str… | 40% |
| | |  | f2 | a name prefixed with an underscore (e.g. _spam) should be treated as a non-public part of the API (whether it is a function, a method or a data member). It should be considered an implementation detail and subject to ch… | 20% |
| 11 | Grâce à ce renommage automatique, une sous-classe peut utiliser le même nom sans écraser celui de la classe mère. | `python-doc-classes` | f3 | Any identifier of the form __spam (at least two leading underscores, at most one trailing underscore) is textually replaced with _classname__spam, where classname is the current class name with leading underscore(s) str… | 17% |
| | |  | f4 | Name mangling is helpful for letting subclasses override methods without breaking intraclass method calls. | 17% |
| 12 | Le name mangling vise surtout à éviter les accidents de noms dans les sous-classes. | `python-doc-classes` | f4 | Name mangling is helpful for letting subclasses override methods without breaking intraclass method calls. | 67% |
| | |  | f5 | Note that the mangling rules are designed mostly to avoid accidents; it still is possible to access or modify a variable that is considered private. This can even be useful in special circumstances, such as in the debug… | 56% |
| 13 | De plus, ce renommage ne s'applique pas aux accès dynamiques par texte ( , , , , ). | `python-doc-classes` | f6 | Notice that code passed to exec() or eval() does not consider the classname of the invoking class to be the current class; this is similar to the effect of the global statement, the effect of which is likewise restricte… | 60% |
| | |  | f1 | “Private” instance variables that cannot be accessed except from inside an object don’t exist in Python. | 0% |
| 14 | Ce renommage ne s'applique pas non plus au dictionnaire interne de l'objet. | `python-doc-classes` | f2 | a name prefixed with an underscore (e.g. _spam) should be treated as a non-public part of the API (whether it is a function, a method or a data member). It should be considered an implementation detail and subject to ch… | 17% |
| | |  | f6 | Notice that code passed to exec() or eval() does not consider the classname of the invoking class to be the current class; this is similar to the effect of the global statement, the effect of which is likewise restricte… | 17% |
| 15 | PEP 8 recommande donc, en règle générale, de réserver le double tiret bas aux classes pensées pour l'héritage. | `pep-0008` | f11 | Generally, double leading underscores should be used only to avoid name conflicts with attributes in classes designed to be subclassed. | 50% |
| | |  | f8 | __double_leading_and_trailing_underscore__: “magic” objects or attributes that live in user-controlled namespaces. E.g. __init__, __import__ or __file__. Never invent such names; only use them as documented. | 25% |
| 16 | Cette forme sert par convention à éviter un conflit avec un mot-clé réservé de Python. | `pep-0008` | f9 | single_trailing_underscore_: used by convention to avoid conflicts with Python keyword | 78% |
| | |  | f8 | __double_leading_and_trailing_underscore__: “magic” objects or attributes that live in user-controlled namespaces. E.g. __init__, __import__ or __file__. Never invent such names; only use them as documented. | 11% |
| 17 | Le second usage entoure le nom de deux tirets bas de chaque côté, comme ou . | `pep-0008` | f7 | _single_leading_underscore: weak “internal use” indicator. E.g. from M import * does not import objects whose names start with an underscore. | 20% |
| | |  | f8 | __double_leading_and_trailing_underscore__: “magic” objects or attributes that live in user-controlled namespaces. E.g. __init__, __import__ or __file__. Never invent such names; only use them as documented. | 20% |
| 18 | Ces noms sont réservés aux mécanismes spéciaux de Python. | `pep-0008` | f8 | __double_leading_and_trailing_underscore__: “magic” objects or attributes that live in user-controlled namespaces. E.g. __init__, __import__ or __file__. Never invent such names; only use them as documented. | 60% |
| | |  | f9 | single_trailing_underscore_: used by convention to avoid conflicts with Python keyword | 20% |
| 19 | Ils ne déclenchent pas de name mangling, car ils se terminent par deux tirets bas. | `python-doc-classes` | f3 | Any identifier of the form __spam (at least two leading underscores, at most one trailing underscore) is textually replaced with _classname__spam, where classname is the current class name with leading underscore(s) str… | 62% |
| | |  | f2 | a name prefixed with an underscore (e.g. _spam) should be treated as a non-public part of the API (whether it is a function, a method or a data member). It should be considered an implementation detail and subject to ch… | 25% |
| 20 | N'invente jamais tes propres noms dunder : utilise uniquement ceux documentés par Python. | `pep-0008` | f8 | __double_leading_and_trailing_underscore__: “magic” objects or attributes that live in user-controlled namespaces. E.g. __init__, __import__ or __file__. Never invent such names; only use them as documented. | 40% |
| | |  | f9 | single_trailing_underscore_: used by convention to avoid conflicts with Python keyword | 10% |

## Termes en gras absents du glossaire

- name mangling
- dunder

## Sorties de commande sans date de relevé

- aucune
