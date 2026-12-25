# Tableau des faits — plusieurs-fichiers

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Lorsque ton programme grandit, le découper en plusieurs fichiers facilite l'entretien et le partage de code. | `python-doc-modules` | f1 | As your program gets longer, you may want to split it into several files for easier maintenance. You may also want to use a handy function that you’ve written in several programs without copying its definition into each… | 50% |
| | |  | f8 | Note that in general the practice of importing * from a module or package is frowned upon, since it often causes poorly readable code. | 10% |
| 2 | Chaque fonction vit alors à un seul endroit, et plusieurs scripts peuvent l'utiliser sans la dupliquer. | `python-doc-modules` | f1 | As your program gets longer, you may want to split it into several files for easier maintenance. You may also want to use a handy function that you’ve written in several programs without copying its definition into each… | 18% |
| | |  | f4 | Each module has its own private namespace, which is used as the global namespace by all functions defined in the module. | 9% |
| 3 | ### Un fichier devient un module En Python, un **module** (*module*) est simplement un fichier contenant des définitions et des instructions Python. | `python-doc-modules` | f2 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 75% |
| | |  | f10 | A module can contain executable statements as well as function definitions. These statements initialize the module. Python executes them only the first time it loads the module. | 38% |
| 4 | Le nom du module correspond au nom du fichier sans l'extension . | `python-doc-modules` | f2 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 60% |
| | |  | f3 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 40% |
| 5 | Choisis des noms courts et entièrement en minuscules. | `pep-0008` | f12 | Modules should have short, all-lowercase names. Underscores can be used in the module name if it improves readability. | 80% |
| | |  | f16 | Wildcard imports (from <module> import *) should be avoided, as they make it unclear which names are present in the namespace, confusing both readers and many automated tools. | 20% |
| 6 | Tu peux ajouter un tiret bas ( ) entre deux mots si cela rend le nom plus lisible, comme . | `pep-0008` | f12 | Modules should have short, all-lowercase names. Underscores can be used in the module name if it improves readability. | 17% |
| | |  | f13 | It’s okay to say this though: | 0% |
| 7 | Chaque module possède son propre **espace de nommage** (*namespace*) privé. | `python-doc-modules` | f4 | Each module has its own private namespace, which is used as the global namespace by all functions defined in the module. | 100% |
| | |  | f3 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 38% |
| 8 | Cet espace sert d'environnement global pour toutes les fonctions écrites dans ce fichier. | `python-doc-modules` | f4 | Each module has its own private namespace, which is used as the global namespace by all functions defined in the module. | 44% |
| | |  | f2 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 11% |
| 9 | Elle ajoute uniquement le nom dans l'espace de nommage du fichier courant, sans y verser directement les fonctions. | `python-doc-modules` | f3 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 60% |
| | |  | f5 | There is a variant of the import statement that imports names from a module directly into the importing module’s namespace. | 30% |
| 10 | Elle copie le nom choisi directement dans ton fichier, sans introduire le nom . | `python-doc-modules` | f9 | If the module name is followed by as, then the name following as is bound directly to the imported module. | 50% |
| | |  | f2 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 33% |
| 11 | La troisième forme ajoute le mot-clé pour créer un **alias** (*alias*) local, un nom plus court ou différent. | `python-doc-modules` | f9 | If the module name is followed by as, then the name following as is bound directly to the imported module. | 27% |
| | |  | f9b | It can also be used when utilising from with similar effects: | 27% |
| 12 | Elle importe tous les noms du module sauf ceux qui commencent par un tiret bas ( ). | `python-doc-modules` | f7 | This imports all names except those beginning with an underscore (_). | 100% |
| | |  | f5 | There is a variant of the import statement that imports names from a module directly into the importing module’s namespace. | 33% |
| 13 | Ce raccourci remplit ton fichier avec une liste de noms invisible et peut masquer un nom déjà défini. | `python-doc-modules` | f2 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 18% |
| | |  | f3 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 18% |
| 14 | Il cache aussi quels noms existent dans l'espace de nommage, ce qui gêne les lecteurs et les outils d'analyse. | `pep-0008` | f16 | Wildcard imports (from <module> import *) should be avoided, as they make it unclear which names are present in the namespace, confusing both readers and many automated tools. | 73% |
| | |  | f12 | Modules should have short, all-lowercase names. Underscores can be used in the module name if it improves readability. | 9% |
| 15 | Mets-les après la docstring du module et avant les variables globales. | `pep-0008` | f14 | Imports are always put at the top of the file, just after any module comments and docstrings, and before module globals and constants. | 86% |
| | |  | f12 | Modules should have short, all-lowercase names. Underscores can be used in the module name if it improves readability. | 14% |
| 16 | Écris un seul module par ligne avec , même si permet de lister plusieurs noms d'un même module. | `pep-0008` | f12 | Modules should have short, all-lowercase names. Underscores can be used in the module name if it improves readability. | 20% |
| | |  | f16 | Wildcard imports (from <module> import *) should be avoided, as they make it unclear which names are present in the namespace, confusing both readers and many automated tools. | 20% |
| 17 | PEP 8 recommande aussi de classer tes imports en trois groupes, séparés par une ligne vide : 1. | `pep-0008` | f15 | Imports should be grouped in the following order: | 60% |
| | |  | f13b | Imports should usually be on separate lines: | 30% |
| 18 | Il peut aussi contenir des instructions ordinaires, comme ou l'ouverture d'une connexion. | `python-doc-modules` | f2 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 11% |
| | |  | f9b | It can also be used when utilising from with similar effects: | 11% |
| 19 | Python ne les exécute qu'une seule fois, lors du tout premier chargement du module dans la session. | `python-doc-modules` | f11 | For efficiency reasons, each module is only imported once per interpreter session. | 45% |
| | |  | f10 | A module can contain executable statements as well as function definitions. These statements initialize the module. Python executes them only the first time it loads the module. | 36% |
| 20 | Si importe , puis importe qui importe aussi , Python ne relit pas une deuxième fois. | `python-doc-modules` | f10 | A module can contain executable statements as well as function definitions. These statements initialize the module. Python executes them only the first time it loads the module. | 29% |
| | |  | f2 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 14% |
| 21 | Il réutilise le module déjà chargé en mémoire pour gagner du temps. | `python-doc-modules` | f2 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 14% |
| | |  | f3 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 14% |
| 22 | Mais n'a pas encore atteint la ligne : Python s'arrête donc avec une (une erreur d'importation). | `python-faq-programming` | f17 | Circular imports are fine where both modules use the “import <module>” form of import. They fail when the 2nd module wants to grab a name out of the first (“from module import name”) and the import is at the top level. … | 20% |
| | |  | f18 | Matthias Urlichs recommends restructuring your code so that the recursive import is not necessary in the first place. | 0% |
| 23 | La meilleure solution consiste à restructurer le code pour casser la boucle. | `python-faq-programming` | f18 | Matthias Urlichs recommends restructuring your code so that the recursive import is not necessary in the first place. | 57% |
| | |  | f17 | Circular imports are fine where both modules use the “import <module>” form of import. They fail when the 2nd module wants to grab a name out of the first (“from module import name”) and the import is at the top level. … | 0% |
| 24 | Cela fonctionne tant que tu n'utilises pas au niveau global pendant l'import. | `python-faq-programming` | f17 | Circular imports are fine where both modules use the “import <module>” form of import. They fail when the 2nd module wants to grab a name out of the first (“from module import name”) and the import is at the top level. … | 25% |
| | |  | f18 | Matthias Urlichs recommends restructuring your code so that the recursive import is not necessary in the first place. | 0% |
| 25 | Il s'exécutera alors après le chargement complet des modules. | `python-faq-programming` | f17 | Circular imports are fine where both modules use the “import <module>” form of import. They fail when the 2nd module wants to grab a name out of the first (“from module import name”) and the import is at the top level. … | 17% |
| | |  | f18 | Matthias Urlichs recommends restructuring your code so that the recursive import is not necessary in the first place. | 0% |
| 26 | Elle n'ajoute pas le nom du module lui-même. | `python-doc-modules` | f3 | This does not add the names of the functions defined in fibo directly to the current namespace (see Python Scopes and Namespaces for more details); it only adds the module name fibo there. | 60% |
| | |  | f2 | A module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. | 40% |
| 27 | Le premier fichier n'a pas encore fini d'être lu quand le second réclame déjà un de ses noms. | `python-faq-programming` | f17 | Circular imports are fine where both modules use the “import <module>” form of import. They fail when the 2nd module wants to grab a name out of the first (“from module import name”) and the import is at the top level. … | 45% |
| | |  | f18 | Matthias Urlichs recommends restructuring your code so that the recursive import is not necessary in the first place. | 0% |

## Termes en gras absents du glossaire

- import circulaire

## Sorties de commande sans date de relevé

- aucune
