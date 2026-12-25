# Tableau des faits — executer-script

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Par défaut, Python lit les fichiers sources en UTF-8, un format qui gère les accents. | `python-interpreter` | f4 | By default, Python source files are treated as encoded in UTF-8. | 56% |
| | |  | f1 | when called with a file name argument or with a file as standard input, it reads and executes a script from that file. | 22% |
| 2 | Tu peux aussi activer Auto Save dans le menu File de VS Code. | `vscode-codebasics` | f13 | However, it's easy to turn on Auto Save, which will save your changes after a configured delay or when focus leaves the editor. With this option turned on, there is no need to explicitly save the file. The easiest way t… | 75% |
| | |  | f11 | By default, VS Code requires an explicit action to save your changes to disk, ⌘S (Windows, Linux Ctrl+S). | 25% |
| 3 | Sous Windows natif, tu peux aussi utiliser si le lanceur est installé. | `python-interpreter` | f6 | If you have the py.exe launcher installed, you can use the py command. | 50% |
| | |  | f5 | On Unix, the Python 3.x interpreter is by default not installed with the executable named python, so that it does not conflict with a simultaneously installed Python 2.x executable. | 25% |
| 4 | Quand l'interpréteur Python reçoit un nom de fichier en argument, il lit ce fichier et exécute son script. | `python-interpreter` | f1 | when called with a file name argument or with a file as standard input, it reads and executes a script from that file. | 100% |
| | |  | f3 | When a script file is used, it is sometimes useful to be able to run the script and enter interactive mode afterwards. This can be done by passing -i before the script. | 30% |
| 5 | Lecture du fichier.** L'interpréteur ouvre dans ton dossier de travail et lit tout son contenu. | `python-interpreter` | f1 | when called with a file name argument or with a file as standard input, it reads and executes a script from that file. | 44% |
| | |  | f3 | When a script file is used, it is sometimes useful to be able to run the script and enter interactive mode afterwards. This can be done by passing -i before the script. | 11% |
| 6 | Vérification globale de la syntaxe.** Python distingue deux grandes familles d'erreurs : les erreurs de syntaxe et les exceptions. | `python-errors` | f8 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 73% |
| | |  | f9 | Even if a statement or expression is syntactically correct, it may cause an error when an attempt is made to execute it. Errors detected during execution are called exceptions | 9% |
| 7 | Une ligne bien écrite peut quand même échouer pendant l'exécution : c'est une **exception** (*exception*), comme . | `python-errors` | f9 | Even if a statement or expression is syntactically correct, it may cause an error when an attempt is made to execute it. Errors detected during execution are called exceptions | 42% |
| | |  | f8 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 17% |
| 8 | Ce raccourci envoie une interruption utilisateur, qui lève l'exception et arrête le script. | `python-errors` | f10 | note that a user-generated interruption is signalled by raising the KeyboardInterrupt exception. | 38% |
| | |  | f8 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 0% |
| 9 | Selon PEP 8 (le guide de style officiel de Python), les noms de modules suivent cette règle. | `pep-8` | f14 | Modules should have short, all-lowercase names. Underscores can be used in the module name if it improves readability. | 50% |
| 10 | PEP 8 autorise le tiret bas pour la lisibilité. | `pep-8` | f14 | Modules should have short, all-lowercase names. Underscores can be used in the module name if it improves readability. | 60% |
| 11 | Pour ses identifiants (dont les noms de modules importés), la bibliothèque standard n'utilise que des caractères ASCII, c'est-à-dire sans accents, pour rester portable. | `python-interpreter` | f7 | although the standard library only uses ASCII characters for identifiers, a convention that any portable code should follow. | 47% |
| | |  | f1 | when called with a file name argument or with a file as standard input, it reads and executes a script from that file. | 7% |
| 12 | L'option lance une instruction Python directement depuis le terminal. | `python-interpreter` | f2 | A second way of starting the interpreter is python -c command [arg] ..., which executes the statement(s) in command | 43% |
| | |  | f1 | when called with a file name argument or with a file as standard input, it reads and executes a script from that file. | 14% |
| 13 | Par exemple : On entoure l'instruction de guillemets doubles pour que le shell ne découpe pas les espaces. | `python-interpreter` | f15 | Since Python statements often contain spaces or other characters that are special to the shell, it is usually advised to quote command in its entirety. | 38% |
| | |  | f1 | when called with a file name argument or with a file as standard input, it reads and executes a script from that file. | 0% |
| 14 | En tapant , Python exécute le script, puis ouvre aussitôt le mode interactif. | `python-interpreter` | f3 | When a script file is used, it is sometimes useful to be able to run the script and enter interactive mode afterwards. This can be done by passing -i before the script. | 67% |
| | |  | f1 | when called with a file name argument or with a file as standard input, it reads and executes a script from that file. | 33% |
| 15 | Un point rond est encore visible à côté du nom dans l'onglet de VS Code. | `vscode-codebasics` | f12 | When an editor has unsaved changes, a dot indicator is displayed in the editor tab, and the Explorer view shows a badge indicating the number of unsaved files. | 38% |
| | |  | f11 | By default, VS Code requires an explicit action to save your changes to disk, ⌘S (Windows, Linux Ctrl+S). | 12% |
| 16 | **Cause** : sous Ubuntu (WSL) ou Linux, la commande s'appelle tant que ton environnement virtuel n'est pas activé. | `python-interpreter` | f5 | On Unix, the Python 3.x interpreter is by default not installed with the executable named python, so that it does not conflict with a simultaneously installed Python 2.x executable. | 33% |
| | |  | f6 | If you have the py.exe launcher installed, you can use the py command. | 17% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- lecon.mdx:56
- lecon.mdx:118
