# Tableau des faits — import

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Les autres fonctions sont rangées dans des fichiers appelés **modules** (*modules*). | `python-doc-modules-en` | f1 | Python comes with a library of standard modules, described in a separate document, the Python Library Reference (“Library Reference” hereafter). | 17% |
| | |  | f18 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 17% |
| 2 | Un module est un fichier qui regroupe des fonctions et des constantes autour d'un thème. | `python-doc-modules-en` | f3 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 38% |
| | |  | f18 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 25% |
| 3 | L'ensemble de ces modules fournis avec Python forme la **bibliothèque standard** (*standard library*). | `python-doc-modules-en` | f1 | Python comes with a library of standard modules, described in a separate document, the Python Library Reference (“Library Reference” hereafter). | 62% |
| | |  | f18 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 50% |
| 4 | Elle est très riche. | `python-doc-library` | f2 | Python’s standard library is extensive, offering a wide range of facilities as indicated by the long table of contents listed below. | 0% |
| 5 | Elle contient des outils pour les mathématiques ( ), les statistiques ( ), le hasard ( ) ou des collections avancées ( ). | `python-doc-library` | f2 | Python’s standard library is extensive, offering a wide range of facilities as indicated by the long table of contents listed below. | 0% |
| 6 | À ce moment, Python exécute le module une seule fois pour la session. | `python-doc-modules-en` | f13 | For efficiency reasons, each module is only imported once per interpreter session. | 71% |
| | |  | f3 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 29% |
| 7 | Ensuite, il ajoute le nom dans l'**espace de nommage** (*namespace*) de ton script. | `python-doc-modules-en` | f4 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 57% |
| | |  | f6 | This does not introduce the module name from which the imports are taken in the local namespace (so in the example, fibo is not defined). | 43% |
| 8 | L'instruction ajoute seulement le nom à ton carnet, pas les fonctions qu'il contient. | `python-doc-modules-en` | f4 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 62% |
| | |  | f6 | This does not introduce the module name from which the imports are taken in the local namespace (so in the example, fibo is not defined). | 12% |
| 9 | Tu écris pour arrondir à l'entier supérieur. | `python-doc-math` | f14 | Ceiling of x, the smallest integer greater than or equal to x | 50% |
| | |  | f15 | Square root of x | 0% |
| 10 | Tu écris pour calculer une racine carrée. | `python-doc-math` | f15 | Square root of x | 50% |
| | |  | f14 | Ceiling of x, the smallest integer greater than or equal to x | 0% |
| 11 | La fonction arrondit à l'entier supérieur et donne sacs. | `python-doc-math` | f14 | Ceiling of x, the smallest integer greater than or equal to x | 33% |
| | |  | f15 | Square root of x | 0% |
| 12 | De son côté, calcule la moyenne arithmétique de la liste, soit FCFA. | `python-doc-statistics` | f16 | Arithmetic mean (“average”) of data. | 43% |
| 13 | Python propose alors une deuxième syntaxe : . | `python-doc-modules-en` | f1 | Python comes with a library of standard modules, described in a separate document, the Python Library Reference (“Library Reference” hereafter). | 20% |
| | |  | f3 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 20% |
| 14 | Tu l'appelles ensuite directement par son nom, , sans préfixe. | `python-doc-modules-en` | f4 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 40% |
| | |  | f7 | If the module name is followed by as, then the name following as is bound directly to the imported module. | 40% |
| 15 | Tu peux aussi importer plusieurs noms du même module en les séparant par des virgules. | `python-doc-modules-en` | f8 | Note that in general the practice of importing * from a module or package is frowned upon, since it often causes poorly readable code. However, it is okay to use it to save typing in interactive sessions. | 33% |
| | |  | f4 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 22% |
| 16 | Avec , Python ne crée pas le nom dans ton espace de nommage. | `python-doc-modules-en` | f4 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 60% |
| | |  | f6 | This does not introduce the module name from which the imports are taken in the local namespace (so in the example, fibo is not defined). | 40% |
| 17 | Il suffit d'ajouter le mot-clé suivi d'un **alias** (*alias*). | `python-doc-modules-en` | f7 | If the module name is followed by as, then the name following as is bound directly to the imported module. | 14% |
| | |  | f19 | It can also be used when utilising from with similar effects: | 14% |
| 18 | Tu peux poser un alias sur un module entier, comme . | `python-doc-modules-en` | f7 | If the module name is followed by as, then the name following as is bound directly to the imported module. | 33% |
| | |  | f18 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 33% |
| 19 | Tu peux aussi le poser sur un seul outil, comme . | `python-doc-modules-en` | f18 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 17% |
| | |  | f19 | It can also be used when utilising from with similar effects: | 17% |
| 20 | L'étoile importe d'un coup presque tous les noms du module dans ton espace de nommage. | `python-doc-modules-en` | f5 | There is a variant of the import statement that imports names from a module directly into the importing module’s namespace. | 40% |
| | |  | f4 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 30% |
| 21 | La documentation officielle et le guide PEP 8 déconseillent fortement cette écriture dans les scripts. | `python-doc-modules-en` | f18 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 12% |
| | |  | f1 | Python comes with a library of standard modules, described in a separate document, the Python Library Reference (“Library Reference” hereafter). | 0% |
| 22 | La documentation officielle et le guide PEP 8 déconseillent fortement cette écriture dans les scripts. | `python-pep-8` | f9 | Imports should usually be on separate lines: | 12% |
| | |  | f10 | Imports are always put at the top of the file, just after any module comments and docstrings, and before module globals and constants. | 12% |
| 23 | Si l'un d'eux porte le même nom qu'une de tes variables, il l'écrase sans avertissement. | `python-doc-modules-en` | f4 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 11% |
| | |  | f6 | This does not introduce the module name from which the imports are taken in the local namespace (so in the example, fibo is not defined). | 11% |
| 24 | De plus, un lecteur ne sait plus d'où vient chaque fonction. | `python-pep-8` | f9 | Imports should usually be on separate lines: | 0% |
| | |  | f10 | Imports are always put at the top of the file, just after any module comments and docstrings, and before module globals and constants. | 0% |
| 25 | Voici trois règles simples de PEP 8 pour garder des imports propres : - **En haut du fichier** : place tous tes imports au début du script, avant tes variables. | `python-pep-8` | f10 | Imports are always put at the top of the file, just after any module comments and docstrings, and before module globals and constants. | 38% |
| | |  | f9 | Imports should usually be on separate lines: | 12% |
| 26 | - **Une ligne par import** : écris et sur deux lignes séparées. | `python-pep-8` | f9 | Imports should usually be on separate lines: | 50% |
| | |  | f11 | Wildcard imports (from <module> import *) should be avoided, as they make it unclear which names are present in the namespace, confusing both readers and many automated tools. | 17% |
| 27 | En revanche, sur une ligne reste accepté. | `python-pep-8` | f9 | Imports should usually be on separate lines: | 0% |
| | |  | f10 | Imports are always put at the top of the file, just after any module comments and docstrings, and before module globals and constants. | 0% |
| 28 | - **Pas d'étoile** : préfère ou à . | `python-pep-8` | f9 | Imports should usually be on separate lines: | 0% |
| | |  | f10 | Imports are always put at the top of the file, just after any module comments and docstrings, and before module globals and constants. | 0% |
| 29 | Python cherche d'abord un module dans le dossier de ton script avant de regarder dans la bibliothèque standard. | `python-doc-modules-en` | f18 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 60% |
| | |  | f1 | Python comes with a library of standard modules, described in a separate document, the Python Library Reference (“Library Reference” hereafter). | 30% |
| 30 | Ce module fournit des conteneurs spécialisés comme ou pour compléter les listes et les dictionnaires. | `python-doc-collections` | f17 | This module implements specialized container datatypes providing alternatives to Python’s general purpose built-in containers, dict, list, set, and tuple. | 38% |
| 31 | Passée avec un module déjà importé, renvoie la liste triée de tous ses noms. | `python-doc-modules-en` | f12 | The built-in function dir() is used to find out which names a module defines. It returns a sorted list of strings: | 56% |
| | |  | f4 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 22% |
| 32 | En Python, plusieurs scripts peuvent importer le même module, et Python le charge une fois par session. | `python-doc-modules-en` | f13 | For efficiency reasons, each module is only imported once per interpreter session. | 40% |
| | |  | f3 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 20% |

## Termes en gras absents du glossaire

- modules
- bibliothèque standard
- import
- espace de nommage
- En haut du fichier
- Une ligne par import
- Pas d'étoile
- Symptôme
- Cause
- Correction

## Sorties de commande sans date de relevé

- aucune
