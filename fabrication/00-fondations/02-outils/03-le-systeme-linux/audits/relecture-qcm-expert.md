# Relecture expert (étape 8) : QCM des chapitres 3 et 4 (0.2)

Relu le 27 décembre 2026. Aucun fichier du dépôt modifié. Fichiers :
- `00-fondations/02-outils/qcm/03-le-systeme-linux.yaml` (q027 à q040)
- `00-fondations/02-outils/qcm/04-scripts-shell.yaml` (q041 à q054)

`outils/qcm.py --valider` donne RÉUSSI pour les deux (0 bloquant, 0 alerte). Les deux chapitres ont été lus en entier.

**Bilan**

| QCM | Bloquant | Majeurs | Mineurs |
| --- | --- | --- | --- |
| Chapitre 3 | 1 | 6 | 6 |
| Chapitre 4 | 1 | 5 | 5 |

Les 28 réponses marquées sont les bonnes. Les défauts portent sur des explications fausses, des sorties inexactes, des scénarios recopiés des leçons et la longueur des choix.

**Relevés.** Ils viennent d'un Mac (bash 3.2, OpenSSH 9.9p2, Vim), dans un dossier temporaire. Pour les textes de remplacement qui citent une sortie, j'ai vérifié le comportement. Le rédacteur doit rejouer la sortie sous Ubuntu avant de l'écrire.

---

# QCM chapitre 3 : le système Linux

## Bloquant

**q030 a : l'explication reconnaît que ce choix « fonctionne ».**
- Preuve : ligne 89, « Faux. Cela fonctionne avec confirmation ». L'énoncé demande « sans rien télécharger ni modifier ». Répondre `n` respecte cette condition, donc a devient défendable.
- Le vrai danger n'est pas dit. La leçon (l. 322) écrit « Lorsqu'une confirmation est demandée » : elle ne l'est pas toujours.
- À écrire :
  - Choix a : `` `sudo apt install curl`, puis lire le résumé affiché ``
  - Explication : « Faux. `apt install` ne demande pas toujours confirmation. Il peut télécharger et installer le paquet aussitôt. »
  - Énoncé (la phrase actuelle fait 21 mots) : « À Lomé, Aïcha a un forfait mobile limité. Elle veut lire la taille de téléchargement (`Download-Size`) du paquet `curl`. Quelle commande l'affiche sans rien télécharger ni modifier ? »

## Majeurs

**1. q036 d : l'explication répond à côté.**
- Preuve : le choix dit « pour envoyer `SIGTERM` », l'explication dit « pas `SIGKILL` ».
- À écrire : « Faux. Le signal `2` est `SIGINT`, comme `Ctrl+C`, et non `SIGTERM` (`15`). Un programme bloqué peut aussi l'ignorer. »

**2. q037 : l'énoncé et l'explication b oublient la copie de secours.**
- Preuve : la page `man nano` lue dit que nano écrit un fichier d'urgence `.save` s'il reçoit `SIGHUP`. C'est ce qui arrive quand on ferme le terminal. La leçon le dit aussi (l. 1261). « Ses modifications ont disparu » et « restent uniquement dans le buffer » sont donc trop absolus.
- À écrire :
  - Fin de l'énoncé : « Le lendemain, `config.env` contient toujours l'ancien texte. Pourquoi ? »
  - Choix b : « `Ctrl+O` attend `Entrée` pour confirmer le nom du fichier »
  - Explication b : « Juste. Sans `Entrée`, `nano` n'écrit pas dans `config.env`. Au mieux, il laisse une copie de secours `config.env.save`. »

**3. q038 d : distracteur impossible.**
- Preuve : `Alt+F4` ferme la fenêtre, on ne peut plus rien taper ensuite. Ni `Alt+F4` ni `:wq` ne sont dans la leçon. De plus, c est le seul choix qui commence par `Échap`, et le plus long (28 signes contre 13 à 16).
- À écrire :
  - Choix d : `` `Échap`, puis `:q`, puis `Entrée` ``
  - Explication d : « Faux. Sans `!`, Vim refuse de quitter, car le texte a été modifié. » Vérifié : `:q` est refusé après une modification, `:q!` quitte et laisse le fichier intact.
  - Énoncé (26 mots dans la première phrase) : « Aïcha lance `git commit` sans `-m`. Vim s'ouvre, avec des `~` à gauche. Elle tape quelques lettres par erreur. Quelle suite de touches ferme Vim sans rien enregistrer ? »

**4. q039 : indice trop faible, et explications b et d trompeuses.**
- Preuve : un petit fichier HTML peut aussi être une page d'erreur 404. L'énoncé ne prouve pas la redirection.
- `curl` a bien une option `-z` (`--time-cond`) et une option `-r` (`--range`), présentes dans la page `man curl` lue. Dire que `-z` « est une option de `tar` » et que `-r` n'est « pas de `curl` » est donc trompeur.
- À écrire :
  - Énoncé : « Koffi tape `curl -O https://exemple.org/export.tar.gz`. Le fichier obtenu contient quelques lignes HTML, et `tar` refuse de l'ouvrir. `curl -I` sur la même adresse affiche le code `302` et une ligne `Location:`. Quelle option ajoute-t-il à `curl -O` ? »
  - Explication b : « Faux. C'est avec `tar` que `-z` gère gzip. Ici, le fichier reçu n'est pas encore l'archive. »
  - Explication d : « Faux. C'est avec `zip` que `-r` parcourt les dossiers. Ici, il faut suivre une redirection. »

**5. q040 d : distracteur hors de l'énoncé.**
- Preuve : Aïcha reçoit une archive, le choix parle d'un script web. La partie « exécuter du code inconnu » n'est évaluée par aucune bonne réponse.
- À écrire :
  - Question : « Quels réflexes évitent d'éparpiller cinquante fichiers dans son dossier courant ? »
  - Choix d : `` Extraire dans un dossier dédié avec `tar -czf donnees_kara.tar.gz -C extrait` ``
  - Explication d : « Faux. `-c` crée une archive. Pour extraire, il faut `-x`. »

**6. Scénarios recopiés des leçons (règle de `consignes/qcm.md`).** Ces questions vérifient la mémoire. Les questions de niveau 1 (q027, q029, q034, q035, q037, q039) sont tolérables comme rappel. Celles de niveau 2 et 3 sont à remplacer.

| Question | Copie de |
| --- | --- |
| q028 | mini-exercice `droits-2` (mêmes droits, même `754`) |
| q031 | mini-exercice `path-2` (même ligne, même `ls`) |
| q032 | exemple 1 de `path` et mini-exercice `path-1` (même variable `COOP_SITE`) |
| q033 | exemple 2 de `alias-config` (mêmes dossiers) |
| q036 | exemple 2 de `processus` (même PID `4812`, mêmes 97 %, mêmes 10 secondes) |
| q038 | mini-exercice `nano-2` (la correction du point 3 suffit) |

Textes à écrire :

- **q028** : « Le fichier `config.env` est en `-rw-rw-r--` (`664`). Koffi tape `chmod g-w,o-r config.env`. Quel est le nouveau mode octal ? »
  - a. `640` — « Juste. Le groupe garde `r` (4). Les autres n'ont plus rien (0). » (vérifié : `-rw-r-----`)
  - b. `644` — « Faux. `o-r` retire aussi la lecture aux autres. »
  - c. `620` — « Faux. `g-w` retire l'écriture au groupe, pas la lecture. »
  - d. `664` — « Faux. Le mode symbolique change bien les droits nommés. »

- **q031** : « Aïcha a deux scripts nommés `verif` : un dans `~/v1`, un dans `~/v2`. Son `~/.bashrc` finit par `export PATH="$HOME/v1:$PATH"`, puis `export PATH="$HOME/v2:$PATH"`. Elle ouvre un nouveau terminal et tape `verif`. Que lance Bash ? »
  - a. « Celui de `~/v1`, ajouté en premier à `$PATH` » — « Faux. Le second `export` a placé `~/v2` devant `~/v1`. »
  - b. « Les deux, dans l'ordre des dossiers de `$PATH` » — « Faux. Bash s'arrête au premier exécutable trouvé. »
  - c. « Aucun, car deux programmes ont le même nom » — « Faux. Un doublon n'est pas une erreur : l'ordre de `$PATH` décide. »
  - d. « Celui de `~/v2`, placé au début de `$PATH` » — « Juste. Bash lit `$PATH` de gauche à droite. `~/v2` y est en tête. » (vérifié)

- **q032** : « Koffi tape `COOP_SITE="karite-kara.tg" python3 verif.py` dans un nouveau terminal. **Coche toutes les bonnes réponses.** Qu'est-ce qui est vrai ? » Bonnes réponses : a et b.
  - a. « `verif.py` trouve `COOP_SITE` dans son environnement » — « Juste. L'affectation placée devant la commande vaut pour ce lancement. »
  - b. « Ensuite, `printenv COOP_SITE` n'affiche rien » — « Juste. La variable n'existait que pendant l'exécution de `verif.py`. » (vérifié : code 1)
  - c. « Ensuite, `echo "$COOP_SITE"` affiche `karite-kara.tg` » — « Faux. Le terminal lui-même n'a pas gardé cette variable. » (vérifié : valeur vide)
  - d. « Il faut un `export` avant pour que `verif.py` la lise » — « Faux. Cette écriture suffit pour un seul lancement. »

- **q033** : « L'alias `tk` de Koffi est dans `~/.bashrc` et marche dans son terminal. Il écrit `tk` dans `tests.sh`, puis lance `bash tests.sh`. Il lit `tk: command not found`. Pourquoi ? »
  - a. « Il n'a pas rechargé `~/.bashrc` avant le script » — « Faux. L'alias marche déjà dans son terminal. »
  - b. « Le fichier `tests.sh` n'a pas le droit `x` » — « Faux. Le script démarre bien : l'erreur vient de la ligne `tk`. »
  - c. « Bash ne développe pas les alias dans un script » — « Juste. Dans un shell non interactif, les alias ne sont pas développés par défaut. » (vérifié)
  - d. « Son alias a été écrit entre guillemets simples » — « Faux. Les guillemets simples sont la bonne écriture pour un alias. »

- **q036** : « `jobs` affiche `[1]-  Running  python3 import.py &` et `[2]+  Running  python3 -m http.server 8000 &`. Koffi tape `fg %2`, puis `Ctrl+C`. Que se passe-t-il ? »
  - a. « Les deux tâches s'arrêtent en même temps » — « Faux. `Ctrl+C` n'atteint que la tâche au premier plan. »
  - b. « L'import s'arrête et le serveur continue » — « Faux. `%2` désigne la tâche `[2]`, donc le serveur. »
  - c. « Rien : une tâche lancée avec `&` ignore `Ctrl+C` » — « Faux. `fg` a ramené le serveur au premier plan. »
  - d. « Le serveur s'arrête et l'import continue » — « Juste. `fg %2` ramène le serveur au premier plan, et `Ctrl+C` l'interrompt. » (vérifié dans un pseudo-terminal)
  - Si q036 est remplacée, le point 1 tombe.

## Mineurs

1. **Bonne réponse la plus longue** : q035 a (93 signes contre 53 à 77), q036 c (70 contre 38 à 44), q037 b (101 contre 46 à 66), q038 c. Les points 2, 3 et 6 corrigent trois cas. Pour q035 a, écrire : « `&` l'a mis en arrière-plan ; `kill %1` l'arrête proprement ».
2. **Place de la bonne réponse** : pour les 12 questions à réponse unique, a3 b5 c3 d1. Avec les textes ci-dessus : a3 b3 c3 d3.
3. **Difficulté** : 6/5/3, soit 43/36/21 %. Le guide § 7.1 demande environ 30/50/20 %. Remonter une ou deux questions de niveau 1 (q034 ou q029).
4. **q040 a** : « sans toucher au disque » est inexact, car `tar -t` lit l'archive. Écrire : « Juste. `-t` affiche la liste des fichiers sans rien extraire. »
5. **q036 c**, si la question est gardée : la phrase « `SIGKILL` directement géré par le noyau » est bancale. Écrire : « Lancer `kill -9 4812`, en dernier recours ».
6. **Couverture fine** : les 7 notions ont chacune 2 questions, donc la règle est respectée. `chown`, `top` et `zip`, cités dans l'objectif du chapitre, ne sont jamais évalués. `jobs` et `fg` le sont avec la nouvelle q036.

---

# Questions sans autre défaut que ceux cités

- q027, q029, q034, q043, q048 et q052 : réponse, explications, objectif et notion corrects. Seules la proximité avec la leçon (niveau 1) et, pour q043 et q052, la longueur sont signalées.
- Objectifs et notions : conformes à `fiche.md` pour les 28 questions.

# Bilan des vérifications

**28 questions vérifiées sur 28** contre les leçons. Exécutées en tout ou partie : q027, q028, q031 à q033, q035, q038, q040 à q051, q054.

**Non vérifié par exécution**
- `apt` (q029, q030) : pas d'Ubuntu ici, et je n'ai pas lancé `sudo`. L'absence de confirmation dans certains cas s'appuie sur la leçon (l. 322) et sur le comportement connu d'`apt`, sans source lue. À confirmer sous Ubuntu.
- `cron` (q053, q054) : pas de démon lancé. Vérifié par `crontab(5)` et par simulation du `PATH`.
- Message de `scp` (q049) sur l'OpenSSH d'Ubuntu : relevé fait avec la 9.9p2 du Mac, sans serveur réel. Une recherche web n'a pas donné de page citant ce message pour Ubuntu.
- `nano` (q037) : le fichier `.save` vient de la page de manuel, pas d'un essai.
- `curl` (q039) : options vérifiées dans la page `man curl` lue, sans téléchargement.
- `rsync` (q050) : slash final vérifié en copie locale, pas à travers SSH.
- `source`, `alias -p`, `unalias` (q034), `kill -9` et `top` (q036, version actuelle) : vérifiés par la leçon seulement.
