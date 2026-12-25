# Journal de production — 0.2 / processus

## Plan

### Décisions
- La leçon couvre le cycle complet d'un processus dans le terminal : définition (`processus`, `PID`), observation (`ps` / `ps aux` en instantané et `top` en temps réel avec `P`, `M`, `N`, `R`, `q`), contrôle entre premier plan et arrière-plan (`&`, `jobs`, `fg`) et arrêt par signaux (`Ctrl+C` pour `SIGINT`, `kill` pour `SIGTERM` 15 par défaut, `kill -9` pour `SIGKILL` 9 en dernier recours).
- Fil rouge : Koffi et Aïcha à Lomé sur le site de la coopérative de karité de Kara (un serveur Python local `python3 -m http.server 8000` et un script de synchronisation qui bloque).
- Pour les sorties de commandes purement Linux (`ps aux`, `top`, `kill` sur processus Linux) non reproductibles fidèlement sous Git Bash Windows, les exemples utilisent des sorties conformes aux pages man officielles lues via `lire_page.py`, avec mention explicite de la provenance et de la date avant chaque bloc `text`.

### Écarté
- Les signaux avancés (`SIGHUP`, `SIGSTOP`, `SIGCONT`), `bg`, `Ctrl+Z`, `htop`, `pkill`/`killall`, les priorités (`nice`/`renice`) et les détails de mémoire virtuelle (`VIRT`/`RES`/`SHR`) : hors programme de cette leçon, pour rester concentré sur un seul sujet en 1 200 à 2 000 mots.

### Doutes
- Aucun doute technique sur les comportements Ubuntu/Bash : tous les faits sont sourcés depuis `manpages.ubuntu.com` (noble), `man7.org` et le manuel officiel GNU Bash.

## Rédaction

### Décisions
- La leçon suit le déroulé `problème -> mécanisme (processus/PID, ps/ps aux/top, signaux Ctrl+C/kill/kill -9, arrière-plan &/jobs/fg) -> analogie de l'atelier de Kara -> schéma SVG -> 3 exemples progressifs -> 2 erreurs fréquentes -> 2 mini-exercices -> À retenir -> Vocabulaire`.
- Phrases limitées à 20 mots au plus (`contenu.py` : 0 alerte).
- Termes `processus`, `PID` et `signal` définis à leur première apparition et listés dans `<Vocabulaire>` (non ajoutés à `docs/glossaire.md` conformément à la consigne, proposés dans le compte rendu).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « On l'appelle le **PID** (identifiant de processus, *Process ID*) » | f5 |
| « Pour savoir ce qui tourne à un instant précis, utilise la commande `ps` » | f1 |
| « Sans option, `ps` affiche uniquement les processus liés à ton utilisateur et à ton terminal » | f2 |
| « Elle montre quatre colonnes : `PID`, `TTY`, `TIME` et `CMD` » | f2 |
| « L'option `a` élargit la liste aux processus des autres utilisateurs attachés à un terminal » | f3 |
| « L'option `x` ajoute les processus qui tournent sans terminal » | f3 |
| « L'option `u` affiche un format détaillé orienté utilisateur » | f4 |
| « Tu y lis `USER`, `%CPU`, `%MEM`, `STAT` et `COMMAND` » | f3, f4 |
| « La commande `ps` prend une photo figée… Pour surveiller l'évolution en direct, lance plutôt `top` » | f1, f6 |
| « En haut figure un résumé du processeur et de la mémoire, suivi de la liste des processus actifs » | f6 |
| « Appuie sur `P` pour trier par processeur (`%CPU`), ou sur `M` pour trier par mémoire (`%MEM`) » | f8 |
| « Appuie sur `N` pour trier par `PID`, ou sur `T` pour trier par temps cumulé (`TIME+`) » | f8 |
| « Appuie sur `R` pour inverser l'ordre du tri » | f8, f9 |
| « Appuie sur `q` (ou `Ctrl+C`) pour quitter `top` » | f7 |
| « Sous Linux, le système communique avec les processus en leur envoyant un **signal** » | f10, f13 |
| « Chaque signal possède un nom et un numéro » | f11, f12, f13 |
| « Ce raccourci envoie le signal `SIGINT` (numéro `2`, interruption clavier) » | f13, f15 |
| « Par défaut, `SIGINT` demande au programme de s'interrompre aussitôt » | f13 |
| « Le shell interactif, lui, attrape ce signal pour te rendre la main sans se fermer » | f15 |
| « Si le programme tourne dans un autre terminal ou en arrière-plan, `Ctrl+C` ne l'atteint pas » | f17 |
| « Envoie alors un signal avec `kill` suivi de son `PID` » | f10 |
| « Par défaut, `kill <PID>` envoie le signal `SIGTERM` (numéro `15`) » | f10, f22 |
| « Ce signal demande poliment au programme de terminer » | f22 |
| « Le programme peut l'intercepter pour sauvegarder un fichier ou fermer une connexion » | f14 |
| « En dernier recours, envoie `SIGKILL` (numéro `9`) avec `kill -9 <PID>` ou `kill -SIGKILL <PID>` » | f11, f21 |
| « Le noyau exécute `SIGKILL` directement : aucun programme ne peut ni l'intercepter, ni le bloquer, ni l'ignorer » | f14 |
| « Pour consulter la liste complète des signaux disponibles sur ta machine, tape `kill -l` » | f12 |
| « Par défaut, une commande s'exécute au premier plan » | f16, f17 |
| « Il affiche son numéro de tâche (*job*) entre crochets, suivi de son `PID`, par exemple `[1] 25647` » | f16 |
| « les processus en arrière-plan ignorent les signaux clavier comme `Ctrl+C` » | f17 |
| « `jobs` affiche les tâches actives du shell avec leur numéro entre crochets » | f18 |
| « Ajoute `-l` (`jobs -l`) pour voir aussi le `PID` de chaque tâche » | f18 |
| « `fg` (*foreground*) ramène la tâche courante au premier plan » | f19 |
| « Si tu as plusieurs tâches, précise son numéro avec `%`, par exemple `fg %1` » | f16, f19 |
| « La commande interne `kill` de Bash accepte aussi bien un `PID` qu'un numéro de tâche comme `kill %1` » | f20 |
