# Tableau des faits — return

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Pour qu'une fonction donne son résultat au code qui l'appelle, tu dois utiliser l'instruction ** **. | `python-doc-simple-stmts` | f1 | return may only occur syntactically nested in a function definition, not within a nested class definition. | 22% |
| | |  | f3 | return leaves the current function call with the expression list (or None) as return value. | 11% |
| 2 | Quand Python exécute , il réalise trois actions précises dans l'ordre : 1. | `python-doc-simple-stmts` | f2 | If an expression list is present, it is evaluated, else None is substituted. | 12% |
| | |  | f1 | return may only occur syntactically nested in a function definition, not within a nested class definition. | 0% |
| 3 | L'instruction ne peut apparaître qu'à l'intérieur d'une définition de fonction . | `python-doc-simple-stmts` | f1 | return may only occur syntactically nested in a function definition, not within a nested class definition. | 100% |
| | |  | f3 | return leaves the current function call with the expression list (or None) as return value. | 12% |
| 4 | Si tu l'écris en dehors d'une fonction, Python rejette le script. | `python-doc-simple-stmts` | f1 | return may only occur syntactically nested in a function definition, not within a nested class definition. | 29% |
| | |  | f2 | If an expression list is present, it is evaluated, else None is substituted. | 14% |
| 5 | Elle rend aussitôt la main au code appelant. | `python-doc-simple-stmts` | f1 | return may only occur syntactically nested in a function definition, not within a nested class definition. | 0% |
| | |  | f2 | If an expression list is present, it is evaluated, else None is substituted. | 0% |
| 6 | Leur rôle est pourtant opposé : - convertit ses arguments en texte et les écrit sur l'écran (le flux de sortie standard). | `python-doc-functions` | f7 | All non-keyword arguments are converted to strings like str() does and written to the stream, separated by sep and followed by end. | 58% |
| 7 | Elle renvoie la valeur brute (un entier, une chaîne, une liste…) au code appelant. | `python-doc-simple-stmts` | f2 | If an expression list is present, it is evaluated, else None is substituted. | 12% |
| | |  | f3 | return leaves the current function call with the expression list (or None) as return value. | 12% |
| 8 | En Python, même une fonction sans renvoie toujours une valeur. | `python-tutorial-controlflow` | f4 | In fact, even functions without a return statement do return a value, albeit a rather boring one. This value is called None (it’s a built-in name). | 33% |
| | |  | f6 | return without an expression argument returns None. Falling off the end of a function also returns None. | 33% |
| 9 | Quand Python atteint la fin du bloc d'une fonction sans avoir croisé , il renvoie automatiquement . | `python-tutorial-controlflow` | f6 | return without an expression argument returns None. Falling off the end of a function also returns None. | 27% |
| | |  | f4 | In fact, even functions without a return statement do return a value, albeit a rather boring one. This value is called None (it’s a built-in name). | 0% |
| 10 | Deux autres situations produisent exactement le même résultat : - Tu écris tout seul, sans aucune expression après lui. | `python-doc-simple-stmts` | f2 | If an expression list is present, it is evaluated, else None is substituted. | 14% |
| | |  | f3 | return leaves the current function call with the expression list (or None) as return value. | 7% |
| 11 | Deux autres situations produisent exactement le même résultat : - Tu écris tout seul, sans aucune expression après lui. | `python-tutorial-controlflow` | f4 | In fact, even functions without a return statement do return a value, albeit a rather boring one. This value is called None (it’s a built-in name). | 7% |
| | |  | f6 | return without an expression argument returns None. Falling off the end of a function also returns None. | 7% |
| 12 | affiche le texte et ne renvoie pas de résultat, puis ta fonction se termine sur . | `python-tutorial-controlflow` | f6 | return without an expression argument returns None. Falling off the end of a function also returns None. | 29% |
| | |  | f4 | In fact, even functions without a return statement do return a value, albeit a rather boring one. This value is called None (it’s a built-in name). | 0% |
| 13 | Dans le mode interactif, Python masque quand c'est le seul résultat d'une ligne. | `python-tutorial-controlflow` | f4 | In fact, even functions without a return statement do return a value, albeit a rather boring one. This value is called None (it’s a built-in name). | 0% |
| | |  | f5 | Writing the value None is normally suppressed by the interpreter if it would be the only value written. You can see it if you really want to using print(): | 0% |
| 14 | Tu peux toutefois voir cette valeur en entourant l'appel avec . | `python-tutorial-controlflow` | f5 | Writing the value None is normally suppressed by the interpreter if it would be the only value written. You can see it if you really want to using print(): | 33% |
| | |  | f4 | In fact, even functions without a return statement do return a value, albeit a rather boring one. This value is called None (it’s a built-in name). | 17% |
| 15 | ### Sortir tôt : le retour anticipé (*early return*) Puisque arrête immédiatement la fonction, tu peux placer plusieurs dans une même fonction. | `python-doc-simple-stmts` | f3 | return leaves the current function call with the expression list (or None) as return value. | 29% |
| | |  | f1 | return may only occur syntactically nested in a function definition, not within a nested class definition. | 14% |
| 16 | Python ne sort pas seulement de la boucle : il quitte immédiatement toute la fonction. | `python-doc-simple-stmts` | f3 | return leaves the current function call with the expression list (or None) as return value. | 38% |
| | |  | f1 | return may only occur syntactically nested in a function definition, not within a nested class definition. | 12% |
| 17 | Une instruction ne renvoie qu'un seul objet à la fois. | `python-doc-simple-stmts` | f1 | return may only occur syntactically nested in a function definition, not within a nested class definition. | 0% |
| | |  | f2 | If an expression list is present, it is evaluated, else None is substituted. | 0% |
| 18 | Python empaquette alors automatiquement ces valeurs dans un **tuple** (*tuple packing*). | `python-tutorial-datastructures` | f8 | the values 12345, 54321 and 'hello!' are packed together in a tuple. The reverse operation is also possible: >>> x, y, z = t This is called, appropriately enough, sequence unpacking | 57% |
| 19 | À l'endroit de l'appel, tu peux déballer ce tuple en plusieurs variables d'un seul coup (*unpacking*). | `python-tutorial-datastructures` | f8 | the values 12345, 54321 and 'hello!' are packed together in a tuple. The reverse operation is also possible: >>> x, y, z = t This is called, appropriately enough, sequence unpacking | 36% |
| 20 | Veille à placer autant de variables à gauche du que de valeurs renvoyées. | `python-tutorial-datastructures` | f8 | the values 12345, 54321 and 'hello!' are packed together in a tuple. The reverse operation is also possible: >>> x, y, z = t This is called, appropriately enough, sequence unpacking | 43% |
| 21 | Le second montre que la fonction a bien renvoyé un tuple . | `python-tutorial-datastructures` | f8 | the values 12345, 54321 and 'hello!' are packed together in a tuple. The reverse operation is also possible: >>> x, y, z = t This is called, appropriately enough, sequence unpacking | 17% |
| 22 | Elle renvoie donc . | `python-tutorial-controlflow` | f6 | return without an expression argument returns None. Falling off the end of a function also returns None. | 50% |
| | |  | f4 | In fact, even functions without a return statement do return a value, albeit a rather boring one. This value is called None (it’s a built-in name). | 0% |
| 23 | Comme quitte immédiatement la fonction, Python ne lit jamais les lignes qui suivent dans ce bloc. | `python-doc-simple-stmts` | f3 | return leaves the current function call with the expression list (or None) as return value. | 40% |
| | |  | f1 | return may only occur syntactically nested in a function definition, not within a nested class definition. | 10% |
| 24 | La fonction s'arrête aussitôt, donc ne s'exécute jamais. | `python-doc-simple-stmts` | f1 | return may only occur syntactically nested in a function definition, not within a nested class definition. | 17% |
| | |  | f3 | return leaves the current function call with the expression list (or None) as return value. | 17% |
| 25 | Une fonction qui atteint sa fin sans renvoie . | `python-tutorial-controlflow` | f6 | return without an expression argument returns None. Falling off the end of a function also returns None. | 75% |
| | |  | f4 | In fact, even functions without a return statement do return a value, albeit a rather boring one. This value is called None (it’s a built-in name). | 0% |

## Termes en gras absents du glossaire

- `return`
- valeur de retour
- early return

## Sorties de commande sans date de relevé

- aucune
