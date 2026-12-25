# Tableau des faits — pathlib

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Tu construis un objet chemin structuré, adapté au système de la machine. | `python-doc-pathlib` | f1 | Path is most likely what you need. It instantiates a concrete path for the platform the code is running on. | 57% |
| | |  | f3 | The string representation of a path is the raw filesystem path itself (in native form, e.g. with backslashes under Windows), which you can pass to any function taking a file path as a string: | 43% |
| 2 | Il faut d'abord appeler une méthode qui agit sur le disque. | `python-doc-pathlib` | f19 | Glob the given relative pattern in the directory represented by this path, yielding all matching files (of any kind): | 33% |
| | |  | f10 | Return True if the path points to an existing file or directory and False if the path is invalid, inaccessible or missing. | 17% |
| 3 | Tu n'as donc pas à deviner le système de la personne qui lance ton script. | `python-doc-pathlib` | f1 | Path is most likely what you need. It instantiates a concrete path for the platform the code is running on. | 14% |
| | |  | f3 | The string representation of a path is the raw filesystem path itself (in native form, e.g. with backslashes under Windows), which you can pass to any function taking a file path as a string: | 14% |
| 4 | Tu peux créer un de trois façons courantes : - à partir d'un chemin relatif simple, comme , qui part du dossier de travail actuel ; - avec , qui renvoie le chemin complet du dossier de travail actuel ; - avec , qui renv… | `python-doc-pathlib` | f4 | Return a new path object representing the current directory (as returned by os.getcwd()): | 21% |
| | |  | f5 | Return a new path object representing the user’s home directory (as returned by os.path.expanduser() with ~ construct). | 21% |
| 5 | Python insère le bon séparateur entre les deux morceaux. | `python-doc-pathlib` | f1 | Path is most likely what you need. It instantiates a concrete path for the platform the code is running on. | 0% |
| | |  | f2 | The slash operator helps create child paths, like os.path.join(). If the argument is an absolute path, the previous path is ignored. | 0% |
| 6 | Sous Windows, utilise des antislashs , alors que Linux et macOS utilisent des slashs . | `python-doc-pathlib` | f1 | Path is most likely what you need. It instantiates a concrete path for the platform the code is running on. | 44% |
| | |  | f2 | The slash operator helps create child paths, like os.path.join(). If the argument is an absolute path, the previous path is ignored. | 11% |
| 7 | L'objet donne accès à quatre attributs très utiles : - renvoie le dossier logique qui contient le fichier ou le dossier visé ; - renvoie le dernier élément du chemin, avec son extension ; - renvoie ce nom final (le radi… | `python-doc-pathlib` | f7 | The last dot-separated portion of the final component, if any: | 38% |
| | |  | f6 | A string representing the final path component, excluding the drive and root, if any: | 29% |
| 8 | C'est idéal pour classer des fichiers datés sans casser le nom. | `python-doc-pathlib` | f6 | A string representing the final path component, excluding the drive and root, if any: | 14% |
| | |  | f8 | The final path component, without its suffix: | 14% |
| 9 | Tu peux même remonter de deux dossiers en enchaînant : renvoie alors le chemin correspondant à . | `python-doc-pathlib` | f6 | A string representing the final path component, excluding the drive and root, if any: | 20% |
| | |  | f9 | The logical parent of the path: | 20% |
| 10 | L'objet propose trois méthodes de test qui renvoient ou : - renvoie si le chemin pointe vers un fichier ou un dossier existant, et sinon ; - renvoie uniquement si le chemin désigne un fichier ordinaire ; - renvoie uniqu… | `python-doc-pathlib` | f10 | Return True if the path points to an existing file or directory and False if the path is invalid, inaccessible or missing. | 41% |
| | |  | f11 | Return True if the path points to a regular file. False will be returned if the path is invalid, inaccessible or missing, or if it points to something other than a regular file. | 41% |
| 11 | De plus, ces méthodes renvoient simplement si le chemin est absent ou invalide, sans planter. | `python-doc-pathlib` | f10 | Return True if the path points to an existing file or directory and False if the path is invalid, inaccessible or missing. | 43% |
| | |  | f1 | Path is most likely what you need. It instantiates a concrete path for the platform the code is running on. | 14% |
| 12 | Il refuse aussi si le dossier cible existe déjà ( ). | `python-doc-pathlib` | f17 | If exist_ok is false (the default), FileExistsError is raised if the target directory already exists. | 67% |
| | |  | f16 | If parents is true, any missing parents of this path are created as needed; they are created with the default permissions without taking mode into account (mimicking the POSIX mkdir -p command). | 50% |
| 13 | Et si le dossier existe déjà, le script continue sans erreur. | `python-doc-pathlib` | f16 | If parents is true, any missing parents of this path are created as needed; they are created with the default permissions without taking mode into account (mimicking the POSIX mkdir -p command). | 50% |
| | |  | f17 | If exist_ok is false (the default), FileExistsError is raised if the target directory already exists. | 50% |
| 14 | Chacun ouvre le fichier, lit ou écrit tout le texte, puis referme le fichier aussitôt. | `python-doc-pathlib` | f13 | The file is opened and then closed. The optional parameters have the same meaning as in open(). | 70% |
| | |  | f14 | An existing file of the same name is overwritten. The optional parameters have the same meaning as in open(). | 60% |
| 15 | Ensuite, charge tout le fichier en mémoire d'un coup. | `python-doc-pathlib` | f13 | The file is opened and then closed. The optional parameters have the same meaning as in open(). | 29% |
| | |  | f2 | The slash operator helps create child paths, like os.path.join(). If the argument is an absolute path, the previous path is ignored. | 14% |
| 16 | La méthode s'utilise exactement comme . | `python-doc-pathlib` | f15 | Open the file pointed to by the path, like the built-in open() function does: | 50% |
| | |  | f10 | Return True if the path points to an existing file or directory and False if the path is invalid, inaccessible or missing. | 25% |
| 17 | Pour explorer le contenu d'un dossier existant, tu disposes de deux méthodes complémentaires : - parcourt tous les enfants directs du dossier, sans inclure ni ; - filtre les chemins selon un motif **glob** (langage de m… | `python-doc-pathlib` | f19 | Glob the given relative pattern in the directory represented by this path, yielding all matching files (of any kind): | 15% |
| | |  | f10 | Return True if the path points to an existing file or directory and False if the path is invalid, inaccessible or missing. | 7% |
| 18 | Pour chercher aussi dans les sous-dossiers, utilise le motif . | `python-doc-pathlib` | f19 | Glob the given relative pattern in the directory represented by this path, yielding all matching files (of any kind): | 33% |
| | |  | f1 | Path is most likely what you need. It instantiates a concrete path for the platform the code is running on. | 17% |
| 19 | Passe donc toujours le résultat dans si tu veux une liste triée par ordre alphabétique. | `python-doc-pathlib` | f18 | The children are yielded in arbitrary order, and the special entries '.' and '..' are not included. | 11% |
| | |  | f19 | Glob the given relative pattern in the directory represented by this path, yielding all matching files (of any kind): | 11% |
| 20 | Python le traite alors comme un chemin absolu et ignore tout ce qui précédait. | `python-doc-pathlib` | f2 | The slash operator helps create child paths, like os.path.join(). If the argument is an absolute path, the previous path is ignored. | 22% |
| | |  | f15 | Open the file pointed to by the path, like the built-in open() function does: | 22% |
| 21 | **Symptôme** : lève si un dossier parent manque, ou si le dossier existe déjà. | `python-doc-pathlib` | f17 | If exist_ok is false (the default), FileExistsError is raised if the target directory already exists. | 57% |
| | |  | f16 | If parents is true, any missing parents of this path are created as needed; they are created with the default permissions without taking mode into account (mimicking the POSIX mkdir -p command). | 43% |
| 22 | **Cause** : par défaut, exige que le dossier parent existe ( ) et que le dossier cible n'existe pas ( ). | `python-doc-pathlib` | f17 | If exist_ok is false (the default), FileExistsError is raised if the target directory already exists. | 38% |
| | |  | f9 | The logical parent of the path: | 25% |

## Termes en gras absents du glossaire

- arborescence
- glob

## Sorties de commande sans date de relevé

- aucune
