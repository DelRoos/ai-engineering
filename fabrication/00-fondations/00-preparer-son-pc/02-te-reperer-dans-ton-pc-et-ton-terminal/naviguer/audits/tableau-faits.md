# Tableau des faits — naviguer

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Quand tu nommes un fichier sans dire où il est, le shell le cherche dans ce dossier. | `ubuntu-ligne-commande-doc` | f1 | pwd is an abbreviation of ‘print working directory’. All it does is print out the shell’s current working directory. | 43% |
| | |  | f2 | If you try to create new files or directories, view existing files, or even delete them, the shell will assume you’re looking for them in the current working directory unless you take steps to specify otherwise. | 43% |
| 2 | Supprimer des fichiers dans le mauvais dossier peut être désastreux. | `ubuntu-ligne-commande-doc` | f3 | So it’s quite important to keep an idea of what directory the shell is “in” at any given time, after all, deleting files from the wrong directory could be disastrous. If you’re ever in any doubt, the pwd command will te… | 100% |
| | |  | f13 | If your system language isn’t English, this directory also gets translated. For example, on a French system, you may want to go to /home/user/Bureau instead. | 43% |
| 3 | Elle affiche le dossier où se trouve le shell. | `ubuntu-ligne-commande-doc` | f1 | pwd is an abbreviation of ‘print working directory’. All it does is print out the shell’s current working directory. | 75% |
| | |  | f2 | If you try to create new files or directories, view existing files, or even delete them, the shell will assume you’re looking for them in the current working directory unless you take steps to specify otherwise. | 50% |
| 4 | Dans Windows PowerShell, est un **alias**, c'est-à-dire un autre nom, de la commande . | `ms-get-location` | f19 | Windows PowerShell inclut les alias suivants pour Get-Location: gl pwd | 38% |
| | |  | f20 | L’applet Get-Location de commande retourne le répertoire actuel de l’instance d’exécution PowerShell actuelle. | 25% |
| 5 | Celle-ci renvoie le dossier actuel. | `ms-get-location` | f19 | Windows PowerShell inclut les alias suivants pour Get-Location: gl pwd | 25% |
| | |  | f20 | L’applet Get-Location de commande retourne le répertoire actuel de l’instance d’exécution PowerShell actuelle. | 25% |
| 6 | , pour *list*, affiche le contenu du dossier de travail. | `ubuntu-ligne-commande-doc` | f1 | pwd is an abbreviation of ‘print working directory’. All it does is print out the shell’s current working directory. | 60% |
| | |  | f17 | Let’s take a look at them with the ls (list) command: | 60% |
| 7 | Dans Windows PowerShell, est un alias de , tout comme . | `ms-get-childitem` | f21 | Windows PowerShell inclut les alias suivants pour Get-ChildItem: ls dir gci | 60% |
| 8 | Sur Mac, Apple donne justement comme exemple de commande à taper dans Terminal. | `apple-terminal-commandes` | f24 | Par exemple, pour exécuter la commande ls dans le dossier de départ de l’utilisateur actuel, saisissez ce qui suit au niveau de l’invite commande, puis appuyez sur Retour : | 67% |
| 9 | ### cd : aller ailleurs signifie *change directory*, « change de dossier ». | `ubuntu-ligne-commande-doc` | f4 | You can change the working directory using the cd command, an abbreviation for ‘change directory’. | 50% |
| | |  | f1 | pwd is an abbreviation of ‘print working directory’. All it does is print out the shell’s current working directory. | 33% |
| 10 | Dans Windows PowerShell, est un alias de . | `ms-set-location` | f18 | Windows PowerShell inclut les alias suivants pour Set-Location: cd chdir sl | 100% |
| 11 | Les deux points collés désignent le dossier parent. | `ubuntu-ligne-commande-doc` | f7 | To go up to the parent directory, in this case back to /, use the special syntax of two dots (..) when changing directory. Note the space between cd and ..: unlike in DOS, you can’t just type cd.. as one command. | 33% |
| | |  | f1 | pwd is an abbreviation of ‘print working directory’. All it does is print out the shell’s current working directory. | 17% |
| 12 | Sous Linux, l'espace entre et est obligatoire : ne marche pas. | `ubuntu-ligne-commande-doc` | f7 | To go up to the parent directory, in this case back to /, use the special syntax of two dots (..) when changing directory. Note the space between cd and ..: unlike in DOS, you can’t just type cd.. as one command. | 67% |
| | |  | f5 | The directory separator is a forward slash (/), not the backslash that you may be used to from Windows or DOS systems (\). | 33% |
| 13 | Tu peux remonter de plusieurs niveaux d'un coup : . | `ubuntu-ligne-commande-doc` | f9 | You can also use .. more than once if you have to move up through multiple levels of parent directories: | 50% |
| | |  | f7 | To go up to the parent directory, in this case back to /, use the special syntax of two dots (..) when changing directory. Note the space between cd and ..: unlike in DOS, you can’t just type cd.. as one command. | 17% |
| 14 | Le tilde au début d'un path veut dire « en partant de mon dossier personnel ». | `ubuntu-ligne-commande-doc` | f14 | Using the tilde character (~) at the start of your path similarly means “starting from my home directory”. | 100% |
| | |  | f1 | pwd is an abbreviation of ‘print working directory’. All it does is print out the shell’s current working directory. | 30% |
| 15 | - **Aller au sommet** : sous Linux, mène à la racine, la base de tout l'arbre des dossiers. | `ubuntu-ligne-commande-doc` | f6 | The / directory, often referred to as the root directory, is the base of that unified file system. From there everything else branches out to form a tree of directories and subdirectories. | 30% |
| | |  | f8 | Typing cd on its own is a quick shortcut to get back to your home directory: | 30% |
| 16 | Par exemple, désigne ton dossier Documents. | `apple-terminal-chemins` | f26 | Le tilde représente le dossier de départ de l’utilisateur connecté. Par exemple, pour spécifier le dossier Documents de l’utilisateur actuel, saisissez ~/Documents. | 100% |
| | |  | f25 | Deux points représentent le dossier parent du dossier actuellement ouvert. | 25% |
| 17 | Sous Linux, tout seul te ramène au dossier personnel. | `ubuntu-ligne-commande-doc` | f8 | Typing cd on its own is a quick shortcut to get back to your home directory: | 100% |
| | |  | f7 | To go up to the parent directory, in this case back to /, use the special syntax of two dots (..) when changing directory. Note the space between cd and ..: unlike in DOS, you can’t just type cd.. as one command. | 43% |
| 18 | L'endroit où elle arrive dépend du dossier où elle est. | `ubuntu-ligne-commande-doc` | f10 | Most of the examples we’ve looked at so far use relative paths. That is, the place you end up at depends on your current working directory. | 100% |
| | |  | f1 | pwd is an abbreviation of ‘print working directory’. All it does is print out the shell’s current working directory. | 25% |
| 19 | Le shell répond , « aucun fichier ou dossier de ce nom ». | `ubuntu-ligne-commande-doc` | f1 | pwd is an abbreviation of ‘print working directory’. All it does is print out the shell’s current working directory. | 33% |
| | |  | f2 | If you try to create new files or directories, view existing files, or even delete them, the shell will assume you’re looking for them in the current working directory unless you take steps to specify otherwise. | 33% |
| 20 | Sous Linux, tout path qui commence par est absolu. | `ubuntu-ligne-commande-doc` | f8 | Typing cd on its own is a quick shortcut to get back to your home directory: | 50% |
| | |  | f12 | In fact any path that starts with a forward slash is an absolute path. You can think of it as saying “switch to the root directory, then follow the route from there”. | 50% |
| 21 | Sous Windows, un path qui commence par une lettre de disque suivie de , comme , ne dépend pas du dossier actif. | `ms-nommage` | f22 | Un élément désignant un disque avec une barre oblique inverse, par exemple « C:\ » ou « d:\ ». | 73% |
| | |  | f23 | Utilisez deux points consécutifs comme composant d’un répertoire dans un chemin pour représenter le parent du répertoire actif | 45% |
| 22 | Sous Linux, crée donc deux dossiers, et . | `ubuntu-ligne-commande-doc` | f15 | two new folders, one called another and the other called folder. If you want to work with spaces in directory or file names, you need to escape them. | 50% |
| | |  | f5 | The directory separator is a forward slash (/), not the backslash that you may be used to from Windows or DOS systems (\). | 33% |
| 23 | Pour garder l'espace dans un nom, il faut l'échapper, par exemple en mettant le nom entre guillemets : . | `ubuntu-ligne-commande-doc` | f15 | two new folders, one called another and the other called folder. If you want to work with spaces in directory or file names, you need to escape them. | 56% |
| | |  | f7 | To go up to the parent directory, in this case back to /, use the special syntax of two dots (..) when changing directory. Note the space between cd and ..: unlike in DOS, you can’t just type cd.. as one command. | 22% |
| 24 | Apple donne le même conseil sur Mac. | `apple-terminal-chemins` | f25 | Deux points représentent le dossier parent du dossier actuellement ouvert. | 20% |
| | |  | f26 | Le tilde représente le dossier de départ de l’utilisateur connecté. Par exemple, pour spécifier le dossier Documents de l’utilisateur actuel, saisissez ~/Documents. | 20% |
| 25 | Ils préfèrent des lettres, des chiffres, des tirets ou des tirets bas. | `ubuntu-ligne-commande-doc` | f16 | they’ll tend to stick to letters and numbers, and use underscores (_) or hyphens (-) instead of spaces. | 40% |
| | |  | f1 | pwd is an abbreviation of ‘print working directory’. All it does is print out the shell’s current working directory. | 0% |
| 26 | Sous Ubuntu, le dossier peut s'appeler . | `ubuntu-ligne-commande-doc` | f3 | So it’s quite important to keep an idea of what directory the shell is “in” at any given time, after all, deleting files from the wrong directory could be disastrous. If you’re ever in any doubt, the pwd command will te… | 40% |
| | |  | f7 | To go up to the parent directory, in this case back to /, use the special syntax of two dots (..) when changing directory. Note the space between cd and ..: unlike in DOS, you can’t just type cd.. as one command. | 40% |

## Termes en gras absents du glossaire

- dossier de travail
- alias
- Remonter d'un niveau
- Rentrer chez toi
- Aller au sommet
- path relatif
- path absolu

## Sorties de commande sans date de relevé

- aucune
