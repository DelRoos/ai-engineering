# Tableau des faits — tester-fichiers

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elle ne compte pas dans les résultats. | `python-csv` | f6 | If fieldnames is omitted, the values in the first row of file f will be used as the fieldnames and will be omitted from the results. | 50% |
| 2 | Elle donne au test un dossier temporaire, différent pour chaque test. | `pytest-tmp-path` | f1 | You can use the tmp_path fixture which will provide a temporary directory unique to each test function. | 67% |
| | |  | f4 | {temproot}/pytest-of-{user}/pytest-{num}/{testname}/ | 50% |
| 3 | C'est un objet de . | `pytest-tmp-path` | f2 | tmp_path is a pathlib.Path object. | 50% |
| | |  | f1 | You can use the tmp_path fixture which will provide a temporary directory unique to each test function. | 0% |
| 4 | Par défaut, pytest garde les dossiers des **trois derniers lancements**. | `pytest-tmp-path` | f3 | By default, pytest retains the temporary directory for the last 3 pytest invocations. | 100% |
| | |  | f4 | {temproot}/pytest-of-{user}/pytest-{num}/{testname}/ | 29% |
| 5 | Sur Mac, le début du chemin peut être différent, car il dépend du système. | `pytest-tmp-path` | f12 | {temproot} is the system temporary directory as determined by tempfile.gettempdir(). | 33% |
| | |  | f1 | You can use the tmp_path fixture which will provide a temporary directory unique to each test function. | 0% |
| 6 | Mireille part de la règle, comme en leçon 1.4, et liste quatre cas : - un jour sans transfert, le fichier contient seulement l'en-tête : la liste est vide ; - le nom d'une cliente a un accent : il doit rester intact ; -… | `python-exceptions` | f7 | Raised when a file or directory is requested but doesn’t exist. | 8% |
| | |  | f8 | Raised when a Unicode-related error occurs during decoding. It is a subclass of UnicodeError. | 0% |
| 7 | ouvre le fichier en mode texte, comme . | `python-pathlib` | f11 | Open the file pointed to in text mode, write data to it, and close the file: | 80% |
| 8 | Avec Python 3.14, sans choisit un encodage qui dépend du système. | `python-open` | f10 | In text mode, if encoding is not specified the encoding used is platform-dependent: locale.getencoding() is called to get the current locale encoding. | 60% |
| 9 | Or l'erreur d'encodage est aussi une sorte de . | `python-exceptions` | f7 | Raised when a file or directory is requested but doesn’t exist. | 0% |
| | |  | f8 | Raised when a Unicode-related error occurs during decoding. It is a subclass of UnicodeError. | 0% |

## Termes en gras absents du glossaire

- remplace
- dans
- `tmp_path`
- à la fin
- trois derniers lancements
- Les trois réussissent.
- entre
- deux

## Sorties de commande sans date de relevé

- aucune
