# Tableau des faits — droits

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Pour débloquer son script et protéger sa configuration, tu dois gérer les **droits** (*permissions*) sous Linux. | `gnu-mode-structure` | f4 | There are three kinds of permissions that a user can have for a file: | 10% |
| | |  | f5 | permission to read the file. For directories, this means permission to list the contents of the directory. | 0% |
| 2 | ### Lire les droits avec Sous Linux, chaque fichier et chaque dossier appartient à un utilisateur précis et à un groupe d'utilisateurs. | `gnu-mode-structure` | f4 | There are three kinds of permissions that a user can have for a file: | 25% |
| | |  | f5 | permission to read the file. For directories, this means permission to list the contents of the directory. | 25% |
| 3 | Le système distingue donc trois catégories d'accès : - **u** (*user*) : le propriétaire du fichier. | `gnu-mode-structure` | f4 | There are three kinds of permissions that a user can have for a file: | 56% |
| | |  | f5 | permission to read the file. For directories, this means permission to list the contents of the directory. | 11% |
| 4 | Le système distingue donc trois catégories d'accès : - **u** (*user*) : le propriétaire du fichier. | `man-chmod` | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 22% |
| | |  | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 11% |
| 5 | - **g** (*group*) : les autres membres du groupe associé au fichier. | `man-chmod` | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 50% |
| | |  | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 17% |
| 6 | - **o** (*others*) : tous les autres utilisateurs du système. | `man-chmod` | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 60% |
| | |  | f10 | The operator + causes the selected file mode bits to be added to the existing file mode bits of each file; - causes them to be removed; and = causes them to be added and causes unmentioned bits to be removed | 20% |
| 7 | Viennent ensuite le nombre de liens, le propriétaire, le groupe, la taille, la date et le nom. | `gnu-ls` | f1 | In addition to the name of each file, print the file type, file mode bits, number of hard links, owner name, group name, size, and timestamp | 67% |
| | |  | f2 | The file type is one of the following characters: ‘-’ regular file | 0% |
| 8 | Le premier caractère indique le type de l'élément : - désigne un fichier ordinaire. | `gnu-ls` | f2 | The file type is one of the following characters: ‘-’ regular file | 75% |
| | |  | f1 | In addition to the name of each file, print the file type, file mode bits, number of hard links, owner name, group name, size, and timestamp | 25% |
| 9 | - désigne un dossier (*directory*). | `gnu-ls` | f3 | ‘d’ directory ‘D’ door (Solaris) ‘l’ symbolic link | 100% |
| | |  | f2 | The file type is one of the following characters: ‘-’ regular file | 67% |
| 10 | - désigne un lien symbolique (un raccourci vers un autre chemin). | `gnu-ls` | f3 | ‘d’ directory ‘D’ door (Solaris) ‘l’ symbolic link | 43% |
| | |  | f2 | The file type is one of the following characters: ‘-’ regular file | 29% |
| 11 | Les neuf caractères suivants forment trois blocs de trois lettres : , , puis . | `gnu-mode-structure` | f4 | There are three kinds of permissions that a user can have for a file: | 12% |
| | |  | f5 | permission to read the file. For directories, this means permission to list the contents of the directory. | 0% |
| 12 | Dans chaque bloc, l'ordre reste fixe : (*read*, lecture), (*write*, écriture) et (*execute*, exécution). | `man-chmod` | f11 | read (r), write (w), execute (or search for directories) (x) | 36% |
| | |  | f10 | The operator + causes the selected file mode bits to be added to the existing file mode bits of each file; - causes them to be removed; and = causes them to be added and causes unmentioned bits to be removed | 9% |
| 13 | Un tiret à la place d'une lettre signifie que ce droit est absent. | `gnu-ls` | f1 | In addition to the name of each file, print the file type, file mode bits, number of hard links, owner name, group name, size, and timestamp | 0% |
| | |  | f2 | The file type is one of the following characters: ‘-’ regular file | 0% |
| 14 | ### Fichier vs dossier : le rôle clé du droit Les trois lettres , et existent aussi bien sur les fichiers que sur les dossiers. | `gnu-mode-structure` | f4 | There are three kinds of permissions that a user can have for a file: | 25% |
| | |  | f6 | permission to write to (change) the file. For directories, this means permission to create and remove files in the directory. | 25% |
| 15 | Mais leur effet concret change selon la nature de l'élément : \| Droit \| Sur un fichier ordinaire \| Sur un dossier \| \| --- \| --- \| --- \| \| (lecture) \| Lire le contenu du fichier \| Lister les noms contenus dans… | `gnu-mode-structure` | f5 | permission to read the file. For directories, this means permission to list the contents of the directory. | 20% |
| | |  | f6 | permission to write to (change) the file. For directories, this means permission to create and remove files in the directory. | 20% |
| 16 | Il donne le droit de le traverser pour atteindre ce qu'il contient. | `gnu-mode-structure` | f5 | permission to read the file. For directories, this means permission to list the contents of the directory. | 33% |
| | |  | f7 | permission to execute the file (run it as a program). For directories, this means permission to access files in the directory. | 17% |
| 17 | Tu ne peux pas non plus ouvrir un fichier dedans, même avec sur ce fichier. | `man-path-resolution` | f18 | If the process does not have search permission on the current lookup directory, an EACCES error is returned | 0% |
| | |  | f19 | The first group of three is used when the effective user ID of the calling process equals the owner ID of the file. The second group of three is used when the group ID of the file either equals the effective group ID of… | 0% |
| 18 | Inversement, avec sans , tu peux ouvrir un fichier dont tu connais le nom exact. | `man-path-resolution` | f18 | If the process does not have search permission on the current lookup directory, an EACCES error is returned | 0% |
| | |  | f19 | The first group of three is used when the effective user ID of the calling process equals the owner ID of the file. The second group of three is used when the group ID of the file either equals the effective group ID of… | 0% |
| 19 | En revanche, refusera d'afficher la liste du dossier. | `gnu-mode-structure` | f5 | permission to read the file. For directories, this means permission to list the contents of the directory. | 20% |
| | |  | f6 | permission to write to (change) the file. For directories, this means permission to create and remove files in the directory. | 20% |
| 20 | Il regarde d'abord si tu es le propriétaire ( ). | `man-path-resolution` | f19 | The first group of three is used when the effective user ID of the calling process equals the owner ID of the file. The second group of three is used when the group ID of the file either equals the effective group ID of… | 67% |
| | |  | f18 | If the process does not have search permission on the current lookup directory, an EACCES error is returned | 0% |
| 21 | Sinon, il regarde si tu appartiens au groupe du fichier ( ). | `man-path-resolution` | f19 | The first group of three is used when the effective user ID of the calling process equals the owner ID of the file. The second group of three is used when the group ID of the file either equals the effective group ID of… | 40% |
| | |  | f18 | If the process does not have search permission on the current lookup directory, an EACCES error is returned | 0% |
| 22 | Dans le cas contraire, il applique les droits des autres ( ). | `man-path-resolution` | f19 | The first group of three is used when the effective user ID of the calling process equals the owner ID of the file. The second group of three is used when the group ID of the file either equals the effective group ID of… | 40% |
| | |  | f18 | If the process does not have search permission on the current lookup directory, an EACCES error is returned | 0% |
| 23 | Le programme reçoit alors le code d'erreur , que le terminal affiche sous la forme . | `glibc-errors` | f17 | “Permission denied.” The file permissions do not allow the attempted operation. | 0% |
| 24 | Ce message veut dire que le fichier existe bien, mais que tes droits actuels interdisent l'opération tentée. | `glibc-errors` | f17 | “Permission denied.” The file permissions do not allow the attempted operation. | 33% |
| 25 | ### Modifier les droits avec Pour modifier les droits d'un fichier ou d'un dossier, tu utilises la commande **chmod** (*change mode*). | `man-chmod` | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 60% |
| | |  | f10 | The operator + causes the selected file mode bits to be added to the existing file mode bits of each file; - causes them to be removed; and = causes them to be added and causes unmentioned bits to be removed | 20% |
| 26 | Elle accepte deux notations : le mode symbolique et le mode octal. | `man-chmod` | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 50% |
| | |  | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 33% |
| 27 | Seul le propriétaire du fichier ou un compte privilégié ( ) peut changer ses droits. | `man-chmod-2` | f20 | The effective UID of the calling process must match the owner of the file, or the process must be privileged (Linux: it must have the CAP_FOWNER capability). | 62% |
| 28 | #### Le mode symbolique ( , ) Le mode symbolique est très lisible parce qu'il modifie un droit précis sans toucher aux autres. | `man-chmod` | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 27% |
| | |  | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 27% |
| 29 | Il s'écrit en trois morceaux collés : qui ( , , ou ), l'opérateur, puis les droits ( , , ). | `man-chmod` | f10 | The operator + causes the selected file mode bits to be added to the existing file mode bits of each file; - causes them to be removed; and = causes them to be added and causes unmentioned bits to be removed | 29% |
| | |  | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 14% |
| 30 | L'opérateur vaut pour ajouter, pour retirer, ou pour fixer exactement. | `man-chmod` | f10 | The operator + causes the selected file mode bits to be added to the existing file mode bits of each file; - causes them to be removed; and = causes them to be added and causes unmentioned bits to be removed | 33% |
| | |  | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 0% |
| 31 | - ajoute le droit d'exécution au propriétaire uniquement. | `man-chmod` | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 20% |
| | |  | f10 | The operator + causes the selected file mode bits to be added to the existing file mode bits of each file; - causes them to be removed; and = causes them to be added and causes unmentioned bits to be removed | 20% |
| 32 | - retire le droit d'écriture au groupe et aux autres. | `man-chmod` | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 40% |
| | |  | f10 | The operator + causes the selected file mode bits to be added to the existing file mode bits of each file; - causes them to be removed; and = causes them to be added and causes unmentioned bits to be removed | 40% |
| 33 | - donne le droit de lecture à tout le monde ( vaut pour ). | `man-chmod` | f11 | read (r), write (w), execute (or search for directories) (x) | 17% |
| | |  | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 0% |
| 34 | Tu peux combiner plusieurs changements en les séparant par une virgule, sans espace : . | `man-chmod` | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 0% |
| | |  | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 0% |
| 35 | #### Le mode octal ( , ) Le mode octal utilise trois chiffres entre et : pour , et . | `gnu-numeric-modes` | f12 | The file's owner: 400 Read 200 Write 100 Execute/search | 33% |
| | |  | f13 | for example, if all three are present, the resulting 111 (in binary) is represented as the digit 7 (in octal). | 33% |
| 36 | Chaque droit vaut un nombre fixe : vaut , vaut et vaut . | `gnu-numeric-modes` | f12 | The file's owner: 400 Read 200 Write 100 Execute/search | 20% |
| | |  | f13 | for example, if all three are present, the resulting 111 (in binary) is represented as the digit 7 (in octal). | 20% |
| 37 | Pour obtenir le chiffre d'un bloc, tu additionnes les valeurs des droits voulus : - ( ) donne (tous les droits). | `gnu-numeric-modes` | f12 | The file's owner: 400 Read 200 Write 100 Execute/search | 10% |
| | |  | f13 | for example, if all three are present, the resulting 111 (in binary) is represented as the digit 7 (in octal). | 10% |
| 38 | - ( ) ne donne aucun droit ( ). | `gnu-numeric-modes` | f12 | The file's owner: 400 Read 200 Write 100 Execute/search | 0% |
| | |  | f13 | for example, if all three are present, the resulting 111 (in binary) is represented as the digit 7 (in octal). | 0% |
| 39 | Contrairement au mode symbolique, le mode octal remplace d'un coup les neuf bits de droits. | `gnu-numeric-modes` | f14 | A numeric mode is usually shorter than the corresponding symbolic mode, but it is limited in that normally it cannot take into account the previous file mode bits; it can only set them absolutely. | 30% |
| | |  | f12 | The file's owner: 400 Read 200 Write 100 Execute/search | 20% |
| 40 | Il ne tient pas compte des droits précédents. | `gnu-numeric-modes` | f14 | A numeric mode is usually shorter than the corresponding symbolic mode, but it is limited in that normally it cannot take into account the previous file mode bits; it can only set them absolutely. | 100% |
| | |  | f13 | for example, if all three are present, the resulting 111 (in binary) is represented as the digit 7 (in octal). | 25% |
| 41 | La commande **chown** (*change owner*) sert à changer le propriétaire, le groupe, ou les deux à la fois. | `gnu-chown` | f16 | If the owner is followed by a colon and a group (a group name or numeric group ID), with no spaces between them, the group ownership of the files is changed as well (to group). | 70% |
| | |  | f15 | chown changes the user and/or group ownership of each given file to new-owner | 50% |
| 42 | Sa syntaxe courante s'écrit . | `gnu-chown` | f15 | chown changes the user and/or group ownership of each given file to new-owner | 33% |
| | |  | f16 | If the owner is followed by a colon and a group (a group name or numeric group ID), with no spaces between them, the group ownership of the files is changed as well (to group). | 0% |
| 43 | Par exemple, donne le fichier à l'utilisateur et au groupe . | `gnu-chown` | f15 | chown changes the user and/or group ownership of each given file to new-owner | 60% |
| | |  | f16 | If the owner is followed by a colon and a group (a group name or numeric group ID), with no spaces between them, the group ownership of the files is changed as well (to group). | 40% |
| 44 | Seul un compte privilégié ( , via ) peut transférer un fichier à un autre utilisateur. | `man-chown-2` | f21 | Only a privileged process (Linux: one with the CAP_CHOWN capability) may change the owner of a file. | 44% |
| 45 | Seul le propriétaire ou modifie les droits avec . | `man-chmod-2` | f20 | The effective UID of the calling process must match the owner of the file, or the process must be privileged (Linux: it must have the CAP_FOWNER capability). | 50% |
| 46 | Exemple de sortie conforme au manuel GNU Coreutils et à Ubuntu 24.04 (relevé le 23 décembre 2026) : Au départ, affiche : le fichier ordinaire ( ) n'a aucun . | `gnu-ls` | f2 | The file type is one of the following characters: ‘-’ regular file | 19% |
| | |  | f1 | In addition to the name of each file, print the file type, file mode bits, number of hard links, owner name, group name, size, and timestamp | 12% |
| 47 | Exemple de sortie conforme au manuel GNU Coreutils et à Ubuntu 24.04 (relevé le 23 décembre 2026) : Au départ, affiche : le fichier ordinaire ( ) n'a aucun . | `man-chmod` | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 6% |
| | |  | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 0% |
| 48 | Exemple de sortie conforme au manuel GNU Coreutils et à Ubuntu 24.04 (relevé le 23 décembre 2026) : Avant le réglage, tout le monde pouvait modifier ( ). | `gnu-ls` | f2 | The file type is one of the following characters: ‘-’ regular file | 6% |
| | |  | f1 | In addition to the name of each file, print the file type, file mode bits, number of hard links, owner name, group name, size, and timestamp | 0% |
| 49 | Exemple de sortie conforme au manuel GNU Coreutils et à Ubuntu 24.04 (relevé le 23 décembre 2026) : Avant le réglage, tout le monde pouvait modifier ( ). | `man-chmod` | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 0% |
| | |  | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 0% |
| 50 | Exemple de sortie conforme au manuel GNU Coreutils et à Ubuntu 24.04 (relevé le 23 décembre 2026) : Avec , le dossier ( au début) n'a plus le droit . | `gnu-ls` | f2 | The file type is one of the following characters: ‘-’ regular file | 14% |
| | |  | f3 | ‘d’ directory ‘D’ door (Solaris) ‘l’ symbolic link | 7% |
| 51 | Exemple de sortie conforme au manuel GNU Coreutils et à Ubuntu 24.04 (relevé le 23 décembre 2026) : Avec , le dossier ( au début) n'a plus le droit . | `man-chmod` | f11 | read (r), write (w), execute (or search for directories) (x) | 7% |
| | |  | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 0% |
| 52 | **Symptôme :** Tu lances et le terminal affiche . | `glibc-errors` | f17 | “Permission denied.” The file permissions do not allow the attempted operation. | 0% |
| 53 | **Cause :** Le fichier est un fichier texte ordinaire ( ), sans le droit d'exécution pour ton utilisateur. | `gnu-mode-structure` | f4 | There are three kinds of permissions that a user can have for a file: | 14% |
| | |  | f5 | permission to read the file. For directories, this means permission to list the contents of the directory. | 14% |
| 54 | **Correction :** Ajoute le droit au propriétaire avec , puis relance . | `man-chmod` | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 17% |
| | |  | f10 | The operator + causes the selected file mode bits to be added to the existing file mode bits of each file; - causes them to be removed; and = causes them to be added and causes unmentioned bits to be removed | 17% |
| 55 | **Cause :** Le mode ( ) retire le bit . | `gnu-numeric-modes` | f12 | The file's owner: 400 Read 200 Write 100 Execute/search | 25% |
| | |  | f14 | A numeric mode is usually shorter than the corresponding symbolic mode, but it is limited in that normally it cannot take into account the previous file mode bits; it can only set them absolutely. | 25% |
| 56 | Or, sur un dossier, le droit est indispensable pour le traverser et accéder aux fichiers qu'il contient. | `gnu-mode-structure` | f7 | permission to execute the file (run it as a program). For directories, this means permission to access files in the directory. | 50% |
| | |  | f5 | permission to read the file. For directories, this means permission to list the contents of the directory. | 38% |
| 57 | Le premier caractère est : c'est un fichier ordinaire. | `gnu-ls` | f2 | The file type is one of the following characters: ‘-’ regular file | 80% |
| | |  | f1 | In addition to the name of each file, print the file type, file mode bits, number of hard links, owner name, group name, size, and timestamp | 20% |
| 58 | Il suffit d'ajouter à et , sans toucher à : En mode octal, additionne , , par bloc ( , , ) : #### À retenir - affiche le type ( fichier, dossier) puis les droits pour , et . | `gnu-ls` | f1 | In addition to the name of each file, print the file type, file mode bits, number of hard links, owner name, group name, size, and timestamp | 36% |
| | |  | f2 | The file type is one of the following characters: ‘-’ regular file | 21% |
| 59 | Il suffit d'ajouter à et , sans toucher à : En mode octal, additionne , , par bloc ( , , ) : #### À retenir - affiche le type ( fichier, dossier) puis les droits pour , et . | `gnu-mode-structure` | f5 | permission to read the file. For directories, this means permission to list the contents of the directory. | 14% |
| | |  | f6 | permission to write to (change) the file. For directories, this means permission to create and remove files in the directory. | 14% |
| 60 | - Sur un fichier, permet de l'exécuter comme programme. | `gnu-mode-structure` | f7 | permission to execute the file (run it as a program). For directories, this means permission to access files in the directory. | 60% |
| | |  | f4 | There are three kinds of permissions that a user can have for a file: | 20% |
| 61 | Sur un dossier, permet d'y entrer et d'accéder à ses fichiers. | `gnu-mode-structure` | f6 | permission to write to (change) the file. For directories, this means permission to create and remove files in the directory. | 33% |
| | |  | f7 | permission to execute the file (run it as a program). For directories, this means permission to access files in the directory. | 33% |
| 62 | - modifie les droits en mode symbolique ( , ) ou en mode octal ( , , , d'où et ). | `man-chmod` | f8 | chmod changes the file mode bits of each given file according to mode, which can be either a symbolic representation of changes to make, or an octal number representing the bit pattern for the new mode bits. | 83% |
| | |  | f9 | the user who owns it (u), other users in the file's group (g), other users not in the file's group (o), or all users (a). | 33% |
| 63 | - modifie les droits en mode symbolique ( , ) ou en mode octal ( , , , d'où et ). | `gnu-numeric-modes` | f12 | The file's owner: 400 Read 200 Write 100 Execute/search | 33% |
| | |  | f13 | for example, if all three are present, the resulting 111 (in binary) is represented as the digit 7 (in octal). | 33% |
| 64 | - Quand un droit manque pour ton compte, le système renvoie ( ). | `glibc-errors` | f17 | “Permission denied.” The file permissions do not allow the attempted operation. | 50% |
| 65 | - change le propriétaire ou le groupe d'un fichier. | `gnu-chown` | f15 | chown changes the user and/or group ownership of each given file to new-owner | 80% |
| | |  | f16 | If the owner is followed by a colon and a group (a group name or numeric group ID), with no spaces between them, the group ownership of the files is changed as well (to group). | 80% |

## Termes en gras absents du glossaire

- droits
- chmod
- chown

## Sorties de commande sans date de relevé

- aucune
