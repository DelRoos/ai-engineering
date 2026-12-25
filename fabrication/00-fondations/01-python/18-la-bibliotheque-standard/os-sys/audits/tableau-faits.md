# Tableau des faits — os-sys

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le module parle au système d'exploitation (dossier courant, variables du système). | `python-doc-os` | f5 | Return a string representing the current working directory. | 29% |
| | |  | f6 | The following names have currently been registered: 'posix', 'nt', 'java'. | 29% |
| 2 | Le module parle à l'interpréteur Python lui-même (arguments reçus, version, plateforme, arrêt du script). | `python-doc-sys` | f8 | A string containing the version number of the Python interpreter plus additional information on the build number and compiler used. This string is displayed when the interactive interpreter is started. Do not extract ve… | 33% |
| | |  | f7 | The list of command line arguments passed to a Python script. argv[0] is the script name (it is operating system dependent whether this is a full pathname or not). If the command was executed using the -c command line o… | 25% |
| 3 | La fonction (*get current working directory*) renvoie ce dossier sous forme de chaîne de caractères. | `python-doc-os` | f5 | Return a string representing the current working directory. | 64% |
| | |  | f4 | Return the value of the environment variable key as a string if it exists, or default if it doesn’t. | 36% |
| 4 | En revanche, modifier directement dans ton script reste visible pour la suite de ton programme. | `python-doc-os` | f2 | This mapping is captured the first time the os module is imported, typically during Python startup as part of processing site.py. Changes to the environment made after this time are not reflected in os.environ, except f… | 12% |
| | |  | f1 | A mapping object where keys and values are strings that represent the process environment. | 0% |
| 5 | Écrire sous Windows crée en réalité la clé . | `python-doc-os` | f3 | On Windows, the keys are converted to uppercase. This also applies when getting, setting, or deleting an item. | 33% |
| | |  | f4 | Return the value of the environment variable key as a string if it exists, or default if it doesn’t. | 17% |
| 6 | Cette fonction renvoie la valeur de la variable si elle existe, ou la valeur par défaut sinon ( par défaut). | `python-doc-os` | f4 | Return the value of the environment variable key as a string if it exists, or default if it doesn’t. | 71% |
| | |  | f5 | Return a string representing the current working directory. | 14% |
| 7 | En mode interactif sans fichier, vaut la chaîne vide . | `python-doc-sys` | f8 | A string containing the version number of the Python interpreter plus additional information on the build number and compiler used. This string is displayed when the interactive interpreter is started. Do not extract ve… | 17% |
| | |  | f10 | A string containing a platform identifier. | 17% |
| 8 | - donne la grande famille du système d'exploitation : sur Linux, macOS et WSL, ou sur Windows natif. | `python-doc-os` | f3 | On Windows, the keys are converted to uppercase. This also applies when getting, setting, or deleting an item. | 10% |
| | |  | f6 | The following names have currently been registered: 'posix', 'nt', 'java'. | 10% |
| 9 | - donne une information plus fine : sous Linux (y compris dans Ubuntu sous WSL), sous Windows natif (même en 64 bits), sous macOS. | `python-doc-os` | f3 | On Windows, the keys are converted to uppercase. This also applies when getting, setting, or deleting an item. | 15% |
| | |  | f4 | Return the value of the environment variable key as a string if it exists, or default if it doesn’t. | 8% |
| 10 | - donne une information plus fine : sous Linux (y compris dans Ubuntu sous WSL), sous Windows natif (même en 64 bits), sous macOS. | `python-doc-sys` | f8 | A string containing the version number of the Python interpreter plus additional information on the build number and compiler used. This string is displayed when the interactive interpreter is started. Do not extract ve… | 8% |
| | |  | f7 | The list of command line arguments passed to a Python script. argv[0] is the script name (it is operating system dependent whether this is a full pathname or not). If the command was executed using the -c command line o… | 0% |
| 11 | - contient une chaîne lisible avec la version de Python et des détails de compilation. | `python-doc-sys` | f8 | A string containing the version number of the Python interpreter plus additional information on the build number and compiler used. This string is displayed when the interactive interpreter is started. Do not extract ve… | 57% |
| | |  | f7 | The list of command line arguments passed to a Python script. argv[0] is the script name (it is operating system dependent whether this is a full pathname or not). If the command was executed using the -c command line o… | 14% |
| 12 | Tu peux comparer ce tuple directement, comme , ou lire . | `python-doc-sys` | f9 | A tuple containing the five components of the version number: major, minor, micro, releaselevel, and serial. | 17% |
| | |  | f12 | If it is an integer, zero is considered “successful termination” and any nonzero value is considered “abnormal termination” by shells and the like. Most systems require it to be in the range 0–127, and produce undefined… | 17% |
| 13 | L'interpréteur envoie ses propres messages d'erreur vers un second flux : **stderr** ( , la sortie d'erreur standard). | `python-doc-sys` | f14 | stdout is used for the output of print() and expression statements and for the prompts of input(); The interpreter’s own prompts and its error messages go to stderr. | 36% |
| | |  | f11 | Raise a SystemExit exception, signaling an intention to exit the interpreter. | 18% |
| 14 | Sous Unix, le code sert souvent aux erreurs de syntaxe de commande et aux autres erreurs. | `python-doc-sys` | f7 | The list of command line arguments passed to a Python script. argv[0] is the script name (it is operating system dependent whether this is a full pathname or not). If the command was executed using the -c command line o… | 11% |
| | |  | f8 | A string containing the version number of the Python interpreter plus additional information on the build number and compiler used. This string is displayed when the interactive interpreter is started. Do not extract ve… | 11% |
| 15 | Techniquement, lève l'exception . | `python-doc-sys` | f11 | Raise a SystemExit exception, signaling an intention to exit the interpreter. | 67% |
| | |  | f13 | Since exit() ultimately “only” raises an exception, it will only exit the process when called from the main thread, and the exception is not intercepted. Cleanup actions specified by finally clauses of try statements ar… | 33% |
| 16 | Les blocs et les gestionnaires s'exécutent pourtant bien avant l'arrêt. | `python-doc-sys` | f13 | Since exit() ultimately “only” raises an exception, it will only exit the process when called from the main thread, and the exception is not intercepted. Cleanup actions specified by finally clauses of try statements ar… | 43% |
| | |  | f11 | Raise a SystemExit exception, signaling an intention to exit the interpreter. | 14% |

## Termes en gras absents du glossaire

- variable d'environnement
- stderr
- code de sortie

## Sorties de commande sans date de relevé

- aucune
