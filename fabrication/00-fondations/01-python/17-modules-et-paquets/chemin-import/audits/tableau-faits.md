# Tableau des faits — chemin-import

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | D'abord, Python regarde dans . | `python-doc-import` | f18 | The first place checked during import search is sys.modules. This mapping serves as a cache of all modules that have been previously imported, including the intermediate paths. | 0% |
| 2 | C'est un dictionnaire en mémoire qui associe chaque nom de module aux modules déjà chargés. | `python-doc-sys` | f7 | This is a dictionary that maps module names to modules which have already been loaded. | 90% |
| | |  | f8 | A list of strings that specifies the search path for modules. Initialized from the environment variable PYTHONPATH, plus an installation-dependent default. | 10% |
| 3 | Par efficacité, chaque module n'est importé qu'une seule fois pendant une session de l'interpréteur. | `python-doc-modules` | f1 | For efficiency reasons, each module is only imported once per interpreter session. | 91% |
| | |  | f3 | If not found, it then searches for a file named spam.py in a list of directories given by the variable sys.path. | 18% |
| 4 | Si le module s'y trouve déjà, Python le réutilise tout de suite sans relire le disque. | `python-doc-import` | f18 | The first place checked during import search is sys.modules. This mapping serves as a cache of all modules that have been previously imported, including the intermediate paths. | 10% |
| 5 | C'est pourquoi, si tu modifies un fichier pendant une session interactive, Python garde l'ancienne version en mémoire jusqu'au redémarrage. | `python-doc-modules` | f3 | If not found, it then searches for a file named spam.py in a list of directories given by the variable sys.path. | 14% |
| | |  | f1 | For efficiency reasons, each module is only imported once per interpreter session. | 7% |
| 6 | Ensuite, si le module manque en mémoire, Python cherche parmi les modules intégrés directement dans l'interpréteur. | `python-doc-modules` | f2 | When a module named spam is imported, the interpreter first searches for a built-in module with that name. These module names are listed in sys.builtin_module_names. | 27% |
| | |  | f3 | If not found, it then searches for a file named spam.py in a list of directories given by the variable sys.path. | 27% |
| 7 | Le tuple contient les noms de tous les modules compilés dans l'interpréteur, comme . | `python-doc-modules` | f6 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 25% |
| | |  | f1 | For efficiency reasons, each module is only imported once per interpreter session. | 12% |
| 8 | Le tuple contient les noms de tous les modules compilés dans l'interpréteur, comme . | `python-doc-sys` | f19 | A tuple of strings containing the names of all modules that are compiled into this Python interpreter. | 62% |
| | |  | f7 | This is a dictionary that maps module names to modules which have already been loaded. | 12% |
| 9 | Il parcourt alors, un par un, les dossiers de ** ** (le chemin de recherche des modules). | `python-doc-modules` | f3 | If not found, it then searches for a file named spam.py in a list of directories given by the variable sys.path. | 17% |
| | |  | f5 | The installation-dependent default (by convention including a site-packages directory, handled by the site module). | 17% |
| 10 | ### Comment Python remplit Au démarrage, Python construit la liste de chaînes selon ta façon de le lancer. | `python-doc-sys` | f8 | A list of strings that specifies the search path for modules. Initialized from the environment variable PYTHONPATH, plus an installation-dependent default. | 20% |
| | |  | f13 | A program is free to modify this list for its own purposes. Only strings should be added to sys.path; all other data types are ignored during import. | 20% |
| 11 | En première position, Python place le dossier de départ : - Avec , il ajoute le dossier qui contient le fichier . | `python-doc-sys` | f9 | python -m module command line: prepend the current working directory. | 33% |
| | |  | f10 | python script.py command line: prepend the script’s directory. | 33% |
| 12 | - Avec , il ajoute ton dossier de travail courant. | `python-doc-sys` | f9 | python -m module command line: prepend the current working directory. | 75% |
| | |  | f11 | python -c code and python (REPL) command lines: prepend an empty string, which means the current working directory. | 75% |
| 13 | L'option demande à Python de localiser le module via le mécanisme d'import standard. | `python-doc-cmdline` | f15 | Locate the module using the standard import mechanism and execute its contents as the __main__ module. | 78% |
| | |  | f20 | If this is set to a non-empty string, don’t prepend a potentially unsafe path sys._path0 to sys.path. See also the -P option. Added in version 3.11. | 22% |
| 14 | - Avec ou le mode interactif, il ajoute une chaîne vide , qui désigne aussi le dossier courant. | `python-doc-sys` | f11 | python -c code and python (REPL) command lines: prepend an empty string, which means the current working directory. | 78% |
| | |  | f9 | python -m module command line: prepend the current working directory. | 22% |
| 15 | À partir de Python 3.11, l'option ou la variable empêche d'ajouter ce premier dossier. | `python-doc-sys` | f12 | To not prepend this potentially unsafe path, use the -P command line option or the PYTHONSAFEPATH environment variable. | 75% |
| | |  | f9 | python -m module command line: prepend the current working directory. | 25% |
| 16 | À partir de Python 3.11, l'option ou la variable empêche d'ajouter ce premier dossier. | `python-doc-cmdline` | f20 | If this is set to a non-empty string, don’t prepend a potentially unsafe path sys._path0 to sys.path. See also the -P option. Added in version 3.11. | 50% |
| | |  | f15 | Locate the module using the standard import mechanism and execute its contents as the __main__ module. | 25% |
| 17 | En deuxième position viennent les dossiers listés dans ** **. | `python-doc-sys` | f8 | A list of strings that specifies the search path for modules. Initialized from the environment variable PYTHONPATH, plus an installation-dependent default. | 20% |
| | |  | f7 | This is a dictionary that maps module names to modules which have already been loaded. | 0% |
| 18 | En deuxième position viennent les dossiers listés dans ** **. | `python-doc-cmdline` | f14 | Augment the default search path for module files. The format is the same as the shell’s PATH: one or more directory pathnames separated by os.pathsep (e.g. colons on Unix or semicolons on Windows). Non-existent director… | 20% |
| | |  | f15 | Locate the module using the standard import mechanism and execute its contents as the __main__ module. | 0% |
| 19 | Comme la variable du shell, elle contient un ou plusieurs chemins de dossiers. | `python-doc-cmdline` | f14 | Augment the default search path for module files. The format is the same as the shell’s PATH: one or more directory pathnames separated by os.pathsep (e.g. colons on Unix or semicolons on Windows). Non-existent director… | 14% |
| | |  | f15 | Locate the module using the standard import mechanism and execute its contents as the __main__ module. | 14% |
| 20 | Ils sont séparés par sous Linux ou macOS, et par sous Windows. | `python-doc-cmdline` | f14 | Augment the default search path for module files. The format is the same as the shell’s PATH: one or more directory pathnames separated by os.pathsep (e.g. colons on Unix or semicolons on Windows). Non-existent director… | 60% |
| | |  | f15 | Locate the module using the standard import mechanism and execute its contents as the __main__ module. | 0% |
| 21 | Python ignore en silence les dossiers de qui n'existent pas. | `python-doc-cmdline` | f14 | Augment the default search path for module files. The format is the same as the shell’s PATH: one or more directory pathnames separated by os.pathsep (e.g. colons on Unix or semicolons on Windows). Non-existent director… | 20% |
| | |  | f15 | Locate the module using the standard import mechanism and execute its contents as the __main__ module. | 20% |
| 22 | En fin de liste, Python ajoute les dossiers par défaut de ton installation. | `python-doc-modules` | f5 | The installation-dependent default (by convention including a site-packages directory, handled by the site module). | 57% |
| | |  | f3 | If not found, it then searches for a file named spam.py in a list of directories given by the variable sys.path. | 43% |
| 23 | En fin de liste, Python ajoute les dossiers par défaut de ton installation. | `python-doc-sys` | f8 | A list of strings that specifies the search path for modules. Initialized from the environment variable PYTHONPATH, plus an installation-dependent default. | 57% |
| | |  | f9 | python -m module command line: prepend the current working directory. | 14% |
| 24 | On y trouve la bibliothèque standard, puis le dossier géré par le module . | `python-doc-modules` | f6 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 57% |
| | |  | f5 | The installation-dependent default (by convention including a site-packages directory, handled by the site module). | 29% |
| 25 | Tu peux aussi modifier depuis un programme Python avec ou , car c'est une liste. | `python-doc-sys` | f13 | A program is free to modify this list for its own purposes. Only strings should be added to sys.path; all other data types are ignored during import. | 33% |
| | |  | f8 | A list of strings that specifies the search path for modules. Initialized from the environment variable PYTHONPATH, plus an installation-dependent default. | 22% |
| 26 | Seules les chaînes de caractères y sont prises en compte lors d'un import. | `python-doc-sys` | f13 | A program is free to modify this list for its own purposes. Only strings should be added to sys.path; all other data types are ignored during import. | 38% |
| | |  | f8 | A list of strings that specifies the search path for modules. Initialized from the environment variable PYTHONPATH, plus an installation-dependent default. | 12% |
| 27 | ### Le piège du masquage (*shadowing*) Puisque le dossier du script passe avant la bibliothèque standard dans , un danger guette les débutants. | `python-doc-modules` | f6 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 46% |
| | |  | f4 | The directory containing the input script (or the current directory when no file is specified). | 15% |
| 28 | Si tu crées un fichier ou dans le dossier de ton script, Python le trouve en premier. | `python-doc-modules` | f4 | The directory containing the input script (or the current directory when no file is specified). | 43% |
| | |  | f6 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 43% |
| 29 | Il charge ton fichier local à la place du module officiel de la bibliothèque standard. | `python-doc-modules` | f6 | The directory containing the script being run is placed at the beginning of the search path, ahead of the standard library path. This means that scripts in that directory will be loaded instead of modules of the same na… | 75% |
| | |  | f3 | If not found, it then searches for a file named spam.py in a list of directories given by the variable sys.path. | 25% |
| 30 | Dans la grande majorité des cas, ce remplacement est une erreur involontaire. | `python-doc-modules` | f1 | For efficiency reasons, each module is only imported once per interpreter session. | 0% |
| | |  | f2 | When a module named spam is imported, the interpreter first searches for a built-in module with that name. These module names are listed in sys.builtin_module_names. | 0% |
| 31 | Elle apparaît aussi quand un nom demandé dans est introuvable. | `python-doc-exceptions` | f16 | Raised when the import statement has troubles trying to load a module. Also raised when the “from list” in from ... import has a name that cannot be found. | 67% |
| | |  | f17 | A subclass of ImportError which is raised by import when a module could not be located. | 50% |
| 32 | L'exception ** ** (erreur de module introuvable) est une sous-classe d' . | `python-doc-exceptions` | f17 | A subclass of ImportError which is raised by import when a module could not be located. | 67% |
| | |  | f16 | Raised when the import statement has troubles trying to load a module. Also raised when the “from list” in from ... import has a name that cannot be found. | 33% |
| 33 | Python la lève quand le module demandé reste introuvable, par exemple après avoir parcouru tout . | `python-doc-exceptions` | f16 | Raised when the import statement has troubles trying to load a module. Also raised when the “from list” in from ... import has a name that cannot be found. | 33% |
| | |  | f17 | A subclass of ImportError which is raised by import when a module could not be located. | 33% |

## Termes en gras absents du glossaire

- `sys.path`
- `PYTHONPATH`
- `ModuleNotFoundError`

## Sorties de commande sans date de relevé

- aucune
