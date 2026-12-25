# Tableau des faits — processus

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le système lui attribue un espace mémoire séparé pour éviter qu'il ne gêne les autres programmes. | `man-fork` | f23 | The child process and the parent process run in separate memory spaces. | 27% |
| 2 | On l'appelle le **PID** (identifiant de processus, *Process ID*). | `man-ps` | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 60% |
| | |  | f5 | a number representing the process ID | 60% |
| 3 | ### Observer les processus : et Pour savoir ce qui tourne à un instant précis, utilise la commande . | `man-ps` | f1 | ps displays information about a selection of the active processes. If you want a repetitive update of the selection and the displayed information, use top instead. | 25% |
| | |  | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 12% |
| 4 | Sans option, affiche uniquement les processus liés à ton utilisateur et à ton terminal. | `man-ps` | f3 | An alternate description is that this option causes ps to list all processes owned by you (same EUID as ps), or to list all processes when used together with the a option. | 71% |
| | |  | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 57% |
| 5 | Elle montre quatre colonnes : , (le terminal), (temps processeur) et (la commande). | `man-ps` | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 14% |
| | |  | f3 | An alternate description is that this option causes ps to list all processes owned by you (same EUID as ps), or to list all processes when used together with the a option. | 14% |
| 6 | Dans ce cas, tape : - L'option élargit la liste aux processus des autres utilisateurs attachés à un terminal. | `man-ps` | f3 | An alternate description is that this option causes ps to list all processes owned by you (same EUID as ps), or to list all processes when used together with the a option. | 30% |
| | |  | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 20% |
| 7 | - L'option ajoute les processus qui tournent sans terminal, comme les services du système. | `man-ps` | f3 | An alternate description is that this option causes ps to list all processes owned by you (same EUID as ps), or to list all processes when used together with the a option. | 38% |
| | |  | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 25% |
| 8 | - L'option affiche un format détaillé orienté utilisateur. | `man-ps` | f3 | An alternate description is that this option causes ps to list all processes owned by you (same EUID as ps), or to list all processes when used together with the a option. | 83% |
| | |  | f4 | Display user-oriented format. | 83% |
| 9 | Tu y lis (compte), (processeur), (mémoire), (état) et (commande complète). | `man-ps` | f1 | ps displays information about a selection of the active processes. If you want a repetitive update of the selection and the displayed information, use top instead. | 0% |
| | |  | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 0% |
| 10 | La commande prend une photo figée au moment où tu appuies sur Entrée. | `man-ps` | f1 | ps displays information about a selection of the active processes. If you want a repetitive update of the selection and the displayed information, use top instead. | 0% |
| | |  | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 0% |
| 11 | Pour surveiller l'évolution en direct, lance plutôt . | `man-ps` | f1 | ps displays information about a selection of the active processes. If you want a repetitive update of the selection and the displayed information, use top instead. | 0% |
| | |  | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 0% |
| 12 | Pour surveiller l'évolution en direct, lance plutôt . | `man-top` | f6 | The top program provides a dynamic real-time view of a running system. It can display system summary information as well as a list of processes or threads currently being managed by the Linux kernel. | 0% |
| | |  | f7 | When operating top, the two most important keys are the help (h or ?) key and quit (‘q’) key. Alternatively, you could simply use the traditional interrupt key (^C) when you're done. | 0% |
| 13 | En haut figure un résumé du processeur et de la mémoire, suivi de la liste des processus actifs. | `man-top` | f6 | The top program provides a dynamic real-time view of a running system. It can display system summary information as well as a list of processes or threads currently being managed by the Linux kernel. | 33% |
| | |  | f7 | When operating top, the two most important keys are the help (h or ?) key and quit (‘q’) key. Alternatively, you could simply use the traditional interrupt key (^C) when you're done. | 0% |
| 14 | Dans , tu interagis directement au clavier : - Appuie sur pour trier par processeur ( ), ou sur pour trier par mémoire ( ). | `man-top` | f6 | The top program provides a dynamic real-time view of a running system. It can display system summary information as well as a list of processes or threads currently being managed by the Linux kernel. | 14% |
| | |  | f7 | When operating top, the two most important keys are the help (h or ?) key and quit (‘q’) key. Alternatively, you could simply use the traditional interrupt key (^C) when you're done. | 0% |
| 15 | - Appuie sur pour trier par , ou sur pour trier par temps cumulé ( ). | `man-top` | f6 | The top program provides a dynamic real-time view of a running system. It can display system summary information as well as a list of processes or threads currently being managed by the Linux kernel. | 25% |
| | |  | f7 | When operating top, the two most important keys are the help (h or ?) key and quit (‘q’) key. Alternatively, you could simply use the traditional interrupt key (^C) when you're done. | 0% |
| 16 | - Appuie sur pour inverser l'ordre du tri (du plus petit au plus grand, ou l'inverse). | `man-top` | f8 | command sorted-field supported A start time (non-display) No M %MEM Yes N PID Yes P %CPU Yes T TIME+ Yes | 14% |
| | |  | f9 | Using this interactive command you can alternate between high-to-low and low-to-high sorts. | 14% |
| 17 | - Appuie sur (ou ) pour quitter et retrouver ton invite de commande. | `man-top` | f7 | When operating top, the two most important keys are the help (h or ?) key and quit (‘q’) key. Alternatively, you could simply use the traditional interrupt key (^C) when you're done. | 20% |
| | |  | f6 | The top program provides a dynamic real-time view of a running system. It can display system summary information as well as a list of processes or threads currently being managed by the Linux kernel. | 0% |
| 18 | ### Arrêter un programme : et Sous Linux, le système communique avec les processus en leur envoyant un **signal** (*signal*). | `man-kill` | f10 | The default signal for kill is TERM. | 30% |
| | |  | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 10% |
| 19 | ### Arrêter un programme : et Sous Linux, le système communique avec les processus en leur envoyant un **signal** (*signal*). | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 30% |
| | |  | f21 | SIGKILL 9 9 9 9 | 30% |
| 20 | Chaque signal possède un nom et un numéro. | `man-kill` | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 60% |
| | |  | f12 | List signal names. This option has optional argument, which will convert signal number to signal name, or other way round. | 60% |
| 21 | Chaque signal possède un nom et un numéro. | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 20% |
| | |  | f21 | SIGKILL 9 9 9 9 | 20% |
| 22 | Ce raccourci envoie le signal (numéro , interruption clavier). | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 50% |
| | |  | f21 | SIGKILL 9 9 9 9 | 17% |
| 23 | Ce raccourci envoie le signal (numéro , interruption clavier). | `bash-signals` | f15 | Usually generated by ‘^C’ | 17% |
| 24 | Par défaut, demande au programme de s'interrompre aussitôt. | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 20% |
| | |  | f21 | SIGKILL 9 9 9 9 | 20% |
| 25 | Un script Python qui le reçoit lève par défaut une exception (s'il ne l'intercepte pas) et s'arrête. | `python-exceptions` | f24 | Raised when the user hits the interrupt key (normally Control-C or Delete). | 22% |
| 26 | Le shell interactif, lui, attrape ce signal pour te rendre la main sans se fermer. | `bash-signals` | f15 | Usually generated by ‘^C’ | 50% |
| 27 | Si le programme tourne dans un autre terminal ou en arrière-plan, ne l'atteint pas. | `bash-job-control` | f16 | When Bash starts a job asynchronously, it prints a line that looks like: [1] 25647 indicating that this job is job number 1 and that the process ID of the last process in the pipeline associated with this job is 25647. | 29% |
| | |  | f17 | Background processes are those whose process group ID differs from the controlling terminal’s; such processes are immune to keyboard-generated signals. | 29% |
| 28 | Envoie alors un signal avec suivi de son . | `man-kill` | f10 | The default signal for kill is TERM. | 50% |
| | |  | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 25% |
| 29 | Par défaut, envoie le signal (numéro ). | `man-kill` | f10 | The default signal for kill is TERM. | 75% |
| | |  | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 50% |
| 30 | Par défaut, envoie le signal (numéro ). | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 50% |
| | |  | f21 | SIGKILL 9 9 9 9 | 50% |
| 31 | Ce signal demande poliment au programme de terminer. | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 20% |
| | |  | f21 | SIGKILL 9 9 9 9 | 20% |
| 32 | Le programme peut l'intercepter pour sauvegarder un fichier ou fermer une connexion avant de quitter. | `man-signal` | f14 | The signals SIGKILL and SIGSTOP cannot be caught, blocked, or ignored. | 11% |
| | |  | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 0% |
| 33 | En dernier recours, envoie (numéro ) avec ou . | `man-kill` | f10 | The default signal for kill is TERM. | 25% |
| | |  | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 25% |
| 34 | En dernier recours, envoie (numéro ) avec ou . | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 25% |
| | |  | f21 | SIGKILL 9 9 9 9 | 25% |
| 35 | Le noyau exécute directement : aucun programme ne peut ni l'intercepter, ni le bloquer, ni l'ignorer. | `man-signal` | f14 | The signals SIGKILL and SIGSTOP cannot be caught, blocked, or ignored. | 11% |
| | |  | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 0% |
| 36 | Pour consulter la liste complète des signaux disponibles sur ta machine, tape . | `man-kill` | f12 | List signal names. This option has optional argument, which will convert signal number to signal name, or other way round. | 43% |
| | |  | f10 | The default signal for kill is TERM. | 0% |
| 37 | Le shell attend qu'elle finisse avant de t'afficher une nouvelle invite. | `bash-job-control` | f16 | When Bash starts a job asynchronously, it prints a line that looks like: [1] 25647 indicating that this job is job number 1 and that the process ID of the last process in the pipeline associated with this job is 25647. | 0% |
| | |  | f17 | Background processes are those whose process group ID differs from the controlling terminal’s; such processes are immune to keyboard-generated signals. | 0% |
| 38 | Il affiche son numéro de tâche (*job*) entre crochets, suivi de son , par exemple . | `bash-job-control` | f16 | When Bash starts a job asynchronously, it prints a line that looks like: [1] 25647 indicating that this job is job number 1 and that the process ID of the last process in the pipeline associated with this job is 25647. | 88% |
| | |  | f17 | Background processes are those whose process group ID differs from the controlling terminal’s; such processes are immune to keyboard-generated signals. | 0% |
| 39 | Autre point clé : les processus en arrière-plan ignorent les signaux clavier comme . | `bash-job-control` | f17 | Background processes are those whose process group ID differs from the controlling terminal’s; such processes are immune to keyboard-generated signals. | 50% |
| | |  | f16 | When Bash starts a job asynchronously, it prints a line that looks like: [1] 25647 indicating that this job is job number 1 and that the process ID of the last process in the pipeline associated with this job is 25647. | 20% |
| 40 | Pour suivre ce qui tourne en arrière-plan dans ton terminal courant : - affiche les tâches actives du shell avec leur numéro entre crochets ( , …). | `bash-job-control` | f16 | When Bash starts a job asynchronously, it prints a line that looks like: [1] 25647 indicating that this job is job number 1 and that the process ID of the last process in the pipeline associated with this job is 25647. | 43% |
| | |  | f17 | Background processes are those whose process group ID differs from the controlling terminal’s; such processes are immune to keyboard-generated signals. | 14% |
| 41 | Pour suivre ce qui tourne en arrière-plan dans ton terminal courant : - affiche les tâches actives du shell avec leur numéro entre crochets ( , …). | `bash-job-builtins` | f18 | The first form lists the active jobs. | 29% |
| | |  | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 14% |
| 42 | Ajoute ( ) pour voir aussi le de chaque tâche. | `bash-job-builtins` | f18 | The first form lists the active jobs. | 20% |
| | |  | f20 | Each id may be a job specification jobspec or process ID pid. | 20% |
| 43 | - (*foreground*) ramène la tâche courante au premier plan. | `bash-job-builtins` | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 67% |
| | |  | f18 | The first form lists the active jobs. | 0% |
| 44 | Si tu as plusieurs tâches, précise son numéro avec , par exemple . | `bash-job-control` | f16 | When Bash starts a job asynchronously, it prints a line that looks like: [1] 25647 indicating that this job is job number 1 and that the process ID of the last process in the pipeline associated with this job is 25647. | 40% |
| | |  | f17 | Background processes are those whose process group ID differs from the controlling terminal’s; such processes are immune to keyboard-generated signals. | 0% |
| 45 | Si tu as plusieurs tâches, précise son numéro avec , par exemple . | `bash-job-builtins` | f18 | The first form lists the active jobs. | 20% |
| | |  | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 0% |
| 46 | - La commande interne de Bash accepte aussi bien un qu'un numéro de tâche comme . | `bash-job-builtins` | f20 | Each id may be a job specification jobspec or process ID pid. | 50% |
| | |  | f18 | The first form lists the active jobs. | 20% |
| 47 | Exemple conforme au manuel officiel GNU Bash ( et ), sortie relevée le 23 décembre 2026 : La ligne confirme que le job tourne en arrière-plan avec le . | `bash-job-control` | f16 | When Bash starts a job asynchronously, it prints a line that looks like: [1] 25647 indicating that this job is job number 1 and that the process ID of the last process in the pipeline associated with this job is 25647. | 31% |
| | |  | f17 | Background processes are those whose process group ID differs from the controlling terminal’s; such processes are immune to keyboard-generated signals. | 6% |
| 48 | Le serveur affiche ensuite son message de démarrage, puis montre l'état et le . | `bash-job-builtins` | f18 | The first form lists the active jobs. | 0% |
| | |  | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 0% |
| 49 | Enfin, envoie (15) et Bash signale la fin du job ( ). | `bash-job-builtins` | f20 | Each id may be a job specification jobspec or process ID pid. | 33% |
| | |  | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 17% |
| 50 | Exemple conforme à la page man officielle d'Ubuntu, sortie relevée le 23 décembre 2026 : La première ligne montre que (PID ) utilise du processeur ( ). | `man-ps` | f1 | ps displays information about a selection of the active processes. If you want a repetitive update of the selection and the displayed information, use top instead. | 6% |
| | |  | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 6% |
| 51 | Aïcha peut aussi lancer , appuyer sur pour trier par processeur, puis quitter avec . | `man-top` | f7 | When operating top, the two most important keys are the help (h or ?) key and quit (‘q’) key. Alternatively, you could simply use the traditional interrupt key (^C) when you're done. | 11% |
| | |  | f6 | The top program provides a dynamic real-time view of a running system. It can display system summary information as well as a list of processes or threads currently being managed by the Linux kernel. | 0% |
| 52 | En dernier recours, elle force l'arrêt avec : Cette fois, le noyau termine immédiatement le processus , et la charge du processeur retombe. | `man-kill` | f10 | The default signal for kill is TERM. | 8% |
| | |  | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 0% |
| 53 | En dernier recours, elle force l'arrêt avec : Cette fois, le noyau termine immédiatement le processus , et la charge du processeur retombe. | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 8% |
| | |  | f21 | SIGKILL 9 9 9 9 | 8% |
| 54 | Exemple conforme au manuel GNU Bash ( et ) et au module de Python, sortie relevée le 23 décembre 2026 : Une fois exécuté, le serveur revient au premier plan. | `bash-job-builtins` | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 12% |
| | |  | f20 | Each id may be a job specification jobspec or process ID pid. | 6% |
| 55 | Exemple conforme au manuel GNU Bash ( et ) et au module de Python, sortie relevée le 23 décembre 2026 : Une fois exécuté, le serveur revient au premier plan. | `bash-signals` | f15 | Usually generated by ‘^C’ | 12% |
| 56 | Il reçoit alors ( ), qui envoie . | `bash-job-builtins` | f18 | The first form lists the active jobs. | 0% |
| | |  | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 0% |
| 57 | Il reçoit alors ( ), qui envoie . | `bash-signals` | f15 | Usually generated by ‘^C’ | 0% |
| 58 | Le module intercepte l'exception , affiche ce message et rend l'invite de commande. | `python-exceptions` | f24 | Raised when the user hits the interrupt key (normally Control-C or Delete). | 12% |
| 59 | **Cause :** envoie , que le noyau exécute brutalement sans prévenir le programme. | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 0% |
| | |  | f21 | SIGKILL 9 9 9 9 | 0% |
| 60 | **Correction :** Commence par (au premier plan) ou ( par défaut). | `man-kill` | f10 | The default signal for kill is TERM. | 20% |
| | |  | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 0% |
| 61 | Elle est immunisée contre les signaux clavier comme ( ). | `bash-job-control` | f17 | Background processes are those whose process group ID differs from the controlling terminal’s; such processes are immune to keyboard-generated signals. | 60% |
| | |  | f16 | When Bash starts a job asynchronously, it prints a line that looks like: [1] 25647 indicating that this job is job number 1 and that the process ID of the last process in the pipeline associated with this job is 25647. | 0% |
| 62 | Arrête-la ensuite avec (ou ), ou ramène-la au premier plan avec avant d'appuyer sur . | `bash-job-builtins` | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 43% |
| | |  | f18 | The first form lists the active jobs. | 0% |
| 63 | Raisonnement : affiche les tâches actives du terminal courant avec leur numéro ( ) et leur . | `bash-job-builtins` | f18 | The first form lists the active jobs. | 38% |
| | |  | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 12% |
| 64 | Ensuite, (ou ) envoie (15), qui arrête le serveur proprement. | `man-kill` | f10 | The default signal for kill is TERM. | 20% |
| | |  | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 0% |
| 65 | Ensuite, (ou ) envoie (15), qui arrête le serveur proprement. | `bash-job-builtins` | f18 | The first form lists the active jobs. | 0% |
| | |  | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 0% |
| 66 | Raisonnement : envoie (signal ), qu'un programme bloqué peut ignorer ou ne pas traiter. | `man-kill` | f10 | The default signal for kill is TERM. | 22% |
| | |  | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 22% |
| 67 | Raisonnement : envoie (signal ), qu'un programme bloqué peut ignorer ou ne pas traiter. | `man-signal` | f14 | The signals SIGKILL and SIGSTOP cannot be caught, blocked, or ignored. | 22% |
| | |  | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 0% |
| 68 | Le noyau l'exécute sans laisser le processus l'intercepter. | `man-kill` | f10 | The default signal for kill is TERM. | 20% |
| | |  | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 0% |
| 69 | Le noyau l'exécute sans laisser le processus l'intercepter. | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 20% |
| | |  | f21 | SIGKILL 9 9 9 9 | 20% |
| 70 | #### À retenir - Tout programme actif est un **processus** identifié par un **PID** unique. | `man-ps` | f5 | a number representing the process ID | 38% |
| | |  | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 25% |
| 71 | donne une vue en direct ( : CPU, : mémoire, : quitter). | `man-ps` | f2 | By default, ps selects all processes with the same effective user ID (euid=EUID) as the current user and associated with the same terminal as the invoker. It displays the process ID (pid=PID), the terminal associated wi… | 17% |
| | |  | f4 | Display user-oriented format. | 17% |
| 72 | donne une vue en direct ( : CPU, : mémoire, : quitter). | `man-top` | f6 | The top program provides a dynamic real-time view of a running system. It can display system summary information as well as a list of processes or threads currently being managed by the Linux kernel. | 50% |
| | |  | f7 | When operating top, the two most important keys are the help (h or ?) key and quit (‘q’) key. Alternatively, you could simply use the traditional interrupt key (^C) when you're done. | 17% |
| 73 | - envoie ( ) au premier plan ; envoie ( , arrêt propre) ; envoie ( , dernier recours). | `man-kill` | f10 | The default signal for kill is TERM. | 14% |
| | |  | f11 | Alternate signals may be specified in three ways: -9, -SIGKILL or -KILL. | 0% |
| 74 | - envoie ( ) au premier plan ; envoie ( , arrêt propre) ; envoie ( , dernier recours). | `man-signal` | f13 | SIGINT 2 2 2 2 SIGQUIT 3 3 3 3 | 0% |
| | |  | f21 | SIGKILL 9 9 9 9 | 0% |
| 75 | - envoie ( ) au premier plan ; envoie ( , arrêt propre) ; envoie ( , dernier recours). | `bash-signals` | f15 | Usually generated by ‘^C’ | 29% |
| 76 | - lance une commande en arrière-plan ; liste les tâches et en ramène une au premier plan. | `bash-job-control` | f16 | When Bash starts a job asynchronously, it prints a line that looks like: [1] 25647 indicating that this job is job number 1 and that the process ID of the last process in the pipeline associated with this job is 25647. | 38% |
| | |  | f17 | Background processes are those whose process group ID differs from the controlling terminal’s; such processes are immune to keyboard-generated signals. | 25% |
| 77 | - lance une commande en arrière-plan ; liste les tâches et en ramène une au premier plan. | `bash-job-builtins` | f19 | Resume the job jobspec in the foreground and make it the current job. If jobspec is not supplied, fg resumes the current job. | 50% |
| | |  | f18 | The first form lists the active jobs. | 38% |

## Termes en gras absents du glossaire

- processus
- signal

## Sorties de commande sans date de relevé

- aucune
