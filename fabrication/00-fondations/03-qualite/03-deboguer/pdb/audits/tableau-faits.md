# Tableau des faits — pdb

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### L'idée : poser des questions à un programme arrêté Python est livré avec un débogueur qui se commande au clavier : **pdb** (*Python debugger*). | `python-pdb` | f1 | The module pdb defines an interactive source code debugger for Python programs. | 33% |
| | |  | f15 | Quit from the debugger. The program being executed is aborted. | 25% |
| 2 | Cette invite veut dire « j'attends ta commande ». | `python-pdb` | f2 | at the location you want to break into the debugger, and then run the program. | 20% |
| | |  | f5 | Entering a blank line repeats the last command entered. | 20% |
| 3 | Avec Python 3.12, celui d'Ubuntu 24.04, pdb s'arrête une ligne plus loin. | `python-pdb` | f19 | set_trace() will enter the debugger immediately, rather than on the next line of code to be executed. | 43% |
| | |  | f1 | The module pdb defines an interactive source code debugger for Python programs. | 29% |
| 4 | Python 3.14 demande d'abord : réponds . | `python-pdb` | f1 | The module pdb defines an interactive source code debugger for Python programs. | 25% |
| | |  | f16 | When invoked as a module, pdb will automatically enter post-mortem debugging if the program being debugged exits abnormally. | 25% |
| 5 | ### Les commandes utiles Pour celles-ci, une lettre suffit : \| Commande \| Nom entier \| Effet \| \| --- \| --- \| --- \| \| \| *print* \| affiche la valeur de \| \| \| *next* \| exécute la ligne, sans entrer dans les … | `python-pdb` | f7 | step stops inside a called function, while next executes called functions at (nearly) full speed, only stopping at the next line in the current function. | 16% |
| | |  | f9 | Without arguments, list 11 lines around the current line or continue the previous listing. | 12% |
| 6 | C'est prévu. | `python-pdb` | f1 | The module pdb defines an interactive source code debugger for Python programs. | 0% |
| | |  | f2 | at the location you want to break into the debugger, and then run the program. | 0% |
| 7 | Il s'ouvre à l'endroit de l'erreur, avec les valeurs du moment. | `python-pdb` | f2 | at the location you want to break into the debugger, and then run the program. | 20% |
| | |  | f1 | The module pdb defines an interactive source code debugger for Python programs. | 0% |
| 8 | ### Depuis un test pytest fait la même chose avec : il ouvre pdb à chaque test qui échoue. | `pytest-failures` | f21 | This will invoke the Python debugger on every failure (or KeyboardInterrupt). | 40% |
| | |  | f22 | Pytest supports the use of breakpoint() with the following behaviours: | 10% |
| 9 | À , elle rend sans effet : C'est un dépannage : retire quand même la ligne. | `python-sys` | f23 | If that is set to "0" then this function returns immediately; i.e. it is a no-op. | 0% |

## Termes en gras absents du glossaire

- copie
- Ce programme contient un bug.
- sous
- envoi
- sortir
- quel
- pourquoi
- première

## Sorties de commande sans date de relevé

- aucune
