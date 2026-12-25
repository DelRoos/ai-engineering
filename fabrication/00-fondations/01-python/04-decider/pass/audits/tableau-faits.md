# Tableau des faits — pass

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elle comprend un en-tête terminé par deux-points ( ), suivi d'un bloc appelé une suite. | `python-compound-stmts` | f6 | A suite is a group of statements controlled by a clause. A suite can be one or more semicolon-separated simple statements on the same line as the header, following the header’s colon, or it can be one or more indented s… | 60% |
| 2 | La règle de syntaxe est stricte : cette suite doit contenir au moins une instruction valide. | `python-compound-stmts` | f6 | A suite is a group of statements controlled by a clause. A suite can be one or more semicolon-separated simple statements on the same line as the header, following the header’s colon, or it can be one or more indented s… | 22% |
| 3 | En revanche, c'est une opération nulle : quand Python l'exécute, il ne se passe rien. | `python-simple-stmts` | f2 | pass is a null operation — when it is executed, nothing happens. | 44% |
| 4 | Python lit , valide la structure du bloc, puis l'ignore silencieusement. | `python-tutorial-controlflow` | f4 | The pass is silently ignored: | 12% |
| | |  | f5 | For this last case, many people use the ellipsis literal ... instead of pass. This use has no special meaning to Python, and is not part of the language definition (you could use any constant expression here), but ... i… | 12% |
| 5 | Il trouve , n'effectue aucun calcul, n'affiche rien et ne modifie aucune variable. | `python-simple-stmts` | f2 | pass is a null operation — when it is executed, nothing happens. | 11% |
| 6 | Note bien que Python accepte techniquement d'écrire sur une seule ligne. | `python-compound-stmts` | f6 | A suite is a group of statements controlled by a clause. A suite can be one or more semicolon-separated simple statements on the same line as the header, following the header’s colon, or it can be one or more indented s… | 0% |
| 7 | En Python, ne consomme aucun calcul utile et laisse toutes tes variables intactes. | `python-simple-stmts` | f2 | pass is a null operation — when it is executed, nothing happens. | 0% |
| 8 | Son effet à l'exécution est totalement nul. | `python-simple-stmts` | f2 | pass is a null operation — when it is executed, nothing happens. | 0% |
| 9 | ### Deux usages précis de pass Dans la pratique, tu vas utiliser dans deux situations bien précises. | `python-tutorial-controlflow` | f1 | The pass statement does nothing. It can be used when a statement is required syntactically but the program requires no action. | 10% |
| | |  | f3 | Another place pass can be used is as a place-holder for a function or conditional body when you are working on new code, allowing you to keep thinking at a more abstract level. | 10% |
| 10 | Tu dessines d'abord les grandes branches de ton programme pour poser la logique générale. | `python-tutorial-controlflow` | f1 | The pass statement does nothing. It can be used when a statement is required syntactically but the program requires no action. | 12% |
| | |  | f3 | Another place pass can be used is as a place-holder for a function or conditional body when you are working on new code, allowing you to keep thinking at a more abstract level. | 0% |
| 11 | Tu peux ainsi tester les branches déjà terminées sans déclencher d'erreur de syntaxe. | `python-tutorial-controlflow` | f1 | The pass statement does nothing. It can be used when a statement is required syntactically but the program requires no action. | 11% |
| | |  | f3 | Another place pass can be used is as a place-holder for a function or conditional body when you are working on new code, allowing you to keep thinking at a more abstract level. | 0% |
| 12 | Parfois, un programme ne doit rien faire dans un cas précis, alors que Python exige une instruction. | `python-tutorial-controlflow` | f1 | The pass statement does nothing. It can be used when a statement is required syntactically but the program requires no action. | 36% |
| | |  | f5 | For this last case, many people use the ellipsis literal ... instead of pass. This use has no special meaning to Python, and is not part of the language definition (you could use any constant expression here), but ... i… | 9% |
| 13 | » Tu verras plus tard que sert aussi pour préparer une boucle ou une fonction. | `python-tutorial-controlflow` | f3 | Another place pass can be used is as a place-holder for a function or conditional body when you are working on new code, allowing you to keep thinking at a more abstract level. | 29% |
| | |  | f1 | The pass statement does nothing. It can be used when a statement is required syntactically but the program requires no action. | 0% |
| 14 | Dans du code écrit par d'autres développeurs, tu croiseras parfois trois points ( ) à la place de . | `python-tutorial-controlflow` | f3 | Another place pass can be used is as a place-holder for a function or conditional body when you are working on new code, allowing you to keep thinking at a more abstract level. | 22% |
| | |  | f5 | For this last case, many people use the ellipsis literal ... instead of pass. This use has no special meaning to Python, and is not part of the language definition (you could use any constant expression here), but ... i… | 11% |
| 15 | Cette écriture avec est une simple convention sans sens particulier pour Python. | `python-tutorial-controlflow` | f5 | For this last case, many people use the ellipsis literal ... instead of pass. This use has no special meaning to Python, and is not part of the language definition (you could use any constant expression here), but ... i… | 50% |
| | |  | f1 | The pass statement does nothing. It can be used when a statement is required syntactically but the program requires no action. | 0% |
| 16 | #### À retenir - En Python, chaque bloc ouvert par doit contenir au moins une instruction indentée. | `python-compound-stmts` | f6 | A suite is a group of statements controlled by a clause. A suite can be one or more semicolon-separated simple statements on the same line as the header, following the header’s colon, or it can be one or more indented s… | 20% |
| 17 | - est une opération nulle : Python l'exécute sans rien faire et passe à la ligne suivante. | `python-simple-stmts` | f2 | pass is a null operation — when it is executed, nothing happens. | 44% |
| 18 | - sert de placeholder pendant le développement ou à montrer qu'une branche ne doit rien faire. | `python-tutorial-controlflow` | f3 | Another place pass can be used is as a place-holder for a function or conditional body when you are working on new code, allowing you to keep thinking at a more abstract level. | 30% |
| | |  | f1 | The pass statement does nothing. It can be used when a statement is required syntactically but the program requires no action. | 20% |

## Termes en gras absents du glossaire

- pass
- placeholder

## Sorties de commande sans date de relevé

- aucune
