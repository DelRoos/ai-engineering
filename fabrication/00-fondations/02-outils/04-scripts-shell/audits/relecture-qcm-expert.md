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

# QCM chapitre 4 : scripts shell

## Bloquant

**q054 b : l'explication est fausse.**
- Texte actuel : « `cron` enverrait `# backup` comme argument à la commande ».
- Preuve : `cron` passe toute la ligne au shell, et le shell ignore ce qui suit ` #`. Exécution : `sh -c 'printf "[%s]\n" un # backup'` affiche seulement `[un]`.
- La page `crontab(5)` lue dit « taken to be part of the command », pas « argument ». Le manuel Debian actuel précise que ce texte est transmis au shell (extrait de recherche du 27 décembre 2026, https://manpages.debian.org/testing/cron/crontab.5.en.html).
- À écrire, si la question est gardée : « Faux. `cron` ne le lit pas comme un commentaire : ce texte fait partie de la commande. Il ne règle ni le `PATH` ni les chemins. »
- La même erreur est dans la leçon : `cours/04-scripts-shell.mdx` l. 1395, « `cron` l'enverrait sinon comme argument à ta commande ». Écrire : « `cron` le prendrait sinon pour une partie de la commande ».

## Majeurs

**1. q054 : la bonne réponse ne répond pas entièrement au symptôme.**
- Preuve : `>> /chemin/log 2>&1` enregistre l'erreur mais ne corrige pas `command not found`. Le choix c n'est pas non plus une phrase, et il est nettement le plus court (38 signes contre 64 à 69). La question copie l'encadré `<Erreur>` de la leçon.
- À écrire (règle aussi le bloquant) : « Le script d'Aïcha appelle `karite-check`, rangé dans `/home/aicha/.local/bin`. Au terminal, tout marche. Lancé par `cron`, son log affiche `karite-check: command not found`. Que corrige-t-elle ? »
  - a. « Ajouter ce dossier au `PATH` dans `~/.bashrc` » — « Faux. `cron` ne charge pas `~/.bashrc`. »
  - b. « Mettre `PATH=/home/aicha/.local/bin:$PATH` dans la crontab » — « Faux. La crontab ne remplace pas `$PATH` par sa valeur. »
  - c. « Écrire `/home/aicha/.local/bin/karite-check` dans le script » — « Juste. Avec un chemin absolu, le `PATH` réduit de `cron` ne gêne plus. »
  - d. « Ajouter `2>&1` à la fin de la ligne de la crontab » — « Faux. `2>&1` enregistre l'erreur, mais ne la corrige pas. »
  - Vérifié avec `env -i PATH=/usr/bin:/bin` : même message.

**2. q049 : la sortie citée n'est pas celle d'un OpenSSH récent.**
- Preuve : avec OpenSSH 9.9p2, la commande affiche `scp: stat local "2222": No such file or directory`. L'ancien message `2222: No such file or directory` ne sort qu'avec l'ancien protocole (`scp -O`). OpenSSH 9.0 est passé à SFTP par défaut, et la leçon dit elle-même que `scp` utilise SFTP.
- À écrire dans l'énoncé : « Le serveur `198.51.100.14` écoute en SSH sur le port `2222`. Koffi tape `scp -p 2222 index.html deploy@198.51.100.14:/var/www/kara/`. Il lit `scp: stat local "2222": No such file or directory`. Pourquoi ? »
- Choix a (71 signes, le plus long) : « Le port se donne avec `-P` ; `-p` garde les dates ».
- Explication a : « Juste. `-p` garde les dates et les permissions. `scp` prend donc `2222` pour un fichier à copier. »
- Même message à corriger dans la leçon, l. 993. La sortie est à relever sous Ubuntu.

**3. Boucles `for` et `while` jamais évaluées.**
- Preuve : l'objectif O2 du chapitre cite les « boucles (`for`, `while`) », et la notion s'appelle « Conditions et boucles en shell ». Aucune des 14 questions n'en contient.
- La nouvelle q047 ci-dessous corrige ce point.

**4. Bonne réponse nettement la plus courte dans 7 questions sur 14.** Règle « Bonne réponse trop courte » de `consignes/qcm.md`.

| Question | Bonne réponse | Autres choix | Texte à écrire |
| --- | --- | --- | --- |
| q041 a | 34 | 61 à 69 | « Le shebang `#!` doit occuper la toute première ligne du fichier » |
| q042 c | 18 | 52 à 54 | remplacée ci-dessous |
| q043 b | 29 | 48 à 53 | « Donner le droit d'exécution avec `chmod +x verif_kara.sh` » |
| q044 c | 34 | 58 à 68 | remplacée ci-dessous |
| q051 b | 42 | 57 à 61 | remplacée ci-dessous |
| q052 a | 44 | 60 à 62 | « Pour ne pas écraser une variable du même nom dans le script » |
| q054 c | 38 | 64 à 69 | remplacée ci-dessus |

**5. Scénarios recopiés des leçons.** Les questions q043, q048 et q052 (niveau 1) sont tolérables. Pour q046 et q050, proches des exemples, la réécriture des mineurs suffit. À remplacer :

| Question | Copie de |
| --- | --- |
| q042 | exemple 3 de `script-shell` et mini-exercice `script-shell-2` |
| q044 | texte de la leçon (l. 320-322) et encadré « Deux dossiers créés » |
| q045 | exemple 2 de `variables-shell` (même script, mêmes arguments) |
| q047 | encadré « Comparaison fausse entre deux nombres » |
| q051 | encadré « numeric argument required » (même texte) |
| q053 | mini-exercice `planifier-cron-2` (mêmes champs `*/15 8-18 * * 1-5`) |

Textes à écrire :

- **q042** : « Un script contient `set -e`, mais pas `pipefail`. Il lance `ls coop_kara/inconnu | wc -l`, puis `echo "Suite"`. Le dossier `inconnu` n'existe pas. Que se passe-t-il ? »
  - a. « Il s'arrête au pipe, car `ls` a échoué » — « Faux. Sans `pipefail`, l'échec de `ls` est masqué. »
  - b. « Il s'arrête, car `wc -l` a compté `0` ligne » — « Faux. Compter `0` ligne est un succès pour `wc -l`. »
  - c. « Il affiche `Suite`, car `wc -l` a réussi » — « Juste. Le pipe renvoie le code de sa dernière commande, donc `0`. » (vérifié)
  - d. « Il affiche `Suite`, car `set -e` ignore `ls` » — « Faux. `set -e` réagit au code du pipe. C'est `pipefail` qui manque. »

- **q044** : « Koffi définit `LOT="kar01"`, puis tape `echo "$LOT_export.csv"`. Qu'affiche le terminal ? »
  - a. `kar01_export.csv` — « Faux. Il faudrait des accolades : `${LOT}_export.csv`. »
  - b. `.csv` — « Juste. Bash cherche une variable `LOT_export`, qui n'existe pas. Il la remplace par du vide. » (vérifié)
  - c. `$LOT_export.csv` — « Faux. Les guillemets doubles laissent `$` actif. »
  - d. `kar01.csv` — « Faux. Bash ne coupe pas le nom de la variable avant `_export`. »

- **q045** : « Le script `lot.sh` contient `echo "$# : $2"`. Aïcha lance `bash lot.sh Savon noir "Kara Nord"`. Qu'affiche-t-il ? »
  - a. `2 : Kara Nord` — « Faux. Sans guillemets, `Savon noir` compte pour deux arguments. »
  - b. `3 : Kara Nord` — « Faux. `Kara Nord` est le troisième argument, donc `$3`. »
  - c. `4 : noir` — « Faux. Les guillemets gardent `Kara Nord` en un seul argument. »
  - d. `3 : noir` — « Juste. Les arguments sont `Savon`, `noir` et `Kara Nord`. » (vérifié)

- **q047** (notion `conditions-shell`, boucles) : « Le dossier `pages/` contient `huile.md`, `karite.md` et `savon.md`. Seul `karite.md` est vide. Qu'affiche ce script ? »
  ```bash
  for f in pages/*.md; do
    if [[ ! -s "$f" ]]; then break; fi
    echo "OK : $f"
  done
  ```
  - a. « `OK : pages/huile.md` seulement » — « Juste. `break` quitte la boucle au premier fichier vide. » (vérifié)
  - b. « `OK` pour `huile.md` et pour `savon.md` » — « Faux. Ce serait le cas avec `continue`, qui passe au tour suivant. »
  - c. « `OK : pages/karite.md` seulement » — « Faux. `! -s` est vrai pour un fichier vide, et `break` arrête tout avant `echo`. »
  - d. « `OK` pour chacun des trois fichiers » — « Faux. `karite.md` est vide, donc `break` s'exécute. »

- **q051** : « La fonction `compter` contient `echo "Comptage"`, puis `echo 12`. Koffi écrit `total="$(compter)"`. Que contient `total` ? »
  - a. « Le nombre `12`, écrit en dernier » — « Faux. `$(...)` capture toute la sortie, pas seulement la dernière ligne. »
  - b. « Le code de sortie `0` de la fonction » — « Faux. Le code de sortie se lit dans `$?`. »
  - c. « Rien, car il manque un `return 12` » — « Faux. `return` donne un code, pas la valeur capturée par `$(...)`. »
  - d. « Les deux lignes, `Comptage` et `12` » — « Juste. Tout ce qui sort sur `stdout` est capturé. Un message va sur `stderr` avec `>&2`. » (vérifié)

- **q053** : « Aïcha ajoute à sa crontab `0 6 1 * 1 /home/aicha/scripts/rapport.sh`. Quand le script tourne-t-il ? »
  - a. « Le 1er du mois, seulement si c'est un lundi » — « Faux. Quand les deux champs de jour sont remplis, un seul suffit. »
  - b. « Le 1er de chaque mois, et aussi tous les lundis » — « Juste. `cron` lance la tâche si l'un ou l'autre jour correspond, à 6 h 00. »
  - c. « Tous les jours de janvier, à 6 h 00 » — « Faux. Le mois est le quatrième champ, et il vaut `*`. »
  - d. « Chaque lundi, à 0 h 06 » — « Faux. Le premier champ est la minute, le deuxième est l'heure. »
  - Appui : leçon, encadré `<Attention>` l. 1399, et `crontab(5)`.

## Mineurs

1. **q041 c** : « il exécute le script avec le shell par défaut » est imprécis et absent de la leçon. Dans mon essai (ligne vide, puis `#!/usr/bin/env python3`), c'est le bash appelant qui a exécuté le fichier. Écrire : « Faux. Une ligne vide ne choisit aucun programme. Le système cherche seulement `#!` au tout début du fichier. »
2. **q046** : les choix utilisent `$fichier`, que l'énoncé ne définit pas. Écrire : « Aïcha a défini `fichier="pages/huile.md"`. Elle veut vérifier que cette fiche existe **et** n'est pas vide. Quel test répond à ce besoin ? »
3. **q050** : la phrase fait 30 mots. Écrire : « À Lomé, Aïcha a une connexion mobile limitée. Elle veut copier le **contenu** de `./site/` dans `/var/www/kara/`, sur le serveur `kara-prod`. Seuls les fichiers modifiés doivent partir, compressés. Le raccourci `kara-prod` est dans `~/.ssh/config`. Quelle commande lance-t-elle ? »
4. **Place de la bonne réponse** : a4 b4 c5 d1. Avec les textes ci-dessus : a4 b4 c4 d2.
5. **Couverture fine** : les 6 notions ont au moins 2 questions, et O1 comme O2 sont couverts. L'empreinte du serveur (`known_hosts`), pourtant un point de sécurité de la leçon, n'est pas évaluée. `read` et `set -u` non plus. Une question sur `REMOTE HOST IDENTIFICATION HAS CHANGED` serait la plus utile.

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
