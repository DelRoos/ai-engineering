# Tableau des faits — with

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Cet appel libère tout de suite les ressources du système utilisées par le fichier. | `python-doc-io` | f3 | If you’re not using the with keyword, then you should call f.close() to close the file and immediately free up any system resources used by it. | 33% |
| | |  | f1 | The advantage is that the file is properly closed after its suite finishes, even if an exception is raised at some point. | 22% |
| 2 | Appeler sans ni peut empêcher l'écriture complète des données sur le disque. | `python-doc-io` | f4 | Calling f.write() without using the with keyword or calling f.close() might result in the arguments of f.write() not being completely written to the disk, even if the program exits successfully. | 71% |
| | |  | f3 | If you’re not using the with keyword, then you should call f.close() to close the file and immediately free up any system resources used by it. | 14% |
| 3 | L'instruction remplace ce mécanisme par une écriture plus courte et plus lisible. | `python-doc-io` | f1 | The advantage is that the file is properly closed after its suite finishes, even if an exception is raised at some point. | 0% |
| | |  | f2 | Using with is also much shorter than writing equivalent try-finally blocks: | 0% |
| 4 | ### Comment fonctionne : le context manager L'instruction encadre un bloc de code grâce à un **context manager** (en français : gestionnaire de contexte). | `python-ref-with` | f6 | The with statement is used to wrap the execution of a block with methods defined by a context manager | 42% |
| | |  | f7 | The with statement guarantees that if the __enter__() method returns without an error, then __exit__() will always be called. | 8% |
| 5 | Un context manager est un objet qui contrôle l'environnement d'un bloc selon un protocole précis. | `python-glossary` | f13 | An object which implements the context management protocol and controls the environment seen in a with statement. | 80% |
| | |  | f14 | The __enter__() and __exit__() methods called by the with statement. | 10% |
| 6 | Ce protocole repose sur deux méthodes spéciales appelées automatiquement par Python : et . | `python-glossary` | f14 | The __enter__() and __exit__() methods called by the with statement. | 50% |
| | |  | f13 | An object which implements the context management protocol and controls the environment seen in a with statement. | 12% |
| 7 | Python évalue pour obtenir l'objet fichier, qui joue le rôle de context manager. | `python-ref-with` | f6 | The with statement is used to wrap the execution of a block with methods defined by a context manager | 22% |
| | |  | f11 | With more than one item, the context managers are processed as if multiple with statements were nested: | 11% |
| 8 | Juste avant d'entrer dans le bloc indenté, Python appelle la méthode de cet objet. | `python-ref-with` | f7 | The with statement guarantees that if the __enter__() method returns without an error, then __exit__() will always be called. | 20% |
| | |  | f6 | The with statement is used to wrap the execution of a block with methods defined by a context manager | 10% |
| 9 | La valeur renvoyée par est rangée dans la variable placée après ( ). | `python-ref-with` | f8 | If a target was included in the with statement, the return value from __enter__() is assigned to it. | 50% |
| | |  | f10 | If the suite was exited due to an exception, and the return value from the __exit__() method was false, the exception is reraised. | 33% |
| 10 | Python exécute ensuite toutes les instructions indentées à l'intérieur du bloc . | `python-ref-with` | f6 | The with statement is used to wrap the execution of a block with methods defined by a context manager | 12% |
| | |  | f7 | The with statement guarantees that if the __enter__() method returns without an error, then __exit__() will always be called. | 12% |
| 11 | Dès que l'exécution quitte le bloc indenté, Python appelle automatiquement la méthode . | `python-ref-with` | f6 | The with statement is used to wrap the execution of a block with methods defined by a context manager | 22% |
| | |  | f7 | The with statement guarantees that if the __enter__() method returns without an error, then __exit__() will always be called. | 22% |
| 12 | Si réussit sans erreur, Python garantit que sera toujours appelée en sortie de bloc. | `python-ref-with` | f7 | The with statement guarantees that if the __enter__() method returns without an error, then __exit__() will always be called. | 89% |
| | |  | f6 | The with statement is used to wrap the execution of a block with methods defined by a context manager | 11% |
| 13 | Si le bloc se termine normalement, sans aucune erreur, Python passe trois valeurs à . | `python-ref-with` | f9 | If an exception caused the suite to be exited, its type, value, and traceback are passed as arguments to __exit__(). Otherwise, three None arguments are supplied. | 33% |
| | |  | f7 | The with statement guarantees that if the __enter__() method returns without an error, then __exit__() will always be called. | 22% |
| 14 | Si une exception interrompt le bloc, Python transmet trois informations à : type, valeur et trace d'appels. | `python-ref-with` | f9 | If an exception caused the suite to be exited, its type, value, and traceback are passed as arguments to __exit__(). Otherwise, three None arguments are supplied. | 55% |
| | |  | f10 | If the suite was exited due to an exception, and the return value from the __exit__() method was false, the exception is reraised. | 18% |
| 15 | Ensuite, comme d'un fichier renvoie (une valeur fausse), Python relance l'exception normalement. | `python-ref-with` | f10 | If the suite was exited due to an exception, and the return value from the __exit__() method was false, the exception is reraised. | 36% |
| | |  | f9 | If an exception caused the suite to be exited, its type, value, and traceback are passed as arguments to __exit__(). Otherwise, three None arguments are supplied. | 18% |
| 16 | Dès que l'indentation revient à gauche après le second bloc , vaut . | `python-doc-io` | f1 | The advantage is that the file is properly closed after its suite finishes, even if an exception is raised at some point. | 25% |
| | |  | f2 | Using with is also much shorter than writing equivalent try-finally blocks: | 0% |
| 17 | La sortie confirme que vaut , même après la division par zéro. | `python-doc-io` | f1 | The advantage is that the file is properly closed after its suite finishes, even if an exception is raised at some point. | 14% |
| | |  | f4 | Calling f.write() without using the with keyword or calling f.close() might result in the arguments of f.write() not being completely written to the disk, even if the program exits successfully. | 14% |
| 18 | Python autorise plutôt d'ouvrir plusieurs context managers dans un même , séparés par des virgules. | `python-ref-with` | f11 | With more than one item, the context managers are processed as if multiple with statements were nested: | 50% |
| | |  | f12 | Changed in version 3.10: Support for using grouping parentheses to break the statement in multiple lines. | 20% |
| 19 | En interne, Python les traite comme des blocs imbriqués : le dernier ouvert est fermé en premier. | `python-ref-with` | f11 | With more than one item, the context managers are processed as if multiple with statements were nested: | 20% |
| | |  | f12 | Changed in version 3.10: Support for using grouping parentheses to break the statement in multiple lines. | 10% |
| 20 | Depuis Python 3.10, tu peux entourer ces ouvertures de parenthèses pour les répartir sur plusieurs lignes. | `python-ref-with` | f12 | Changed in version 3.10: Support for using grouping parentheses to break the statement in multiple lines. | 56% |
| | |  | f11 | With more than one item, the context managers are processed as if multiple with statements were nested: | 11% |
| 21 | ### Deux erreurs fréquentes avec Si tu essaies de lire ou d'écrire sur après la sortie du bloc , Python lève . | `python-doc-io` | f5b | ValueError: I/O operation on closed file. | 18% |
| | |  | f1 | The advantage is that the file is properly closed after its suite finishes, even if an exception is raised at some point. | 9% |

## Termes en gras absents du glossaire

- with
- context manager

## Sorties de commande sans date de relevé

- aucune
