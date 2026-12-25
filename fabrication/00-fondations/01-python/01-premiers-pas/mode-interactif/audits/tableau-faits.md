# Tableau des faits — mode-interactif

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Sous Windows natif, tu peux aussi taper si le lanceur est installé. | `python-interpreter` | f7 | If you have the py.exe launcher installed, you can use the py command. | 50% |
| | |  | f4 | Typing an end-of-file character (Control-D on Unix, Control-Z on Windows) at the primary prompt causes the interpreter to exit with a zero exit status. If that doesn’t work, you can exit the interpreter by typing the fo… | 25% |
| 2 | C'est l'invite principale du mode interactif. | `python-interpreter` | f2 | In this mode it prompts for the next command with the primary prompt, usually three greater-than signs (>>>); for continuation lines it prompts with the secondary prompt, by default three dots (...). | 80% |
| | |  | f1 | When commands are read from a tty, the interpreter is said to be in interactive mode. | 40% |
| 3 | Le mode interactif Python, lui, te laisse rappeler tes lignes précédentes grâce à son historique. | `python-interpreter` | f2 | In this mode it prompts for the next command with the primary prompt, usually three greater-than signs (>>>); for continuation lines it prompts with the secondary prompt, by default three dots (...). | 30% |
| | |  | f1 | When commands are read from a tty, the interpreter is said to be in interactive mode. | 20% |
| 4 | Lire (Read)** : Python affiche et attend que tu tapes une expression puis Entrée. | `python-interpreter` | f1 | When commands are read from a tty, the interpreter is said to be in interactive mode. | 11% |
| | |  | f3 | The interpreter prints a welcome message stating its version number and a copyright notice before printing the first prompt: | 11% |
| 5 | Évaluer (Eval)** : dès que tu valides, Python calcule la valeur de ton expression. | `python-introduction` | f8 | The interpreter acts as a simple calculator: you can type an expression into it and it will write the value. | 25% |
| | |  | f9 | Expression syntax is straightforward: the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 12% |
| 6 | Dans les exemples en mode interactif, les lignes sans invite ( ni ) représentent la sortie de Python. | `python-introduction` | f13 | lines that do not begin with a prompt are output from the interpreter. | 50% |
| | |  | f11 | In interactive mode, the last printed expression is assigned to the variable _. | 25% |
| 7 | Il affiche l'invite secondaire (trois points) pour te montrer qu'il attend la suite. | `python-interpreter` | f2 | In this mode it prompts for the next command with the primary prompt, usually three greater-than signs (>>>); for continuation lines it prompts with the secondary prompt, by default three dots (...). | 22% |
| | |  | f3 | The interpreter prints a welcome message stating its version number and a copyright notice before printing the first prompt: | 11% |
| 8 | ### Utiliser Python comme calculatrice En mode interactif, Python fonctionne comme une calculatrice de bureau. | `python-introduction` | f8 | The interpreter acts as a simple calculator: you can type an expression into it and it will write the value. | 25% |
| | |  | f11 | In interactive mode, the last printed expression is assigned to the variable _. | 25% |
| 9 | Quatre signes couvrent les calculs de base : - pour l'addition ( ) ; - pour la soustraction ( ) ; - pour la multiplication ( , jamais la lettre ) ; - pour la division ( ). | `python-introduction` | f9 | Expression syntax is straightforward: the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 18% |
| | |  | f10 | Division (/) always returns a float. | 9% |
| 10 | Les parenthèses servent à grouper les calculs, exactement comme en mathématiques. | `python-introduction` | f9 | Expression syntax is straightforward: the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 57% |
| | |  | f8 | The interpreter acts as a simple calculator: you can type an expression into it and it will write the value. | 14% |
| 11 | En Python, la division classique renvoie toujours un nombre décimal ( ), même quand ça tombe juste. | `python-introduction` | f10 | Division (/) always returns a float. | 55% |
| | |  | f8 | The interpreter acts as a simple calculator: you can type an expression into it and it will write the value. | 0% |
| 12 | En mode interactif, Python range automatiquement le dernier résultat affiché dans un nom spécial : le tiret bas . | `python-introduction` | f11 | In interactive mode, the last printed expression is assigned to the variable _. | 33% |
| | |  | f8 | The interpreter acts as a simple calculator: you can type an expression into it and it will write the value. | 0% |
| 13 | Ne lui attribue jamais de valeur avec , sinon tu masques ce raccourci automatique. | `python-introduction` | f12 | This variable should be treated as read-only by the user. Don’t explicitly assign a value to it | 25% |
| | |  | f8 | The interpreter acts as a simple calculator: you can type an expression into it and it will write the value. | 12% |
| 14 | ### Naviguer dans la session et quitter proprement Sur la plupart des systèmes, le mode interactif permet d'éditer une ligne et de rappeler l'historique. | `python-interpreter` | f5 | The interpreter’s line-editing features include interactive editing, history substitution and code completion on most systems. | 31% |
| | |  | f1 | When commands are read from a tty, the interpreter is said to be in interactive mode. | 15% |
| 15 | Deux méthodes fonctionnent : - Tape puis Entrée. | `python-interpreter` | f1 | When commands are read from a tty, the interpreter is said to be in interactive mode. | 0% |
| | |  | f2 | In this mode it prompts for the next command with the primary prompt, usually three greater-than signs (>>>); for continuation lines it prompts with the secondary prompt, by default three dots (...). | 0% |
| 16 | Sous Windows natif, tape suivi d'Entrée. | `python-interpreter` | f4 | Typing an end-of-file character (Control-D on Unix, Control-Z on Windows) at the primary prompt causes the interpreter to exit with a zero exit status. If that doesn’t work, you can exit the interpreter by typing the fo… | 33% |
| | |  | f7 | If you have the py.exe launcher installed, you can use the py command. | 33% |
| 17 | Cela déclenche une interruption utilisateur ( ), annule la saisie et te ramène à . | `python-errors` | f14 | note that a user-generated interruption is signalled by raising the KeyboardInterrupt exception. | 14% |
| 18 | Remarque le sur : la division renvoie toujours un nombre décimal. | `python-introduction` | f10 | Division (/) always returns a float. | 83% |
| | |  | f8 | The interpreter acts as a simple calculator: you can type an expression into it and it will write the value. | 0% |
| 19 | Python attend la fin de ton expression. | `python-interpreter` | f6 | On Unix, the Python 3.x interpreter is by default not installed with the executable named python, so that it does not conflict with a simultaneously installed Python 2.x executable. | 25% |
| | |  | f7 | If you have the py.exe launcher installed, you can use the py command. | 25% |
| 20 | Pour tout annuler, appuie sur et reviens aussitôt à . | `python-errors` | f14 | note that a user-generated interruption is signalled by raising the KeyboardInterrupt exception. | 0% |

## Termes en gras absents du glossaire

- mode interactif
- REPL

## Sorties de commande sans date de relevé

- aucune
