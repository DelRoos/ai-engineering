# Tableau des faits — ecrire-fichier

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Par défaut, ouvre en lecture seule ( ), ce qui déclenche si tu écris. | `python-doc-functions` | f14 | mode is an optional string that specifies the mode in which the file is opened. It defaults to 'r' which means open for reading in text mode. | 67% |
| | |  | f3 | open for exclusive creation, failing if the file already exists | 17% |
| 2 | Par défaut, ouvre en lecture seule ( ), ce qui déclenche si tu écris. | `python-doc-io` | f5 | The file will be created if it doesn’t exist when opened for writing or appending; it will be truncated when opened for writing. | 0% |
| | |  | f9 | Write a list of lines to the stream. Line separators are not added, so it is usual for each of the lines provided to have a line separator at the end. | 0% |
| 3 | Il existe trois modes principaux pour écrire dans un fichier texte : , et . | `python-doc-functions` | f3 | open for exclusive creation, failing if the file already exists | 29% |
| | |  | f4 | FileExistsError is now raised if the file opened in exclusive creation mode ('x') already exists. | 29% |
| 4 | Le mode (*write*, écrire) ouvre le fichier en écriture seule. | `python-doc-tutorial-io` | f1 | 'w' for only writing (an existing file with the same name will be erased) | 71% |
| | |  | f2 | 'a' opens the file for appending; any data written to the file is automatically added to the end. | 43% |
| 5 | S'il n'existe pas encore, Python le crée automatiquement sur le disque. | `python-doc-io` | f5 | The file will be created if it doesn’t exist when opened for writing or appending; it will be truncated when opened for writing. | 57% |
| | |  | f13 | IOBase is also a context manager and therefore supports the with statement. In this example, file is closed after the with statement’s suite is finished—even if an exception occurs: | 14% |
| 6 | En revanche, si un fichier du même nom existe déjà, Python efface d'abord tout son contenu avant d'écrire. | `python-doc-tutorial-io` | f1 | 'w' for only writing (an existing file with the same name will be erased) | 46% |
| | |  | f2 | 'a' opens the file for appending; any data written to the file is automatically added to the end. | 15% |
| 7 | Cette remise à zéro se produit dès l'ouverture du fichier, avant même le premier appel à . | `python-doc-functions` | f17 | open for writing, truncating the file first | 30% |
| | |  | f3 | open for exclusive creation, failing if the file already exists | 10% |
| 8 | Le mode (*append*, ajouter) crée aussi le fichier s'il n'existe pas encore. | `python-doc-io` | f5 | The file will be created if it doesn’t exist when opened for writing or appending; it will be truncated when opened for writing. | 56% |
| | |  | f18 | Opening a file for creating implies writing, so this mode behaves in a similar way to 'w'. | 33% |
| 9 | Mais s'il existe déjà, Python conserve tout le texte présent et place chaque nouvelle écriture tout à la fin. | `python-doc-tutorial-io` | f1 | 'w' for only writing (an existing file with the same name will be erased) | 29% |
| | |  | f2 | 'a' opens the file for appending; any data written to the file is automatically added to the end. | 7% |
| 10 | Le mode (*exclusive creation*, création exclusive) sert à créer un fichier neuf en toute sécurité. | `python-doc-functions` | f3 | open for exclusive creation, failing if the file already exists | 50% |
| | |  | f4 | FileExistsError is now raised if the file opened in exclusive creation mode ('x') already exists. | 40% |
| 11 | Si le fichier n'existe pas, Python le crée et l'ouvre en écriture, comme avec . | `python-doc-io` | f18 | Opening a file for creating implies writing, so this mode behaves in a similar way to 'w'. | 43% |
| | |  | f5 | The file will be created if it doesn’t exist when opened for writing or appending; it will be truncated when opened for writing. | 29% |
| 12 | Il lève alors une exception **FileExistsError** (erreur de fichier déjà existant). | `python-doc-functions` | f4 | FileExistsError is now raised if the file opened in exclusive creation mode ('x') already exists. | 50% |
| | |  | f3 | open for exclusive creation, failing if the file already exists | 25% |
| 13 | Il lève alors une exception **FileExistsError** (erreur de fichier déjà existant). | `python-doc-exceptions` | f12 | Raised when trying to create a file or directory which already exists. | 38% |
| 14 | À la sortie du bloc , Python vide ce tampon et ferme proprement le fichier, même en cas d'erreur. | `python-doc-io` | f13 | IOBase is also a context manager and therefore supports the with statement. In this example, file is closed after the with statement’s suite is finished—even if an exception occurs: | 36% |
| | |  | f20 | Flush and close this stream. | 18% |
| 15 | Sans bloc ni fermeture manuelle, les dernières lignes écrites risquent de ne pas être enregistrées sur le disque. | `python-doc-tutorial-io` | f7 | Other types of objects need to be converted – either to a string (in text mode) or a bytes object (in binary mode) – before writing them: | 10% |
| | |  | f19 | Calling f.write() without using the with keyword or calling f.close() might result in the arguments of f.write() not being completely written to the disk, even if the program exits successfully. | 10% |
| 16 | Elle écrit la chaîne de caractères passée en argument et renvoie le nombre de caractères écrits. | `python-doc-tutorial-io` | f6 | f.write(string) writes the contents of string to the file, returning the number of characters written. | 75% |
| | |  | f7 | Other types of objects need to be converted – either to a string (in text mode) or a bytes object (in binary mode) – before writing them: | 38% |
| 17 | Si tu veux écrire un nombre ou une liste, convertis-les d'abord en texte avec ou une f-string. | `python-doc-tutorial-io` | f7 | Other types of objects need to be converted – either to a string (in text mode) or a bytes object (in binary mode) – before writing them: | 38% |
| | |  | f6 | f.write(string) writes the contents of string to the file, returning the number of characters written. | 25% |
| 18 | De plus, n'ajoute jamais de retour à la ligne automatique. | `python-doc-tutorial-io` | f1 | 'w' for only writing (an existing file with the same name will be erased) | 0% |
| | |  | f2 | 'a' opens the file for appending; any data written to the file is automatically added to the end. | 0% |
| 19 | En mode texte par défaut, Python traduit automatiquement chaque en séparateur de ligne adapté à ton système d'exploitation. | `python-doc-functions` | f8 | output to the stream, if newline is None, any '\n' characters written are translated to the system default line separator, os.linesep. | 67% |
| | |  | f14 | mode is an optional string that specifies the mode in which the file is opened. It defaults to 'r' which means open for reading in text mode. | 25% |
| 20 | Comme , n'ajoute aucun séparateur de ligne entre les éléments. | `python-doc-io` | f9 | Write a list of lines to the stream. Line separators are not added, so it is usual for each of the lines provided to have a line separator at the end. | 29% |
| | |  | f18 | Opening a file for creating implies writing, so this mode behaves in a similar way to 'w'. | 14% |
| 21 | En contrepartie, ne fonctionne qu'avec des fichiers ouverts en mode texte, jamais en mode binaire. | `python-doc-functions` | f8 | output to the stream, if newline is None, any '\n' characters written are translated to the system default line separator, os.linesep. | 22% |
| | |  | f11 | The file argument must be an object with a write(string) method; if it is not present or None, sys.stdout will be used. Since printed arguments are converted to text strings, print() cannot be used with binary mode file… | 22% |
| 22 | **Cause** : en mode texte, n'accepte que des chaînes de caractères ( ), jamais des nombres entiers ou décimaux. | `python-doc-tutorial-io` | f7 | Other types of objects need to be converted – either to a string (in text mode) or a bytes object (in binary mode) – before writing them: | 30% |
| | |  | f1 | 'w' for only writing (an existing file with the same name will be erased) | 10% |
| 23 | **Cause** : ni ni n'ajoutent de saut de ligne à la fin du texte écrit. | `python-doc-tutorial-io` | f2 | 'a' opens the file for appending; any data written to the file is automatically added to the end. | 14% |
| | |  | f6 | f.write(string) writes the contents of string to the file, returning the number of characters written. | 14% |
| 24 | **Cause** : ni ni n'ajoutent de saut de ligne à la fin du texte écrit. | `python-doc-io` | f9 | Write a list of lines to the stream. Line separators are not added, so it is usual for each of the lines provided to have a line separator at the end. | 29% |
| | |  | f13 | IOBase is also a context manager and therefore supports the with statement. In this example, file is closed after the with statement’s suite is finished—even if an exception occurs: | 14% |

## Termes en gras absents du glossaire

- mode d'ouverture
- FileExistsError

## Sorties de commande sans date de relevé

- aucune
