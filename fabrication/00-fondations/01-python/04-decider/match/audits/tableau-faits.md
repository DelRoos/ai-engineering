# Tableau des faits — match

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python propose une structure plus nette pour ce besoin : l'instruction . | `python-tutorial-controlflow` | f2 | A match statement takes an expression and compares its value to successive patterns given as one or more case blocks. | 17% |
| | |  | f9 | We can add an if clause to a pattern, known as a “guard”. If the guard is false, match goes on to try the next case block. | 17% |
| 2 | Elle est apparue dans Python 3.10 pour faire du **pattern matching** (en français : filtrage par motif). | `python-reference-compound` | f1 | Added in version 3.10. The match statement is used for pattern matching. | 62% |
| | |  | f11 | Check that the pattern in the case block succeeded. If the pattern failed, the guard is not evaluated and the next case block is checked. | 38% |
| 3 | ### Comment fonctionne match et case L'instruction prend une expression appelée sujet, puis compare sa valeur à des motifs placés dans des blocs . | `python-tutorial-controlflow` | f2 | A match statement takes an expression and compares its value to successive patterns given as one or more case blocks. | 60% |
| | |  | f9 | We can add an if clause to a pattern, known as a “guard”. If the guard is false, match goes on to try the next case block. | 20% |
| 4 | ### Comment fonctionne match et case L'instruction prend une expression appelée sujet, puis compare sa valeur à des motifs placés dans des blocs . | `python-reference-compound` | f1 | Added in version 3.10. The match statement is used for pattern matching. | 13% |
| | |  | f4 | The match and case keywords are soft keywords. | 13% |
| 5 | Il teste ensuite les motifs de haut en bas, l'un après l'autre. | `python-tutorial-controlflow` | f2 | A match statement takes an expression and compares its value to successive patterns given as one or more case blocks. | 12% |
| | |  | f7 | You can combine several literals in a single pattern using \| (“or”): | 12% |
| 6 | Dès qu'un motif correspond au sujet, Python exécute le bloc de ce et s'arrête là. | `python-tutorial-controlflow` | f9 | We can add an if clause to a pattern, known as a “guard”. If the guard is false, match goes on to try the next case block. | 44% |
| | |  | f3 | Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed. | 22% |
| 7 | Si aucun motif ne correspond, Python n'exécute aucune branche et poursuit le script après le . | `python-tutorial-controlflow` | f3 | Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed. | 50% |
| | |  | f9 | We can add an if clause to a pattern, known as a “guard”. If the guard is false, match goes on to try the next case block. | 40% |
| 8 | Pour la plupart des valeurs fixes (nombres, chaînes de caractères), il teste l'égalité avec . | `python-tutorial-controlflow` | f8 | Most literals are compared by equality, however the singletons True, False and None are compared by identity. | 12% |
| | |  | f2 | A match statement takes an expression and compares its value to successive patterns given as one or more case blocks. | 0% |
| 9 | Pour les valeurs uniques , et , il compare l'identité avec . | `python-tutorial-controlflow` | f2 | A match statement takes an expression and compares its value to successive patterns given as one or more case blocks. | 25% |
| | |  | f3 | Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed. | 0% |
| 10 | Les mots et sont des **mots-clés contextuels** (*soft keywords*). | `python-reference-compound` | f4 | The match and case keywords are soft keywords. | 100% |
| | |  | f1 | Added in version 3.10. The match statement is used for pattern matching. | 0% |
| 11 | En Python, sans cas par défaut à la fin, le bloc reste totalement silencieux quand aucun ne correspond. | `python-tutorial-controlflow` | f3 | Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed. | 27% |
| | |  | f9 | We can add an if clause to a pattern, known as a “guard”. If the guard is false, match goes on to try the next case block. | 27% |
| 12 | Pour cela, combine plusieurs valeurs dans un avec la barre verticale . | `python-tutorial-controlflow` | f7 | You can combine several literals in a single pattern using \| (“or”): | 67% |
| | |  | f2 | A match statement takes an expression and compares its value to successive patterns given as one or more case blocks. | 17% |
| 13 | Ce symbole se lit « ou ». | `python-tutorial-controlflow` | f2 | A match statement takes an expression and compares its value to successive patterns given as one or more case blocks. | 0% |
| | |  | f3 | Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed. | 0% |
| 14 | Le tiret bas joue le rôle d'un motif générique. | `python-reference-compound` | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 57% |
| | |  | f1 | Added in version 3.10. The match statement is used for pattern matching. | 14% |
| 15 | Il réussit toujours, quelle que soit la valeur du sujet. | `python-reference-compound` | f10 | A capture pattern binds the subject value to a name. | 67% |
| | |  | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 33% |
| 16 | Contrairement à une variable normale, n'enregistre rien et ne crée aucune variable. | `python-reference-compound` | f10 | A capture pattern binds the subject value to a name. | 14% |
| | |  | f1 | Added in version 3.10. The match statement is used for pattern matching. | 0% |
| 17 | Une instruction accepte au plus un bloc qui réussit à tous les coups. | `python-reference-compound` | f6 | An irrefutable case block is a match-all case block. A match statement may have at most one irrefutable case block, and it must be last. | 33% |
| | |  | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 17% |
| 18 | Ce bloc doit obligatoirement se trouver tout en dernier. | `python-reference-compound` | f6 | An irrefutable case block is a match-all case block. A match statement may have at most one irrefutable case block, and it must be last. | 50% |
| | |  | f11 | Check that the pattern in the case block succeeded. If the pattern failed, the guard is not evaluated and the next case block is checked. | 17% |
| 19 | Tu peux alors ajouter une **garde** (*guard*), c'est-à-dire un placé juste après le motif, avant les deux-points. | `python-tutorial-controlflow` | f9 | We can add an if clause to a pattern, known as a “guard”. If the guard is false, match goes on to try the next case block. | 36% |
| | |  | f3 | Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed. | 7% |
| 20 | Il vérifie d'abord le motif. | `python-reference-compound` | f1 | Added in version 3.10. The match statement is used for pattern matching. | 33% |
| | |  | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 33% |
| 21 | Si le motif échoue, Python ignore complètement la garde et passe au suivant. | `python-reference-compound` | f11 | Check that the pattern in the case block succeeded. If the pattern failed, the guard is not evaluated and the next case block is checked. | 75% |
| | |  | f1 | Added in version 3.10. The match statement is used for pattern matching. | 25% |
| 22 | Si le motif réussit, Python évalue la condition après . | `python-reference-compound` | f1 | Added in version 3.10. The match statement is used for pattern matching. | 33% |
| | |  | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 33% |
| 23 | Si la garde est vraie, le bloc s'exécute. | `python-reference-compound` | f6 | An irrefutable case block is a match-all case block. A match statement may have at most one irrefutable case block, and it must be last. | 50% |
| | |  | f11 | Check that the pattern in the case block succeeded. If the pattern failed, the guard is not evaluated and the next case block is checked. | 50% |
| 24 | Si la garde est fausse, Python ne s'arrête pas là : il continue à tester les blocs suivants. | `python-tutorial-controlflow` | f9 | We can add an if clause to a pattern, known as a “guard”. If the guard is false, match goes on to try the next case block. | 38% |
| | |  | f2 | A match statement takes an expression and compares its value to successive patterns given as one or more case blocks. | 12% |
| 25 | Si la garde est fausse, Python ne s'arrête pas là : il continue à tester les blocs suivants. | `python-reference-compound` | f11 | Check that the pattern in the case block succeeded. If the pattern failed, the guard is not evaluated and the next case block is checked. | 25% |
| | |  | f1 | Added in version 3.10. The match statement is used for pattern matching. | 12% |
| 26 | En dehors de , et , un nom simple sans guillemets ni point n'est pas comparé. | `python-reference-compound` | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 14% |
| | |  | f10 | A capture pattern binds the subject value to a name. | 14% |
| 27 | S'il diffère de , c'est un motif de capture. | `python-reference-compound` | f10 | A capture pattern binds the subject value to a name. | 40% |
| | |  | f1 | Added in version 3.10. The match statement is used for pattern matching. | 20% |
| 28 | Il réussit toujours et range le sujet dans cette variable. | `python-reference-compound` | f10 | A capture pattern binds the subject value to a name. | 80% |
| | |  | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 40% |
| 29 | Utilise pour comparer une valeur à des constantes connues ( , , ). | `python-tutorial-controlflow` | f2 | A match statement takes an expression and compares its value to successive patterns given as one or more case blocks. | 20% |
| | |  | f3 | Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed. | 0% |
| 30 | Le motif correspond à tout. | `python-reference-compound` | f1 | Added in version 3.10. The match statement is used for pattern matching. | 33% |
| | |  | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 33% |
| 31 | Comme Python s'arrête au premier valide, le situé en dessous ne pourrait jamais être atteint. | `python-tutorial-controlflow` | f3 | Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed. | 9% |
| | |  | f9 | We can add an if clause to a pattern, known as a “guard”. If the guard is false, match goes on to try the next case block. | 9% |
| 32 | Comme Python s'arrête au premier valide, le situé en dessous ne pourrait jamais être atteint. | `python-reference-compound` | f6 | An irrefutable case block is a match-all case block. A match statement may have at most one irrefutable case block, and it must be last. | 18% |
| | |  | f1 | Added in version 3.10. The match statement is used for pattern matching. | 9% |
| 33 | Place toujours en toute dernière position. | `python-reference-compound` | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 20% |
| | |  | f10 | A capture pattern binds the subject value to a name. | 20% |
| 34 | Il a traité comme une variable réceptrice. | `python-reference-compound` | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 25% |
| | |  | f6 | An irrefutable case block is a match-all case block. A match statement may have at most one irrefutable case block, and it must be last. | 25% |
| 35 | #### À retenir - (Python 3.10+) compare un sujet de haut en bas et n'exécute que le premier qui correspond. | `python-tutorial-controlflow` | f3 | Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed. | 22% |
| | |  | f9 | We can add an if clause to a pattern, known as a “guard”. If the guard is false, match goes on to try the next case block. | 22% |
| 36 | #### À retenir - (Python 3.10+) compare un sujet de haut en bas et n'exécute que le premier qui correspond. | `python-reference-compound` | f1 | Added in version 3.10. The match statement is used for pattern matching. | 11% |
| | |  | f4 | The match and case keywords are soft keywords. | 11% |
| 37 | - La barre regroupe plusieurs valeurs dans un . | `python-tutorial-controlflow` | f7 | You can combine several literals in a single pattern using \| (“or”): | 50% |
| | |  | f2 | A match statement takes an expression and compares its value to successive patterns given as one or more case blocks. | 25% |
| 38 | gère le cas par défaut tout à la fin. | `python-reference-compound` | f1 | Added in version 3.10. The match statement is used for pattern matching. | 0% |
| | |  | f4 | The match and case keywords are soft keywords. | 0% |
| 39 | - Une garde ( ) ajoute un test booléen vérifié seulement si le motif correspond. | `python-tutorial-controlflow` | f9 | We can add an if clause to a pattern, known as a “guard”. If the guard is false, match goes on to try the next case block. | 38% |
| | |  | f3 | Only the first pattern that matches gets executed and it can also extract components (sequence elements or object attributes) from the value into variables. If no case matches, none of the branches is executed. | 25% |
| 40 | - Une garde ( ) ajoute un test booléen vérifié seulement si le motif correspond. | `python-reference-compound` | f11 | Check that the pattern in the case block succeeded. If the pattern failed, the guard is not evaluated and the next case block is checked. | 25% |
| | |  | f1 | Added in version 3.10. The match statement is used for pattern matching. | 12% |
| 41 | - Un nom de variable nu (autre que ) capture le sujet au lieu de tester une égalité. | `python-reference-compound` | f10 | A capture pattern binds the subject value to a name. | 62% |
| | |  | f5 | A wildcard pattern always succeeds (matches anything) and binds no name. | 12% |

## Termes en gras absents du glossaire

- pattern matching
- mots-clés contextuels
- garde

## Sorties de commande sans date de relevé

- aucune
