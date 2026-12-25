# Tableau des faits — lire-fichier

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Tu demandes l'ouverture de ce canal avec la fonction intégrée . | `python-doc-functions` | f4 | The default mode is 'r' (open for reading text, a synonym of 'rt'). | 0% |
| | |  | f7 | file is a path-like object giving the pathname (absolute or relative to the current working directory) of the file to be opened | 0% |
| 2 | Tu demandes l'ouverture de ce canal avec la fonction intégrée . | `python-doc-inputoutput` | f1 | open() returns a file object, and is most commonly used with two positional arguments: open(filename, mode) | 0% |
| | |  | f2 | mode can be 'r' when the file will only be read | 0% |
| 3 | Le premier argument indique où se trouve le fichier sur ton ordinateur. | `python-doc-functions` | f7 | file is a path-like object giving the pathname (absolute or relative to the current working directory) of the file to be opened | 50% |
| | |  | f4 | The default mode is 'r' (open for reading text, a synonym of 'rt'). | 17% |
| 4 | Le second argument indique ce que tu comptes faire du fichier. | `python-doc-inputoutput` | f2 | mode can be 'r' when the file will only be read | 33% |
| | |  | f1 | open() returns a file object, and is most commonly used with two positional arguments: open(filename, mode) | 17% |
| 5 | Par défaut, ouvre aussi le fichier en mode texte, ce qui correspond au mode . | `python-doc-functions` | f4 | The default mode is 'r' (open for reading text, a synonym of 'rt'). | 71% |
| | |  | f7 | file is a path-like object giving the pathname (absolute or relative to the current working directory) of the file to be opened | 14% |
| 6 | En mode texte, Python lit des chaînes de caractères ( ) et non des octets bruts. | `python-doc-inputoutput` | f5 | Normally, files are opened in text mode, that means, you read and write strings from and to the file, which are encoded in a specific encoding. | 56% |
| | |  | f6 | In text mode, the default when reading is to convert platform-specific line endings (\n on Unix, \r\n on Windows) to just \n. | 33% |
| 7 | Quand l'ouverture réussit, renvoie un **objet fichier** (*file object*). | `python-doc-inputoutput` | f1 | open() returns a file object, and is most commonly used with two positional arguments: open(filename, mode) | 62% |
| | |  | f10 | When size is omitted or negative, the entire contents of the file will be read and returned; it’s your problem if the file is twice as large as your machine’s memory. | 38% |
| 8 | Si le fichier n'existe pas à l'adresse donnée, Python lève l'exception **FileNotFoundError**. | `python-doc-exceptions` | f9 | Raised when a file or directory is requested but doesn’t exist. | 38% |
| 9 | Tout problème d'ouverture lève une , dont est un cas particulier. | `python-doc-functions` | f8 | If the file cannot be opened, an OSError is raised. | 14% |
| | |  | f4 | The default mode is 'r' (open for reading text, a synonym of 'rt'). | 0% |
| 10 | La plus directe est . | `python-doc-inputoutput` | f1 | open() returns a file object, and is most commonly used with two positional arguments: open(filename, mode) | 0% |
| | |  | f2 | mode can be 'r' when the file will only be read | 0% |
| 11 | Si le fichier pèse plus lourd que ta RAM, ton programme risque de saturer la mémoire. | `python-doc-inputoutput` | f10 | When size is omitted or negative, the entire contents of the file will be read and returned; it’s your problem if the file is twice as large as your machine’s memory. | 25% |
| | |  | f14 | For reading lines from a file, you can loop over the file object. This is memory efficient, fast, and leads to simple code: | 25% |
| 12 | La méthode renvoie alors une chaîne vide . | `python-doc-inputoutput` | f13 | if f.readline() returns an empty string, the end of the file has been reached, while a blank line is represented by '\n', a string containing only a single newline. | 80% |
| | |  | f11 | If the end of the file has been reached, f.read() will return an empty string (''). | 60% |
| 13 | La méthode lit exactement une ligne depuis la position du curseur. | `python-doc-inputoutput` | f12 | f.readline() reads a single line from the file; a newline character (\n) is left at the end of the string, and is only omitted on the last line of the file if the file doesn’t end in a newline. | 29% |
| | |  | f5 | Normally, files are opened in text mode, that means, you read and write strings from and to the file, which are encoded in a specific encoding. | 14% |
| 14 | Une ligne vide au milieu du fichier contient quand même son retour à la ligne : renvoie . | `python-doc-inputoutput` | f13 | if f.readline() returns an empty string, the end of the file has been reached, while a blank line is represented by '\n', a string containing only a single newline. | 56% |
| | |  | f11 | If the end of the file has been reached, f.read() will return an empty string (''). | 33% |
| 15 | Tu peux parcourir l'objet fichier directement avec une boucle . | `python-doc-inputoutput` | f14 | For reading lines from a file, you can loop over the file object. This is memory efficient, fast, and leads to simple code: | 83% |
| | |  | f20 | After a file object is closed, either by a with statement or by calling f.close(), attempts to use the file object will automatically fail. | 33% |
| 16 | Tu peux appeler ou passer l'objet fichier à . | `python-doc-inputoutput` | f14 | For reading lines from a file, you can loop over the file object. This is memory efficient, fast, and leads to simple code: | 40% |
| | |  | f16 | If you’re not using the with keyword, then you should call f.close() to close the file and immediately free up any system resources used by it. | 40% |
| 17 | Tu appelles pour cela la méthode . | `python-doc-inputoutput` | f1 | open() returns a file object, and is most commonly used with two positional arguments: open(filename, mode) | 0% |
| | |  | f2 | mode can be 'r' when the file will only be read | 0% |
| 18 | Une fois exécuté, l'objet fichier devient inutilisable. | `python-doc-inputoutput` | f11 | If the end of the file has been reached, f.read() will return an empty string (''). | 33% |
| | |  | f14 | For reading lines from a file, you can loop over the file object. This is memory efficient, fast, and leads to simple code: | 33% |
| 19 | L'attribut passe alors à . | `python-doc-io` | f18 | This method has no effect if the file is already closed. | 33% |
| | |  | f19 | True if the stream is closed. | 33% |
| 20 | Il permet de fermer le fichier automatiquement, même si une erreur survient pendant la lecture. | `python-doc-inputoutput` | f16 | If you’re not using the with keyword, then you should call f.close() to close the file and immediately free up any system resources used by it. | 22% |
| | |  | f20 | After a file object is closed, either by a with statement or by calling f.close(), attempts to use the file object will automatically fail. | 22% |
| 21 | Une fois fermé, l'objet fichier refuse toute opération d'entrée ou de sortie. | `python-doc-io` | f17 | Once the file is closed, any operation on the file (e.g. reading or writing) will raise a ValueError. | 44% |
| | |  | f18 | This method has no effect if the file is already closed. | 33% |
| 22 | **Cause :** Chaque ligne renvoyée par ou conserve son final. | `python-doc-inputoutput` | f6 | In text mode, the default when reading is to convert platform-specific line endings (\n on Unix, \r\n on Windows) to just \n. | 17% |
| | |  | f12 | f.readline() reads a single line from the file; a newline character (\n) is left at the end of the string, and is only omitted on the last line of the file if the file doesn’t end in a newline. | 17% |

## Termes en gras absents du glossaire

- mode d'ouverture
- objet fichier
- FileNotFoundError

## Sorties de commande sans date de relevé

- aucune
