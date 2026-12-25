# Tableau des faits — paquets

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il leur donne des noms séparés par des points, comme . | `python-tutorial-packages` | f1 | Packages are a way of structuring Python’s module namespace by using “dotted module names”. | 67% |
| | |  | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 17% |
| 2 | De même, les noms pointés évitent les conflits entre modules de projets différents. | `python-tutorial-packages` | f1 | Packages are a way of structuring Python’s module namespace by using “dotted module names”. | 22% |
| | |  | f10 | if a package’s __init__.py code defines a list named __all__, it is taken to be the list of module names that should be imported when from package import * is encountered. | 22% |
| 3 | En fait, Python considère tout module muni d'un attribut comme un package. | `python-ref-import` | f5 | Specifically, any module that contains a __path__ attribute is considered a package. | 40% |
| | |  | f7 | When a regular package is imported, this __init__.py file is implicitly executed, and the objects it defines are bound to names in the package’s namespace. | 20% |
| 4 | En pratique, Python définit deux sortes de packages. | `python-ref-import` | f6 | Python defines two types of packages, regular packages and namespace packages. | 67% |
| | |  | f7 | When a regular package is imported, this __init__.py file is implicitly executed, and the objects it defines are bound to names in the package’s namespace. | 17% |
| 5 | Un **package régulier** (*regular package*) est un dossier qui contient un fichier nommé ** **. | `python-ref-import` | f7 | When a regular package is imported, this __init__.py file is implicitly executed, and the objects it defines are bound to names in the package’s namespace. | 43% |
| | |  | f8 | With namespace packages, there is no parent/__init__.py file. In fact, there may be multiple parent directories found during import search, where each one is provided by a different portion. | 29% |
| 6 | Un **namespace package** (en français : package d'espace de nommage) n'a pas de et peut regrouper plusieurs emplacements. | `python-ref-import` | f8 | With namespace packages, there is no parent/__init__.py file. In fact, there may be multiple parent directories found during import search, where each one is provided by a different portion. | 60% |
| | |  | f7 | When a regular package is imported, this __init__.py file is implicitly executed, and the objects it defines are bound to names in the package’s namespace. | 30% |
| 7 | ### Le rôle clé du fichier Le fichier est nécessaire pour que Python traite un dossier comme un package régulier. | `python-tutorial-packages` | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 40% |
| | |  | f3 | This prevents directories with a common name, such as string, from unintentionally hiding valid modules that occur later on the module search path. | 30% |
| 8 | Ce dossier ne masque donc pas le vrai module . | `python-tutorial-packages` | f3 | This prevents directories with a common name, such as string, from unintentionally hiding valid modules that occur later on the module search path. | 60% |
| | |  | f20 | Be aware that submodules might become shadowed by locally defined names. | 40% |
| 9 | Lors du premier import d'un package régulier, Python exécute le code de . | `python-ref-import` | f7 | When a regular package is imported, this __init__.py file is implicitly executed, and the objects it defines are bound to names in the package’s namespace. | 33% |
| | |  | f8 | With namespace packages, there is no parent/__init__.py file. In fact, there may be multiple parent directories found during import search, where each one is provided by a different portion. | 22% |
| 10 | Les variables, fonctions ou classes définies dedans entrent alors dans l'espace de nommage du package. | `python-ref-import` | f7 | When a regular package is imported, this __init__.py file is implicitly executed, and the objects it defines are bound to names in the package’s namespace. | 30% |
| | |  | f5 | Specifically, any module that contains a __path__ attribute is considered a package. | 10% |
| 11 | Il exécute d'abord , puis . | `python-ref-import` | f19 | Importing parent.one will implicitly execute parent/__init__.py and parent/one/__init__.py. | 100% |
| | |  | f5 | Specifically, any module that contains a __path__ attribute is considered a package. | 0% |
| 12 | Dans le cas le plus simple, reste un fichier vide. | `python-tutorial-packages` | f4 | In the simplest case, __init__.py can just be an empty file, but it can also execute initialization code for the package or set the __all__ variable, described later. | 80% |
| | |  | f3 | This prevents directories with a common name, such as string, from unintentionally hiding valid modules that occur later on the module search path. | 20% |
| 13 | Tu peux aussi y placer du code d'initialisation ou y indiquer les noms à exporter. | `python-tutorial-packages` | f4 | In the simplest case, __init__.py can just be an empty file, but it can also execute initialization code for the package or set the __all__ variable, described later. | 38% |
| | |  | f10 | if a package’s __init__.py code defines a list named __all__, it is taken to be the list of module names that should be imported when from package import * is encountered. | 25% |
| 14 | De son côté, un namespace package est une fonctionnalité avancée. | `python-tutorial-packages` | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 40% |
| | |  | f12 | If __all__ is not defined, the statement from sound.effects import * does not import all submodules from the package sound.effects into the current namespace; it only ensures that the package sound.effects has been impo… | 40% |
| 15 | Il permet de répartir les sous-dossiers d'un même package à plusieurs endroits sur le disque ou dans des archives. | `python-ref-import` | f8 | With namespace packages, there is no parent/__init__.py file. In fact, there may be multiple parent directories found during import search, where each one is provided by a different portion. | 27% |
| | |  | f7 | When a regular package is imported, this __init__.py file is implicitly executed, and the objects it defines are bound to names in the package’s namespace. | 18% |
| 16 | ### Importer des sous-modules : absolu ou relatif Une fois ton package structuré, tu peux importer un sous-module de trois façons : - : charge le sous-module, mais oblige à écrire son nom complet à chaque appel. | `python-tutorial-packages` | f9 | The import statement first tests whether the item is defined in the package; if not, it assumes it is a module and attempts to load it. | 20% |
| | |  | f10 | if a package’s __init__.py code defines a list named __all__, it is taken to be the list of module names that should be imported when from package import * is encountered. | 20% |
| 17 | - : charge le sous-module et permet d'écrire . | `python-tutorial-packages` | f9 | The import statement first tests whether the item is defined in the package; if not, it assumes it is a module and attempts to load it. | 40% |
| | |  | f20 | Be aware that submodules might become shadowed by locally defined names. | 40% |
| 18 | - : importe directement la fonction dans ton espace de nommage. | `python-tutorial-packages` | f1 | Packages are a way of structuring Python’s module namespace by using “dotted module names”. | 20% |
| | |  | f18 | Since the main module does not have a package, modules intended for use as the main module of a Python application must always use absolute imports. | 20% |
| 19 | Il vérifie d'abord si est déjà défini dans . | `python-tutorial-packages` | f9 | The import statement first tests whether the item is defined in the package; if not, it assumes it is a module and attempts to load it. | 75% |
| | |  | f12 | If __all__ is not defined, the statement from sound.effects import * does not import all submodules from the package sound.effects into the current namespace; it only ensures that the package sound.effects has been impo… | 25% |
| 20 | Sinon, il cherche un sous-module ou un sous-package nommé . | `python-tutorial-packages` | f9 | The import statement first tests whether the item is defined in the package; if not, it assumes it is a module and attempts to load it. | 67% |
| | |  | f20 | Be aware that submodules might become shadowed by locally defined names. | 50% |
| 21 | Avec , chaque nom avant le dernier doit être un package. | `python-tutorial-packages` | f4 | In the simplest case, __init__.py can just be an empty file, but it can also execute initialization code for the package or set the __all__ variable, described later. | 29% |
| | |  | f9 | The import statement first tests whether the item is defined in the package; if not, it assumes it is a module and attempts to load it. | 29% |
| 22 | Le dernier élément peut être un module ou un package, mais jamais une fonction, une classe ou une variable. | `python-tutorial-packages` | f4 | In the simplest case, __init__.py can just be an empty file, but it can also execute initialization code for the package or set the __all__ variable, described later. | 45% |
| | |  | f9 | The import statement first tests whether the item is defined in the package; if not, it assumes it is a module and attempts to load it. | 18% |
| 23 | Par exemple, tu écris . | `python-tutorial-packages` | f1 | Packages are a way of structuring Python’s module namespace by using “dotted module names”. | 0% |
| | |  | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 0% |
| 24 | Il est plus lisible et donne de meilleurs messages d'erreur si les chemins d'import sont mal réglés. | `pep-0008` | f14 | Absolute imports are recommended, as they are usually more readable and tend to be better behaved (or at least give better error messages) if the import system is incorrectly configured | 56% |
| | |  | f13 | Wildcard imports (from <module> import *) should be avoided, as they make it unclear which names are present in the namespace, confusing both readers and many automated tools. | 0% |
| 25 | Un **import relatif** (*relative import*) utilise des points en tête pour viser un module voisin ou parent. | `python-ref-import` | f16 | A single leading dot indicates a relative import, starting with the current package. Two or more leading dots indicate a relative import to the parent(s) of the current package, one level per dot after the first. | 50% |
| | |  | f17 | Absolute imports may use either the import <> or from <> import <> syntax, but relative imports may only use the second form | 30% |
| 26 | Ils évitent alors de répéter un long chemin de package. | `pep-0008` | f14 | Absolute imports are recommended, as they are usually more readable and tend to be better behaved (or at least give better error messages) if the import system is incorrectly configured | 17% |
| | |  | f15 | However, explicit relative imports are an acceptable alternative to absolute imports, especially when dealing with complex package layouts where using absolute imports would be unnecessarily verbose: | 17% |
| 27 | Deux points ( ) remontent d'un niveau vers le package parent. | `python-ref-import` | f16 | A single leading dot indicates a relative import, starting with the current package. Two or more leading dots indicate a relative import to the parent(s) of the current package, one level per dot after the first. | 50% |
| | |  | f7 | When a regular package is imported, this __init__.py file is implicitly executed, and the objects it defines are bound to names in the package’s namespace. | 25% |
| 28 | Trois points ( ) remontent de deux niveaux, et ainsi de suite. | `python-ref-simple-stmts` | f21 | Three dots is up two levels, etc. | 71% |
| | |  | f11 | If __all__ is not defined, the set of public names includes all names found in the module’s namespace which do not begin with an underscore character ('_'). | 0% |
| 29 | Et remonte à avant d'ouvrir . | `python-tutorial-packages` | f1 | Packages are a way of structuring Python’s module namespace by using “dotted module names”. | 0% |
| | |  | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 0% |
| 30 | Écrire est interdit par Python. | `python-ref-import` | f6 | Python defines two types of packages, regular packages and namespace packages. | 33% |
| | |  | f5 | Specifically, any module that contains a __path__ attribute is considered a package. | 0% |
| 31 | Ensuite, ils dépendent du nom du package auquel appartient le module. | `python-tutorial-packages` | f9 | The import statement first tests whether the item is defined in the package; if not, it assumes it is a module and attempts to load it. | 43% |
| | |  | f20 | Be aware that submodules might become shadowed by locally defined names. | 43% |
| 32 | Il doit donc toujours utiliser des imports absolus. | `python-tutorial-packages` | f18 | Since the main module does not have a package, modules intended for use as the main module of a Python application must always use absolute imports. | 83% |
| | |  | f1 | Packages are a way of structuring Python’s module namespace by using “dotted module names”. | 0% |
| 33 | Contrairement à une idée reçue, il ne scanne pas le dossier pour charger tous les fichiers . | `python-tutorial-packages` | f12 | If __all__ is not defined, the statement from sound.effects import * does not import all submodules from the package sound.effects into the current namespace; it only ensures that the package sound.effects has been impo… | 25% |
| | |  | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 12% |
| 34 | Il charge alors uniquement les noms publics déjà définis ou chargés dans le package. | `python-tutorial-packages` | f12 | If __all__ is not defined, the statement from sound.effects import * does not import all submodules from the package sound.effects into the current namespace; it only ensures that the package sound.effects has been impo… | 56% |
| | |  | f10 | if a package’s __init__.py code defines a list named __all__, it is taken to be the list of module names that should be imported when from package import * is encountered. | 22% |
| 35 | Un nom public est un nom qui ne commence pas par un tiret bas . | `python-ref-simple-stmts` | f11 | If __all__ is not defined, the set of public names includes all names found in the module’s namespace which do not begin with an underscore character ('_'). | 60% |
| | |  | f21 | Three dots is up two levels, etc. | 0% |
| 36 | Pour exporter certains sous-modules avec , l'auteur définit la liste dans . | `python-tutorial-packages` | f10 | if a package’s __init__.py code defines a list named __all__, it is taken to be the list of module names that should be imported when from package import * is encountered. | 43% |
| | |  | f12 | If __all__ is not defined, the statement from sound.effects import * does not import all submodules from the package sound.effects into the current namespace; it only ensures that the package sound.effects has been impo… | 29% |
| 37 | Par exemple, il écrit . | `python-tutorial-packages` | f1 | Packages are a way of structuring Python’s module namespace by using “dotted module names”. | 0% |
| | |  | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 0% |
| 38 | Si définit une fonction du même nom qu'un sous-module, ce nom local masque le sous-module. | `python-tutorial-packages` | f20 | Be aware that submodules might become shadowed by locally defined names. | 56% |
| | |  | f3 | This prevents directories with a common name, such as string, from unintentionally hiding valid modules that occur later on the module search path. | 44% |
| 39 | De plus, PEP 8 et la documentation Python déconseillent en production. | `python-tutorial-packages` | f1 | Packages are a way of structuring Python’s module namespace by using “dotted module names”. | 20% |
| | |  | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 20% |
| 40 | De plus, PEP 8 et la documentation Python déconseillent en production. | `pep-0008` | f13 | Wildcard imports (from <module> import *) should be avoided, as they make it unclear which names are present in the namespace, confusing both readers and many automated tools. | 20% |
| | |  | f14 | Absolute imports are recommended, as they are usually more readable and tend to be better behaved (or at least give better error messages) if the import system is incorrectly configured | 20% |
| 41 | Cette syntaxe cache l'origine des noms et gêne la lecture du code. | `pep-0008` | f13 | Wildcard imports (from <module> import *) should be avoided, as they make it unclear which names are present in the namespace, confusing both readers and many automated tools. | 14% |
| | |  | f14 | Absolute imports are recommended, as they are usually more readable and tend to be better behaved (or at least give better error messages) if the import system is incorrectly configured | 0% |
| 42 | Lancé directement comme script principal, il n'est rattaché à aucun package parent. | `python-tutorial-packages` | f18 | Since the main module does not have a package, modules intended for use as the main module of a Python application must always use absolute imports. | 50% |
| | |  | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 20% |
| 43 | **Correction :** Utilise des imports absolus dans tout fichier lancé directement. | `python-tutorial-packages` | f18 | Since the main module does not have a package, modules intended for use as the main module of a Python application must always use absolute imports. | 50% |
| | |  | f3 | This prevents directories with a common name, such as string, from unintentionally hiding valid modules that occur later on the module search path. | 12% |
| 44 | Python n'importe pas automatiquement les fichiers présents dans le dossier. | `python-tutorial-packages` | f12 | If __all__ is not defined, the statement from sound.effects import * does not import all submodules from the package sound.effects into the current namespace; it only ensures that the package sound.effects has been impo… | 50% |
| | |  | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 33% |
| 45 | **Correction :** Évite . | `pep-0008` | f13 | Wildcard imports (from <module> import *) should be avoided, as they make it unclear which names are present in the namespace, confusing both readers and many automated tools. | 0% |
| | |  | f14 | Absolute imports are recommended, as they are usually more readable and tend to be better behaved (or at least give better error messages) if the import system is incorrectly configured | 0% |
| 46 | Elle ne lie ni , ni , ni dans ton espace courant. | `python-tutorial-packages` | f3 | This prevents directories with a common name, such as string, from unintentionally hiding valid modules that occur later on the module search path. | 33% |
| | |  | f1 | Packages are a way of structuring Python’s module namespace by using “dotted module names”. | 0% |
| 47 | #### À retenir - Un package régulier est un dossier muni d'un fichier (même vide), exécuté au premier import. | `python-tutorial-packages` | f4 | In the simplest case, __init__.py can just be an empty file, but it can also execute initialization code for the package or set the __all__ variable, described later. | 25% |
| | |  | f12 | If __all__ is not defined, the statement from sound.effects import * does not import all submodules from the package sound.effects into the current namespace; it only ensures that the package sound.effects has been impo… | 25% |
| 48 | #### À retenir - Un package régulier est un dossier muni d'un fichier (même vide), exécuté au premier import. | `python-ref-import` | f7 | When a regular package is imported, this __init__.py file is implicitly executed, and the objects it defines are bound to names in the package’s namespace. | 33% |
| | |  | f8 | With namespace packages, there is no parent/__init__.py file. In fact, there may be multiple parent directories found during import search, where each one is provided by a different portion. | 25% |
| 49 | - Un dossier sans forme un namespace package pour répartir un package sur plusieurs emplacements. | `python-tutorial-packages` | f12 | If __all__ is not defined, the statement from sound.effects import * does not import all submodules from the package sound.effects into the current namespace; it only ensures that the package sound.effects has been impo… | 43% |
| | |  | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 29% |
| 50 | - Un dossier sans forme un namespace package pour répartir un package sur plusieurs emplacements. | `python-ref-import` | f8 | With namespace packages, there is no parent/__init__.py file. In fact, there may be multiple parent directories found during import search, where each one is provided by a different portion. | 43% |
| | |  | f7 | When a regular package is imported, this __init__.py file is implicitly executed, and the objects it defines are bound to names in the package’s namespace. | 29% |
| 51 | - PEP 8 recommande les imports absolus ( ), plus lisibles et plus clairs en cas d'erreur. | `pep-0008` | f14 | Absolute imports are recommended, as they are usually more readable and tend to be better behaved (or at least give better error messages) if the import system is incorrectly configured | 75% |
| | |  | f13 | Wildcard imports (from <module> import *) should be avoided, as they make it unclear which names are present in the namespace, confusing both readers and many automated tools. | 38% |
| 52 | - Les imports relatifs ( et ) fonctionnent uniquement dans un package, jamais dans le script principal. | `python-tutorial-packages` | f18 | Since the main module does not have a package, modules intended for use as the main module of a Python application must always use absolute imports. | 38% |
| | |  | f2 | The __init__.py files are required to make Python treat directories containing the file as packages (unless using a namespace package, a relatively advanced feature). | 12% |
| 53 | - Les imports relatifs ( et ) fonctionnent uniquement dans un package, jamais dans le script principal. | `python-ref-import` | f17 | Absolute imports may use either the import <> or from <> import <> syntax, but relative imports may only use the second form | 38% |
| | |  | f5 | Specifically, any module that contains a __path__ attribute is considered a package. | 12% |
| 54 | - La liste dans contrôle , mais PEP 8 et la documentation déconseillent en production. | `python-tutorial-packages` | f4 | In the simplest case, __init__.py can just be an empty file, but it can also execute initialization code for the package or set the __all__ variable, described later. | 14% |
| | |  | f10 | if a package’s __init__.py code defines a list named __all__, it is taken to be the list of module names that should be imported when from package import * is encountered. | 14% |
| 55 | - La liste dans contrôle , mais PEP 8 et la documentation déconseillent en production. | `pep-0008` | f13 | Wildcard imports (from <module> import *) should be avoided, as they make it unclear which names are present in the namespace, confusing both readers and many automated tools. | 14% |
| | |  | f14 | Absolute imports are recommended, as they are usually more readable and tend to be better behaved (or at least give better error messages) if the import system is incorrectly configured | 14% |

## Termes en gras absents du glossaire

- sous-package
- package régulier
- `__init__.py`
- namespace package
- import absolu
- import relatif
- `__all__`

## Sorties de commande sans date de relevé

- aucune
