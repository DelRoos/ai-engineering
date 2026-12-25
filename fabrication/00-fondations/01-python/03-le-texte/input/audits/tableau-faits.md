# Tableau des faits — input

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Si cet argument est présent, Python l'affiche dans le terminal *sans retour à la ligne* à la fin. | `python-functions` | f1 | If the prompt argument is present, it is written to standard output without a trailing newline. | 33% |
| | |  | f2 | The function then reads a line from input, converts it to a string (stripping a trailing newline), and returns that. | 11% |
| 2 | La fonction retire automatiquement le caractère de saut de ligne final, puis renvoie le texte lu. | `python-functions` | f2 | The function then reads a line from input, converts it to a string (stripping a trailing newline), and returns that. | 40% |
| | |  | f1 | If the prompt argument is present, it is written to standard output without a trailing newline. | 30% |
| 3 | La fonction renvoie *toujours* une chaîne de caractères de type . | `python-functions` | f2 | The function then reads a line from input, converts it to a string (stripping a trailing newline), and returns that. | 50% |
| | |  | f6 | Return an integer object constructed from a number or a string, or return 0 if no arguments are given. | 50% |
| 4 | Pour calculer, tu dois convertir la saisie avec ou . | `python-functions` | f5 | This function executes arbitrary code. Calling it with untrusted user-supplied input will lead to security vulnerabilities. | 25% |
| | |  | f1 | If the prompt argument is present, it is written to standard output without a trailing newline. | 0% |
| 5 | Cela arrive sous Unix (comme Ubuntu) avec , et sous Windows avec . | `python-tutorial-interpreter` | f9 | Typing an end-of-file character (Control-D on Unix, Control-Z on Windows) at the primary prompt causes the interpreter to exit with a zero exit status. | 43% |
| 6 | Dans ce cas, lève l'exception **EOFError** (erreur de fin de fichier). | `python-exceptions` | f4 | Raised when the input() function hits an end-of-file condition (EOF) without reading any data. | 43% |
| | |  | f8 | Raised when an operation or function receives an argument that has the right type but an inappropriate value, and the situation is not described by a more precise exception such as IndexError. | 0% |
| 7 | Python arrête alors le programme avec une . | `python-exceptions` | f4 | Raised when the input() function hits an end-of-file condition (EOF) without reading any data. | 0% |
| | |  | f8 | Raised when an operation or function receives an argument that has the right type but an inappropriate value, and the situation is not described by a more precise exception such as IndexError. | 0% |
| 8 | La fonction prend une chaîne de caractères et l'exécute comme du code Python arbitraire. | `python-functions` | f2 | The function then reads a line from input, converts it to a string (stripping a trailing newline), and returns that. | 22% |
| | |  | f5 | This function executes arbitrary code. Calling it with untrusted user-supplied input will lead to security vulnerabilities. | 22% |
| 9 | Cela crée une grave faille de sécurité. | `python-functions` | f5 | This function executes arbitrary code. Calling it with untrusted user-supplied input will lead to security vulnerabilities. | 20% |
| | |  | f1 | If the prompt argument is present, it is written to standard output without a trailing newline. | 0% |

## Termes en gras absents du glossaire

- saisie utilisateur
- EOFError

## Sorties de commande sans date de relevé

- aucune
