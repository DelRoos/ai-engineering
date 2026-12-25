# Tableau des faits — erreurs-debutant

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il t'indique la nature du problème, le fichier et le numéro de ligne à vérifier. | `python-errors` | f4 | The file name (<stdin> in our example) and line number are printed so you know where to look in case the input came from a file. | 43% |
| | |  | f3 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 14% |
| 2 | ### Deux familles d'erreurs à connaître Python distingue deux grandes catégories d'erreurs : les erreurs de syntaxe et les **exceptions** (*exceptions*). | `python-errors` | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 73% |
| | |  | f2 | Syntax errors, also known as parsing errors, are perhaps the most common kind of complaint you get while you are still learning Python: | 27% |
| 3 | S'il trouve une règle brisée, il lève une **SyntaxError**. | `python-exceptions` | f9 | Raised when the parser encounters a syntax error. | 17% |
| | |  | f8 | Raised when a local or global name is not found. This applies only to unqualified names. The associated value is an error message that includes the name that could not be found. | 0% |
| 4 | Une ligne qui échoue pendant l'exécution lève une exception. | `python-errors` | f7 | The preceding part of the error message shows the context where the exception occurred, in the form of a stack traceback. | 33% |
| | |  | f3 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 17% |
| 5 | Elle affiche le type d'erreur ( ou ) suivi d'une explication précise. | `python-errors` | f6 | The last line of the error message indicates what happened. Exceptions come in different types, and the type is printed as part of the message: the types in the example are ZeroDivisionError, NameError and TypeError. | 29% |
| | |  | f3 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 14% |
| 6 | Pour une exception, cet historique d'appels s'appelle le **traceback**. | `python-errors` | f7 | The preceding part of the error message shows the context where the exception occurred, in the form of a stack traceback. | 50% |
| | |  | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 0% |
| 7 | Des petites flèches montrent l'endroit où il a détecté l'anomalie. | `python-errors` | f3 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 67% |
| | |  | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 0% |
| 8 | ### Comprendre Les erreurs de syntaxe sont les plus fréquentes quand on débute en Python. | `python-errors` | f2 | Syntax errors, also known as parsing errors, are perhaps the most common kind of complaint you get while you are still learning Python: | 86% |
| | |  | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 43% |
| 9 | Ce n'est pas toujours l'endroit exact à corriger. | `python-errors` | f3 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 100% |
| | |  | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 0% |
| 10 | Le message d'erreur précise toujours le nom introuvable, par exemple . | `python-exceptions` | f8 | Raised when a local or global name is not found. This applies only to unqualified names. The associated value is an error message that includes the name that could not be found. | 57% |
| | |  | f9 | Raised when the parser encounters a syntax error. | 0% |
| 11 | - **Une variable utilisée avant d'être définie.** Lire une variable qui n'a pas encore reçu de valeur provoque une . | `python-introduction` | f10 | If a variable is not “defined” (assigned a value), trying to use it will give you an error: | 45% |
| 12 | Sur d'autres erreurs de syntaxe, les flèches peuvent pointer juste après la vraie faute. | `python-errors` | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 20% |
| | |  | f2 | Syntax errors, also known as parsing errors, are perhaps the most common kind of complaint you get while you are still learning Python: | 20% |
| 13 | Comme cette variable n'existe pas, il lève une . | `python-exceptions` | f8 | Raised when a local or global name is not found. This applies only to unqualified names. The associated value is an error message that includes the name that could not be found. | 0% |
| | |  | f9 | Raised when the parser encounters a syntax error. | 0% |
| 14 | À la ligne 1, n'existe pas encore. | `python-introduction` | f10 | If a variable is not “defined” (assigned a value), trying to use it will give you an error: | 33% |

## Termes en gras absents du glossaire

- exceptions
- L'analyse de la syntaxe.
- L'exécution ligne par ligne.
- Lis d'abord la dernière ligne.
- Un guillemet non fermé.
- Une parenthèse manquante.
- Un nom de variable invalide.
- Une faute de frappe.
- Une erreur de casse.
- casse
- Corrige une seule erreur, puis relance.
- Compare chaque caractère.
- Vérifie que tu as enregistré le fichier.
- `NameError`
- `SyntaxError`
- deux

## Sorties de commande sans date de relevé

- aucune
