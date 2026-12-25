# Tableau des faits — planifier-cron

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Sous Linux, ce rôle revient à **cron**, un service système qui lance des commandes selon un calendrier précis. | `man-cron` | f1 | cron is started automatically from /etc/init.d on entering multi-user runlevels. | 17% |
| | |  | f5 | When executing commands, any output is mailed to the owner of the crontab (or to the user named in the MAILTO environment variable in the crontab, if such exists) | 17% |
| 2 | Le démon démarre automatiquement au lancement du système. | `man-cron` | f1 | cron is started automatically from /etc/init.d on entering multi-user runlevels. | 100% |
| | |  | f4 | Thus cron need not be restarted whenever a crontab file is modified. | 20% |
| 3 | Chaque minute, il se réveille et inspecte les tâches planifiées. | `man-cron` | f3 | cron then wakes up every minute, examining all stored crontabs, checking each command to see if it should be run in the current minute. | 50% |
| | |  | f1 | cron is started automatically from /etc/init.d on entering multi-user runlevels. | 0% |
| 4 | Chaque minute, il se réveille et inspecte les tâches planifiées. | `man-crontab-5` | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 17% |
| | |  | f14 | minute 0–59 hour 0–23 day of month 1–31 month 1–12 (or names, see below) day of week 0–7 (0 or 7 is Sun, or use names) | 17% |
| 5 | Il vérifie si l'une d'elles doit s'exécuter à cet instant. | `man-cron` | f3 | cron then wakes up every minute, examining all stored crontabs, checking each command to see if it should be run in the current minute. | 29% |
| | |  | f1 | cron is started automatically from /etc/init.d on entering multi-user runlevels. | 0% |
| 6 | Il vérifie si l'une d'elles doit s'exécuter à cet instant. | `man-crontab-5` | f19 | cron requires that each entry in a crontab end in a newline character. If the last entry in a crontab is missing a newline (i.e. terminated by EOF), cron will consider the crontab (at least partially) broken. | 14% |
| | |  | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 0% |
| 7 | Chaque utilisateur dispose de sa propre table de planification, appelée **crontab** (contraction de *cron table*). | `man-crontab-1` | f7 | crontab is the program used to install, deinstall or list the tables used to drive the cron(8) daemon in Vixie Cron. Each user can have their own crontab, and though these are files in /var/spool/cron/crontabs, they are… | 20% |
| | |  | f8 | The -l option causes the current crontab to be displayed on standard output. | 10% |
| 8 | Le système range ces fichiers dans . | `man-cron` | f1 | cron is started automatically from /etc/init.d on entering multi-user runlevels. | 33% |
| | |  | f2 | cron searches its spool area (/var/spool/cron/crontabs) for crontab files (which are named after accounts in /etc/passwd); crontabs found are loaded into memory. | 33% |
| 9 | Le système range ces fichiers dans . | `man-crontab-1` | f7 | crontab is the program used to install, deinstall or list the tables used to drive the cron(8) daemon in Vixie Cron. Each user can have their own crontab, and though these are files in /var/spool/cron/crontabs, they are… | 33% |
| | |  | f8 | The -l option causes the current crontab to be displayed on standard output. | 0% |
| 10 | Tu ne dois jamais modifier ces fichiers directement avec un éditeur classique. | `man-crontab-1` | f7 | crontab is the program used to install, deinstall or list the tables used to drive the cron(8) daemon in Vixie Cron. Each user can have their own crontab, and though these are files in /var/spool/cron/crontabs, they are… | 29% |
| | |  | f8 | The -l option causes the current crontab to be displayed on standard output. | 0% |
| 11 | Utilise toujours la commande pour les gérer en sécurité : - (*list*) affiche ta crontab actuelle sur **stdout** (la sortie standard). | `man-crontab-1` | f8 | The -l option causes the current crontab to be displayed on standard output. | 42% |
| | |  | f7 | crontab is the program used to install, deinstall or list the tables used to drive the cron(8) daemon in Vixie Cron. Each user can have their own crontab, and though these are files in /var/spool/cron/crontabs, they are… | 25% |
| 12 | - (*edit*) ouvre ta crontab dans ton éditeur par défaut (comme ou ). | `man-crontab-1` | f9 | The -e option is used to edit the current crontab using the editor specified by the VISUAL or EDITOR environment variables. After you exit from the editor, the modified crontab will be installed automatically. | 50% |
| | |  | f7 | crontab is the program used to install, deinstall or list the tables used to drive the cron(8) daemon in Vixie Cron. Each user can have their own crontab, and though these are files in /var/spool/cron/crontabs, they are… | 17% |
| 13 | Elle vérifie la syntaxe et installe la nouvelle table dès que tu quittes l'éditeur. | `man-crontab-1` | f7 | crontab is the program used to install, deinstall or list the tables used to drive the cron(8) daemon in Vixie Cron. Each user can have their own crontab, and though these are files in /var/spool/cron/crontabs, they are… | 12% |
| | |  | f9 | The -e option is used to edit the current crontab using the editor specified by the VISUAL or EDITOR environment variables. After you exit from the editor, the modified crontab will be installed automatically. | 12% |
| 14 | - (*remove*) supprime ta crontab actuelle. | `man-crontab-1` | f7 | crontab is the program used to install, deinstall or list the tables used to drive the cron(8) daemon in Vixie Cron. Each user can have their own crontab, and though these are files in /var/spool/cron/crontabs, they are… | 50% |
| | |  | f8 | The -l option causes the current crontab to be displayed on standard output. | 50% |
| 15 | Dès que tu sauvegardes et quittes l'éditeur avec , le démon détecte le changement et recharge ta table en mémoire. | `man-cron` | f1 | cron is started automatically from /etc/init.d on entering multi-user runlevels. | 10% |
| | |  | f2 | cron searches its spool area (/var/spool/cron/crontabs) for crontab files (which are named after accounts in /etc/passwd); crontabs found are loaded into memory. | 10% |
| 16 | Tu n'as pas besoin de redémarrer le service. | `man-cron` | f4 | Thus cron need not be restarted whenever a crontab file is modified. | 25% |
| | |  | f1 | cron is started automatically from /etc/init.d on entering multi-user runlevels. | 0% |
| 17 | ### Le format des 5 champs horaires Une ligne de tâche dans une crontab utilisateur suit toujours la même structure. | `man-crontab-5` | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 36% |
| | |  | f19 | cron requires that each entry in a crontab end in a newline character. If the last entry in a crontab is missing a newline (i.e. terminated by EOF), cron will consider the crontab (at least partially) broken. | 18% |
| 18 | Elle commence par cinq champs de temps séparés par des espaces ou des tabulations. | `man-crontab-5` | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 29% |
| | |  | f14 | minute 0–59 hour 0–23 day of month 1–31 month 1–12 (or names, see below) day of week 0–7 (0 or 7 is Sun, or use names) | 14% |
| 19 | La commande complète à exécuter vient juste après : Chaque champ accepte une plage précise de nombres entiers : \| Champ \| Plage autorisée \| Signification \| \| --- \| --- \| --- \| \| \| à \| La minute exacte dans l'… | `man-crontab-5` | f14 | minute 0–59 hour 0–23 day of month 1–31 month 1–12 (or names, see below) day of week 0–7 (0 or 7 is Sun, or use names) | 15% |
| | |  | f15 | A field may be an asterisk (*), which always stands for ``first-last''. | 15% |
| 20 | - La barre oblique après une étoile ( ) définit un pas régulier, comme pour toutes les 15 minutes. | `man-crontab-5` | f16 | Steps are also permitted after an asterisk, so if you want to say ``every two hours'', just use ``*/2''. | 33% |
| | |  | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 11% |
| 21 | - Une virgule sépare une liste de valeurs ( ), et un tiret indique un intervalle inclusif ( ). | `man-crontab-5` | f15 | A field may be an asterisk (*), which always stands for ``first-last''. | 12% |
| | |  | f17 | Ranges of numbers are allowed. Ranges are two numbers separated with a hyphen. The specified range is inclusive. For example, 8-11 for an ``hours'' entry specifies execution at hours 8, 9, 10 and 11. Lists are allowed. … | 12% |
| 22 | Une ligne qui commence par est un commentaire ignoré par . | `man-crontab-5` | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 25% |
| | |  | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 25% |
| 23 | Ne place jamais de commentaire sur la même ligne qu'une commande. | `man-crontab-5` | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 29% |
| | |  | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 29% |
| 24 | l'enverrait sinon comme argument à ta commande. | `man-crontab-5` | f19 | cron requires that each entry in a crontab end in a newline character. If the last entry in a crontab is missing a newline (i.e. terminated by EOF), cron will consider the crontab (at least partially) broken. | 40% |
| | |  | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 20% |
| 25 | Termine aussi toujours ta dernière ligne par un retour à la ligne, sinon juge la crontab invalide. | `man-crontab-5` | f19 | cron requires that each entry in a crontab end in a newline character. If the last entry in a crontab is missing a newline (i.e. terminated by EOF), cron will consider the crontab (at least partially) broken. | 40% |
| | |  | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 30% |
| 26 | Si tu restreins et (sans ), la tâche tourne dès que l'un **ou** l'autre correspond. | `man-crontab-5` | f18 | If both fields are restricted (i.e., don't start with *), the command will be run when either field matches the current time. | 57% |
| | |  | f16 | Steps are also permitted after an asterisk, so if you want to say ``every two hours'', just use ``*/2''. | 14% |
| 27 | Par exemple, tourne le 1er et le 15 du mois, **et aussi** tous les vendredis à 4 h 30. | `man-crontab-5` | f14 | minute 0–59 hour 0–23 day of month 1–31 month 1–12 (or names, see below) day of week 0–7 (0 or 7 is Sun, or use names) | 14% |
| | |  | f18 | If both fields are restricted (i.e., don't start with *), the command will be run when either field matches the current time. | 14% |
| 28 | Il utilise par défaut et ne charge pas ton fichier . | `man-crontab-5` | f19 | cron requires that each entry in a crontab end in a newline character. If the last entry in a crontab is missing a newline (i.e. terminated by EOF), cron will consider the crontab (at least partially) broken. | 25% |
| | |  | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 0% |
| 29 | De plus, par défaut, impose son propre **PATH** (les dossiers où chercher les programmes) à ses processus enfants au lieu d'hériter de ton terminal. | `man-cron` | f6 | Don't set PATH for child processes. Let it inherit instead. | 42% |
| | |  | f5 | When executing commands, any output is mailed to the owner of the crontab (or to the user named in the MAILTO environment variable in the crontab, if such exists) | 8% |
| 30 | Ensuite, démarre la tâche depuis ton dossier personnel ( ), et non depuis le dossier de ton projet. | `man-crontab-5` | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 12% |
| | |  | f12 | Several environment variables are set up automatically by the cron(8) daemon. SHELL is set to /bin/sh, and LOGNAME and HOME are set from the /etc/passwd line of the crontab's owner. PATH is inherited from the environmen… | 12% |
| 31 | Tu peux aussi redéfinir en haut de ta crontab, mais sans ni . | `man-crontab-5` | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 17% |
| | |  | f12 | Several environment variables are set up automatically by the cron(8) daemon. SHELL is set to /bin/sh, and LOGNAME and HOME are set from the /etc/passwd line of the crontab's owner. PATH is inherited from the environmen… | 17% |
| 32 | En effet, la crontab ne remplace pas les variables dans ces définitions. | `man-crontab-5` | f12 | Several environment variables are set up automatically by the cron(8) daemon. SHELL is set to /bin/sh, and LOGNAME and HOME are set from the /etc/passwd line of the crontab's owner. PATH is inherited from the environmen… | 40% |
| | |  | f20 | The value string is not parsed for environmental substitutions or replacement of variables or tilde(~) expansion | 40% |
| 33 | Enfin, par défaut, envoie par mail local toute sortie écrite sur **stdout** ou **stderr** (la sortie d'erreur). | `man-cron` | f5 | When executing commands, any output is mailed to the owner of the crontab (or to the user named in the MAILTO environment variable in the crontab, if such exists) | 45% |
| | |  | f6 | Don't set PATH for child processes. Let it inherit instead. | 9% |
| 34 | Redirige donc les deux flux vers un **log** (journal d'événements) avec . | `gnu-bash-redirections` | f22 | because the standard error was made a copy of the standard output before the standard output was redirected to dirlist. | 12% |
| | |  | f21 | This is semantically equivalent to >>word 2>&1 | 0% |
| 35 | Ensuite, copie le flux d'erreur ( ) vers la sortie standard ( ), déjà dirigée vers le fichier. | `gnu-bash-redirections` | f22 | because the standard error was made a copy of the standard output before the standard output was redirected to dirlist. | 50% |
| | |  | f21 | This is semantically equivalent to >>word 2>&1 | 40% |
| 36 | Place toujours avant , sinon reste dirigé vers l'ancienne sortie. | `gnu-bash-redirections` | f22 | because the standard error was made a copy of the standard output before the standard output was redirected to dirlist. | 22% |
| | |  | f21 | This is semantically equivalent to >>word 2>&1 | 11% |
| 37 | Exemple conforme aux pages de manuel Ubuntu ( et ), vérifié le 23 décembre 2026 : Dans , la minute vaut et l'heure vaut . | `man-crontab-5` | f14 | minute 0–59 hour 0–23 day of month 1–31 month 1–12 (or names, see below) day of week 0–7 (0 or 7 is Sun, or use names) | 9% |
| | |  | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 0% |
| 38 | Les trois étoiles couvrent tous les jours, tous les mois et tous les jours de la semaine. | `man-crontab-5` | f14 | minute 0–59 hour 0–23 day of month 1–31 month 1–12 (or names, see below) day of week 0–7 (0 or 7 is Sun, or use names) | 29% |
| | |  | f18 | If both fields are restricted (i.e., don't start with *), the command will be run when either field matches the current time. | 29% |
| 39 | Elle ajoute cette ligne dans sa crontab : La notation dans le premier champ déclenche la commande aux minutes , , et de chaque heure. | `man-crontab-5` | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 45% |
| | |  | f19 | cron requires that each entry in a crontab end in a newline character. If the last entry in a crontab is missing a newline (i.e. terminated by EOF), cron will consider the crontab (at least partially) broken. | 27% |
| 40 | (Sous Ubuntu, exécute par défaut avec , qui afficherait de la même façon.) Aïcha veut vérifier que ses logs capturent les messages normaux et les erreurs. | `man-crontab-5` | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 0% |
| | |  | f12 | Several environment variables are set up automatically by the cron(8) daemon. SHELL is set to /bin/sh, and LOGNAME and HOME are set from the /etc/passwd line of the crontab's owner. PATH is inherited from the environmen… | 0% |
| 41 | Elle teste la redirection de son script de sauvegarde dans le bon ordre : Sortie relevée le 23 décembre 2026 : Les deux lignes ( et ) se retrouvent bien dans . | `gnu-bash-redirections` | f21 | This is semantically equivalent to >>word 2>&1 | 7% |
| | |  | f22 | because the standard error was made a copy of the standard output before the standard output was redirected to dirlist. | 0% |
| 42 | **Cause :** impose un restreint à ses processus enfants et démarre dans ton dossier personnel ( ), pas dans le dossier du projet. | `man-cron` | f6 | Don't set PATH for child processes. Let it inherit instead. | 22% |
| | |  | f1 | cron is started automatically from /etc/init.d on entering multi-user runlevels. | 11% |
| 43 | **Cause :** impose un restreint à ses processus enfants et démarre dans ton dossier personnel ( ), pas dans le dossier du projet. | `man-crontab-5` | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 0% |
| | |  | f12 | Several environment variables are set up automatically by the cron(8) daemon. SHELL is set to /bin/sh, and LOGNAME and HOME are set from the /etc/passwd line of the crontab's owner. PATH is inherited from the environmen… | 0% |
| 44 | **Cause :** Tu as oublié le retour à la ligne après la dernière commande, ou un champ dépasse sa plage autorisée. | `man-crontab-1` | f7 | crontab is the program used to install, deinstall or list the tables used to drive the cron(8) daemon in Vixie Cron. Each user can have their own crontab, and though these are files in /var/spool/cron/crontabs, they are… | 9% |
| | |  | f8 | The -l option causes the current crontab to be displayed on standard output. | 0% |
| 45 | **Cause :** Tu as oublié le retour à la ligne après la dernière commande, ou un champ dépasse sa plage autorisée. | `man-crontab-5` | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 27% |
| | |  | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 27% |
| 46 | **Correction :** Appuie toujours sur à la fin de ta dernière ligne pour poser un retour à la ligne. | `man-crontab-5` | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 25% |
| | |  | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 25% |
| 47 | vérifie ensuite la syntaxe à la fermeture et n'installe la table que si elle est valide. | `man-crontab-1` | f9 | The -e option is used to edit the current crontab using the editor specified by the VISUAL or EDITOR environment variables. After you exit from the editor, the modified crontab will be installed automatically. | 14% |
| | |  | f7 | crontab is the program used to install, deinstall or list the tables used to drive the cron(8) daemon in Vixie Cron. Each user can have their own crontab, and though these are files in /var/spool/cron/crontabs, they are… | 0% |
| 48 | #### À retenir - Le démon vérifie chaque minute les tâches inscrites dans les crontabs en mémoire. | `man-cron` | f3 | cron then wakes up every minute, examining all stored crontabs, checking each command to see if it should be run in the current minute. | 44% |
| | |  | f2 | cron searches its spool area (/var/spool/cron/crontabs) for crontab files (which are named after accounts in /etc/passwd); crontabs found are loaded into memory. | 22% |
| 49 | #### À retenir - Le démon vérifie chaque minute les tâches inscrites dans les crontabs en mémoire. | `man-crontab-5` | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 11% |
| | |  | f14 | minute 0–59 hour 0–23 day of month 1–31 month 1–12 (or names, see below) day of week 0–7 (0 or 7 is Sun, or use names) | 11% |
| 50 | - Gère ta table avec (afficher) et (modifier), sans éditer les fichiers système à la main. | `man-crontab-1` | f7 | crontab is the program used to install, deinstall or list the tables used to drive the cron(8) daemon in Vixie Cron. Each user can have their own crontab, and though these are files in /var/spool/cron/crontabs, they are… | 12% |
| | |  | f8 | The -l option causes the current crontab to be displayed on standard output. | 0% |
| 51 | - Une ligne suit l'ordre , avec pour « tout » et pour un intervalle régulier. | `man-crontab-5` | f11 | Lines whose first non-space character is a hash-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as cron commands, since they will be taken to be part of the command. | 17% |
| | |  | f13 | Each line has five time and date fields, followed by a command, followed by a newline character ('\n'). | 17% |
| 52 | - Utilise toujours des chemins absolus et ajoute pour garder la trace des erreurs. | `man-cron` | f1 | cron is started automatically from /etc/init.d on entering multi-user runlevels. | 0% |
| | |  | f2 | cron searches its spool area (/var/spool/cron/crontabs) for crontab files (which are named after accounts in /etc/passwd); crontabs found are loaded into memory. | 0% |
| 53 | - Utilise toujours des chemins absolus et ajoute pour garder la trace des erreurs. | `gnu-bash-redirections` | f21 | This is semantically equivalent to >>word 2>&1 | 12% |
| | |  | f22 | because the standard error was made a copy of the standard output before the standard output was redirected to dirlist. | 0% |

## Termes en gras absents du glossaire

- cron
- démon
- crontab
- et aussi

## Sorties de commande sans date de relevé

- lecon.mdx:75
