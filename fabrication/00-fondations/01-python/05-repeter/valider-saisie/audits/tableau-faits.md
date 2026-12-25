# Tableau des faits — valider-saisie

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Pourquoi une saisie brute est risquée En Python, la fonction lit une ligne au clavier et retire le saut de ligne final. | `python-functions` | f1 | The function then reads a line from input, converts it to a string (stripping a trailing newline), and returns that. | 50% |
| | |  | f10 | This function executes arbitrary code. Calling it with untrusted user-supplied input will lead to security vulnerabilities. | 17% |
| 2 | Elle renvoie toujours une chaîne de caractères ( ), même quand tu tapes des chiffres. | `python-functions` | f1 | The function then reads a line from input, converts it to a string (stripping a trailing newline), and returns that. | 38% |
| | |  | f5 | If the argument is not a number or if base is given, then it must be a string, bytes, or bytearray instance representing an integer in radix base. | 12% |
| 3 | Dès que le texte ne représente pas un entier valide, échoue. | `python-functions` | f5 | If the argument is not a number or if base is given, then it must be a string, bytes, or bytearray instance representing an integer in radix base. | 33% |
| | |  | f1 | The function then reads a line from input, converts it to a string (stripping a trailing newline), and returns that. | 0% |
| 4 | Tu places la lecture dans une boucle qui recommence tant que la réponse reste invalide. | `python-compound-stmts` | f9 | The while statement is used for repeated execution as long as an expression is true: | 25% |
| 5 | Une boucle répète son bloc tant que sa condition reste vraie. | `python-compound-stmts` | f9 | The while statement is used for repeated execution as long as an expression is true: | 57% |
| 6 | L'instruction permet ensuite de quitter la boucle dès que la saisie est acceptée. | `python-controlflow` | f6 | The break statement breaks out of the innermost enclosing for or while loop: | 38% |
| 7 | Sans argument, cette méthode retire tous les espaces, tabulations et sauts de ligne autour du texte. | `python-stdtypes` | f2 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 20% |
| | |  | f3 | Return True if all characters in the string are digits and there is at least one character, False otherwise. | 20% |
| 8 | **Décider** : si tout est bon, fait sortir de la boucle. | `python-controlflow` | f6 | The break statement breaks out of the innermost enclosing for or while loop: | 33% |
| 9 | Une chaîne vide est évaluée comme fausse par Python dans un ou un . | `python-stdtypes` | f7 | empty sequences and collections: '', (), [], {}, set(), range(0) | 67% |
| | |  | f2 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 17% |
| 10 | Elle renvoie si la chaîne contient au moins un caractère et uniquement des chiffres. | `python-stdtypes` | f3 | Return True if all characters in the string are digits and there is at least one character, False otherwise. | 86% |
| | |  | f2 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 29% |
| 11 | Dans tous les autres cas, elle renvoie . | `python-stdtypes` | f3 | Return True if all characters in the string are digits and there is at least one character, False otherwise. | 50% |
| | |  | f2 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 25% |
| 12 | Ainsi, renvoie car la chaîne est vide. | `python-stdtypes` | f2 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 40% |
| | |  | f3 | Return True if all characters in the string are digits and there is at least one character, False otherwise. | 40% |
| 13 | Ensuite, elle accepte certains caractères spéciaux Unicode comme l'exposant , sur lesquels échoue quand même. | `python-stdtypes` | f4 | Digits include decimal characters and digits that need special handling, such as the compatibility superscript digits. | 33% |
| | |  | f2 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 17% |
| 14 | La fonction exécute du code arbitraire et ouvre une faille de sécurité sur une saisie utilisateur. | `python-functions` | f10 | This function executes arbitrary code. Calling it with untrusted user-supplied input will lead to security vulnerabilities. | 89% |
| | |  | f1 | The function then reads a line from input, converts it to a string (stripping a trailing newline), and returns that. | 22% |
| 15 | Si les trois essais échouent, la clause de la boucle s'exécute et annule l'opération. | `python-compound-stmts` | f9 | The while statement is used for repeated execution as long as an expression is true: | 25% |

## Termes en gras absents du glossaire

- entrée vide
- validation de saisie
- Lire la réponse
- Nettoyer les espaces
- Tester le format et les règles
- Décider
- pourquoi
- quel format
- Symptôme
- Cause
- Correction

## Sorties de commande sans date de relevé

- aucune
