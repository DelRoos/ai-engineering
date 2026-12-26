# Journal de fabrication — `0.2/cle-ssh`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées (WebSearch) : « docs.github.com generating a new SSH key and adding it to the ssh-agent ed25519 », « GitHub's SSH key fingerprints docs.github.com », « générer une clé SSH ed25519 GitHub ssh-agent Linux tutoriel », « GitHub password authentication removed git operations HTTPS personal access token "about remote repositories" », « docs.github.com testing your SSH connection "ssh -T git@github.com" successfully authenticated », « manpages.ubuntu.com resolute ssh-keygen ssh-agent ssh-add 26.04 ».
- Règle commune 18 : seules les pages **anglaises** de `docs.github.com/en/…` sont lues et citées. Licence CC BY 4.0 vérifiée dans le dépôt `github/docs` (README et LICENSE, déjà dans le cache, lus le 2026-12-25 : « Creative Commons Attribution 4.0 - for documentation and content in the assets, content, and data folders »).
- Pages lues avec `lire_page.py` le 2026-12-26 : GitHub Docs « About SSH », « Checking for existing SSH keys », « Generating a new SSH key and adding it to the ssh-agent », « Adding a new SSH key to your GitHub account », « Testing your SSH connection », « GitHub's SSH key fingerprints », « Working with SSH key passphrases », « About remote repositories », « Error: Permission denied (publickey) » ; le changelog GitHub du 12 août 2021 (fin du mot de passe pour Git) ; les pages de manuel **Ubuntu 26.04 (resolute)** de `ssh-keygen(1)`, `ssh-agent(1)`, `ssh-add(1)` et `ssh(1)` (en-tête : « Provided by: openssh-client (Version: 1:10.2p1-2ubuntu3.8) ») ; Pro Git fr 4.3 « Génération des clés publiques SSH » ; et, pour contrôle, le source Markdown de la page « Generating a new SSH key… » sur `raw.githubusercontent.com/github/docs/main/…`.
- Page déjà dans le cache, citée avec sa date de lecture : Bash Reference Manual, « Bourne Shell Builtins » (lue le 2026-12-18), pour `eval`.

### Constat important : GitHub recommande ECDSA P-384, pas Ed25519
- La table des périmètres (ligne 9.2) et la règle commune 23 prévoient `ssh-keygen -t ed25519 -C` et `id_ed25519`. Or la page anglaise de GitHub, lue le 2026-12-26, donne `ssh-keygen -t ecdsa -b 384 -C "your_email@example.com"`, avec repli `-t rsa -b 4096`, et tous ses exemples utilisent `id_ecdsa` (onglets Mac, Windows et Linux). Le source Markdown du dépôt `github/docs` (branche `main`, lu le même jour) confirme la même commande : ce n'est pas un effet d'affichage.
- Ed25519 reste accepté par GitHub (`id_ed25519.pub` dans la liste des clés publiques prises en charge, f16) et c'est le type par défaut de `ssh-keygen` sous Ubuntu 26.04 (f24).
- Décision : la leçon suit la doc de GitHub (`-t ecdsa -b 384`, fichiers `id_ecdsa` et `id_ecdsa.pub`), pour qu'Awa retrouve sur la page de GitHub exactement ce que dit la leçon. Elle dit en deux phrases que beaucoup de tutoriels montrent `-t ed25519`, que c'est le type par défaut de `ssh-keygen` et que GitHub l'accepte aussi. La clé d'essai du relevé est donc `<dossier>/id_ecdsa` (et non `id_ed25519` comme dans la règle 23). **À signaler à l'intégrateur** : les autres leçons et l'exercice 35 doivent employer le même nom de fichier.

### Écarté
- `docs.github.com/fr/…` : traductions automatiques, interdites comme source (règle 18).
- Tutoriels (Kinsta, DataCamp, Atlassian fr, Linuxize, mediawiki.org, PDF du CNRS) : la doc de GitHub et les pages de manuel suffisent.
- Pages GitHub « Using SSH over the HTTPS port », « SSH agent forwarding », clés matérielles (`ed25519-sk`), certificats SSH et signature des commits : hors périmètre.
- Fil de discussion de la communauté GitHub qui cite le message `remote: Support for password authentication was removed…` : forum, non retenu. La date vient du changelog officiel.
- `man.openbsd.org` : la page Ubuntu 26.04 correspond à la version d'Awa (OpenSSH 10.2) ; elle est préférée.

### Doutes
- La page « Generating a new SSH key » ne dit pas pourquoi GitHub a choisi ECDSA P-384. Je ne l'explique pas.
- Les pages de manuel ne disent pas si un agent tourne déjà par défaut dans Ubuntu sous WSL. La leçon fait tester `ssh-add -l` d'abord, ce qui donne un verdict dans tous les cas.

## Extraction — 2026-12-26

### Décisions
- 64 faits, chacun avec sa citation exacte ; `sources.py` : 0 bloquant. Les guillemets typographiques des pages de manuel (« “.pub” ») et l'apostrophe de Pro Git (« l’autre ») sont recopiés tels quels.
- f4, f22, f31, f62, f63 gardés pour la trace (adresse SSH de GitHub, passphrase à chaque usage, `ssh-keygen -p`, clé inconnue à supprimer, serveurs Git et clés publiques) ; non utilisés dans la leçon, ou seulement par une autre formulation déjà couverte.
- f64 (« Authentication passphrases and private keys never go over the network ») vient d'un paragraphe de `ssh-agent(1)` sur le transfert de l'agent ; la leçon le place dans la partie sur l'agent, sans l'étendre à autre chose.

### Écarté
- `ssh-add -t`, `ssh-agent -t`, `AddKeysToAgent`, `IdentityFile` dans `~/.ssh/config`, `ssh -vT` : utiles, mais ajoutent des réglages qu'Awa n'a pas besoin de connaître pour réussir ; la leçon reste sur le chemin de la doc de GitHub.

### Doutes
- aucun sur les faits retenus.

## Plan — 2026-12-26

### Décisions
- Ordre : le problème (GitHub refuse le mot de passe pour Git), le mécanisme (paire de clés, preuve, passphrase), l'analogie, le schéma, puis cinq étapes qui suivent la doc de GitHub (regarder, créer, agent, ajouter sur GitHub, tester), 2 exemples relevés (création, agent), 2 erreurs, 2 mini-exercices.
- Analogie : le cachet de la coopérative (clé privée), le spécimen déposé à la banque (clé publique), la serrure du tiroir (passphrase). Limite : la banque voit le tampon, GitHub ne voit jamais la clé privée, seulement la preuve. J'ai écarté une limite sur « la preuve change à chaque connexion », vraie mais sans source lue.
- Verdicts pour chaque cas (guide, défaut 5) : trois cas de `ls -al ~/.ssh` ; `Overwrite (y/n)?` (n si tu connais la passphrase, y sinon, en disant ce qui est effacé, règle 12) ; trois réponses de `ssh-add -l` ; empreinte identique ou non ; message `Hi …` avec code 1.
- « Agent » est déjà au glossaire pour un programme qui utilise un LLM (module 3.6) : la leçon dit en une phrase que `ssh-agent` n'a rien à voir (défaut 16).
- `personal access token` en italique, jamais seul « token » ni « jeton » : le glossaire réserve « token » aux LLM.
- Termes nouveaux en gras : **clé SSH** (A, prévu par la fiche) et **passphrase** (A). « Clé publique » et « clé privée » sont définies dans le texte, sans gras (trois termes au plus).
- Notions préalables utilisées : `ssh-distant` (empreinte, `known_hosts`), `droits` (`-rw-------`), `sudo-apt` (saisie invisible), `variables-shell` (`$(...)`), `path` (variables d'environnement), `script-shell` (`$?`), `gitignore` (secrets), module 0.0 (copier depuis le terminal, gestionnaire de mots de passe).

### Écarté
- Copier la clé avec `clip.exe` (cité par la doc de GitHub pour WSL) : non testable sur la machine de relevé ; la leçon propose `cat` puis sélection, que GitHub donne aussi et que le module 0.0 a enseigné.
- Créer une clé sous un autre nom quand `id_ecdsa` existe déjà (conseil de GitHub) : il faudrait ensuite `-i` ou `~/.ssh/config`, hors niveau.
- Expliquer les URL `git@github.com:…` et `git remote` : périmètre de 9.3 (`github`).

### Doutes
- Les messages exacts de la première connexion à `github.com` ne peuvent pas être relevés (règle 19) : la leçon montre ceux de la doc de GitHub et le dit.

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026, vers 13 h 15 (heure de Paris), dans le dossier temporaire `ch9-cle-ssh/` (hors du dépôt), avec **OpenSSH 9.9p2** (`ssh -V` : `OpenSSH_9.9p2, LibreSSL 3.3.6`) sous macOS, et Git 2.54.0 (`git --version`, aucune commande Git dans la leçon). Pilotage par `expect` (qui ouvre un pseudo-terminal, comme `script` de la règle 1, et permet de taper la passphrase), `env -i HOME=<dossier>/home-awa LANG=C LC_ALL=C`, `bash --norc --noprofile`, invite `$ `. `~` désigne donc le dossier du relevé : **le vrai `~/.ssh` n'a été ni lu ni modifié**, et aucune connexion `ssh` n'a été ouverte (règle 19). `ssh-agent` a été arrêté à la fin (`ssh-agent -k`), et aucun processus `ssh-agent` ne restait (vérifié avec `ps`).
- Clé d'essai ECDSA 384 créée avec `-f ~/.ssh/id_ecdsa` dans ce dossier (règle 23, adaptée au type de GitHub). La clé privée n'apparaît nulle part : seule sa première ligne, constante (`-----BEGIN OPENSSH PRIVATE KEY-----`), est relevée et montrée. Clé publique et empreinte d'essai montrées.
- Transcription gardée dans `audits/releves/releve-complet.txt` : chemins du dossier temporaire remplacés par `/home/awa`, nom d'utilisateur et groupe de la machine remplacés par `<utilisateur>` et `<groupe>` (lignes de `ls -l`), messages de macOS sur zsh retirés. Script dans `audits/releves/scripts/tout.exp`, avec le dossier remplacé par `<dossier-temporaire>` et la passphrase d'essai retirée de la copie.
- Le dossier `~/.ssh` du relevé a été créé avant `ssh-keygen` (`mkdir -p` et `chmod 700`, non montré), car `ssh-keygen -f` ne crée pas le dossier (essai : `Saving key "…" failed: No such file or directory`). Sans `-f`, comme chez Awa, `ssh-keygen` le crée et l'annonce ; la leçon le dit d'après Pro Git (f32).
- Exemple 1 : la leçon dit que le relevé a été fait avec `-f`, donc sans la question du fichier. Le libellé `Enter file in which to save the key` vient des chaînes du programme `ssh-keygen` de la machine de relevé (`strings $(which ssh-keygen)`), d'où « texte constaté le 26 décembre 2026 » ; GitHub écrit « Enter a file in which to save the key » pour Linux. Le chemin proposé (`/home/awa/.ssh/id_ecdsa`) suit la doc de GitHub (`/home/YOU/.ssh/id_ALGORITHM`).
- `ls -l` n'est pas montré tel quel : sous macOS, il affiche l'utilisateur, le groupe et des espaces différents d'Ubuntu. La leçon donne seulement les droits relevés (`-rw-------`, `-rw-r--r--`), identiques sous Ubuntu pour ces bits.
- Différence de version : Awa a OpenSSH 10.2 (Ubuntu 26.04), le relevé est en 9.9. La leçon le dit en une phrase (« une ligne peut changer un peu de forme »). Les messages relevés (`Enter passphrase for "…" (empty for no passphrase):`, `Identity added`, `Bad passphrase, try again for …`, `Could not open a connection to your authentication agent.`, `The agent has no identities.`) n'ont pas été relevés sur 10.2.
- Messages de GitHub (première connexion, `Hi USERNAME! …`) : non relevés (règle 19), présentés comme « texte de la documentation de GitHub ». Sans les `>` de la doc ; les deux lignes de `Hi USERNAME! … does not` / `provide shell access.` sont réunies en une, sans affirmer que GitHub l'écrit sur une seule ligne.
- Interface de GitHub décrite d'après la doc, datée une fois (règle 21), libellés en anglais : **Settings**, **Access**, **SSH and GPG keys**, **New SSH key**, **Title**, **Key**, **Add SSH key** ; types *authentication* et *signing* en minuscules, car la doc ne donne pas le libellé exact du choix.
- Comptes fictifs (règle 22) : `koffi-kara-exemple`, `aicha-kara-exemple` ; `ton-pseudo` dans le schéma ; adresses `@example.com`.
- Transparence (règle 11 de `commun.md`) : `contenu.py` ne montre pas le nombre de mots quand il passe. J'ai lu dans `outils/contenu.py` comment il compte (lignes 312 à 317) et refait ce calcul avec ses fonctions : 2 132 mots dans la première version (bloquant), puis 1 986 après coupe. Conclusion : j'ai coupé des répétitions (commentaires d'exemples qui redisaient la sortie, deux explications en double), sans style télégraphique. La marge restante est faible (14 mots) : une correction qui ajoute du texte devra en retirer ailleurs.
- Alertes `fait-sans-renvoi` de `sources.py` (5) : toutes portent sur la date de mes relevés (« sortie relevée le 26 décembre 2026 », « constaté le … », « relevé le … »). Pas de source externe possible.
- Schéma `assets/cle-ssh-schema.svg` : 8 éléments (PC d'Awa, clé privée en trait épais, clé publique, `ssh-agent` en pointillés, trois flèches numérotées, GitHub). Texte à 28 px dans un `viewBox` de 720 de large (14 px à 360 px). Rendu vérifié avec `rsvg-convert -w 360`. Le sens ne repose pas sur la couleur seule : numéros 1, 2, 3 sur les flèches et dans les légendes, trait épais et mention écrite pour la clé privée, pointillés pour la copie unique.

### Écarté
- Montrer `ssh-keygen -l -v` (dessin) : sans utilité pour Awa.
- Une troisième erreur (`UNPROTECTED PRIVATE KEY FILE`, clé copiée dans un dossier de Windows) : réelle, mais sans source lue sur WSL ; la leçon dit seulement de ne pas changer les droits (f12).

### Doutes
- Si Ubuntu 26.04 sous WSL lance déjà un agent au démarrage, la première ligne de l'exemple 2 sera différente chez Awa ; le tableau des trois réponses couvre ce cas.
- La commande recommandée par GitHub peut encore changer : la leçon la date (« en décembre 2026 »).

### Contrôles
- `contenu.py --lecon 0.2 cle-ssh --executer` : 0 bloquant, 0 alerte (1 986 mots de prose, calcul refait avec les fonctions de `contenu.py`).
- `sources.py` : 0 bloquant, 5 alertes `fait-sans-renvoi` (dates de mes relevés).
- `tableau_faits.py` : 52 renvois mis face à leurs citations, 0 sortie sans date, 7 « termes hors glossaire » : **clé SSH** et **passphrase** (lignes proposées ci-dessous) ; **Access**, **SSH and GPG keys**, **New SSH key**, **Title** sont des libellés de l'interface de GitHub, en gras comme le demande la règle 21, pas des termes du glossaire ; « , puis clique sur » est un artefact de l'outil (il ne lit pas le libellé de trois lettres **Key** et prend le texte entre deux gras).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Depuis le 13 août 2021, il exige un autre moyen, comme un *personal access token* ou une clé SSH » | f1 |
| « En HTTPS, tu le colles quand Git demande ton mot de passe » | f2 |
| « Avec une clé SSH, tu n'as plus à donner ton nom et ce code à chaque connexion » | f3 |
| « Au chapitre 4, ton PC vérifiait l'identité d'un serveur… » | leçon `ssh-distant` (déjà enseigné), sans renvoi |
| « Le fichier qui finit par `.pub` est la clé publique ; l'autre est la clé privée » | f11 |
| « La clé publique n'est pas un secret… La clé privée, elle, est sensible : toi seul dois pouvoir la lire » | f14, f12 (renvoi man-ssh) |
| « Ensuite, à chaque connexion, ton PC prouve… GitHub vérifie cette preuve avec la clé publique » | f8, f6 (renvoi man-ssh) ; f10 pour « enregistrée dans ton compte » |
| « Calculer la clé privée à partir de la publique est impossible en pratique » | f7 |
| « Quelqu'un qui lit ta clé publique ne peut donc pas se faire passer pour toi » | déduction de f7 et f8, écrite avec « donc » |
| « Elle chiffre la partie sensible du fichier sur ton disque » | f13 |
| « Un voleur du fichier devrait encore deviner ta passphrase » | déduction de f13 |
| « GitHub, lui, ne voit jamais ta clé privée : il reçoit seulement la preuve » | déduction de f8 (limite de l'analogie), sans renvoi |
| « liste le dossier `~/.ssh` d'Ubuntu… » (`ls -al ~/.ssh`) | f15 |
| « `ls` répond `No such file or directory` : tu n'as pas de clé à l'emplacement habituel » | f17 |
| « Tu ne vois que `config` ou `known_hosts` (chapitre 4) : pas de clé non plus » | déduction de f16 (noms des clés), sans renvoi |
| « GitHub accepte ces noms » | f16 |
| « Tape la commande que donne la documentation de GitHub en décembre 2026 » | f18 |
| « `-b` choisit sa taille : pour ECDSA, 256, 384 ou 521 bits » | f28 |
| « `-C` ajoute un commentaire, une étiquette qui aide à reconnaître la clé » | f29 |
| « GitHub propose d'y mettre ton adresse e-mail » | f18, f20 |
| « …`-t ed25519`, le type que `ssh-keygen` prend sans option » | f24 |
| « GitHub accepte aussi ce type » | f16 |
| « Si ton système refuse ECDSA, GitHub propose `-t rsa -b 4096` » | f19 |
| « Il demande où ranger la clé (`Enter file in which to save the key`…) » | relevé (chaînes de `ssh-keygen`) ; « Appuie sur Entrée pour garder ce choix » : f21 |
| « Si `~/.ssh` n'existait pas, une ligne `Created directory` annonce sa création » | f32 |
| « …il demande `Overwrite (y/n)?` (relevé). `y` effacerait ta clé privée actuelle » | relevé du 26 décembre 2026 ; f21 (« may ask you to rewrite another key ») ; « effacerait » : conséquence d'un remplacement de fichier |
| « Si tu l'as oubliée, cette clé ne te sert plus » | f27 |
| « Rien ne s'affiche pendant que tu tapes… » | relevé (rien après l'invite) ; `sudo-apt` |
| « Choisis une passphrase de 10 à 30 caractères… Mélange majuscules, minuscules, chiffres et autres signes » | f26 |
| « Une passphrase perdue ne se récupère pas : il faudrait créer une nouvelle clé » | f27 |
| Exemple 1 : « Deux fichiers sont nés : `id_ecdsa`… et `id_ecdsa.pub` » | f25 (renvoi man-ssh-keygen) + relevé |
| « L'empreinte `SHA256:…` résume la clé ; le petit dessin la représente aussi » | f30 |
| « Ubuntu 26.04 fournit OpenSSH 10.2 » | en-tête de la page `ssh-keygen(1)` d'Ubuntu 26.04 (« openssh-client (Version: 1:10.2p1-2ubuntu3.8) »), renvoi man-ssh-keygen |
| « Un `ls -l ~/.ssh` montre aussi les droits… `-rw-------`… `-rw-r--r--` » | relevé du 26 décembre 2026 |
| « `ssh` ignore une clé privée que d'autres peuvent lire » | f12 |
| « Sans rien de plus, `ssh` te demanderait ta passphrase à chaque push » | f5 |
| « `ssh-agent`, un programme qui garde tes clés privées, évite cela » | f37 |
| « Tu tapes ta passphrase une fois, et l'agent la retient » | f33 |
| « `ssh-add -l`… liste les empreintes des clés qu'il détient » | f44 |
| Tableau des trois réponses de `ssh-add -l` | relevé du 26 décembre 2026 |
| « Un agent peut déjà tourner comme service du système : le lancer à la main pourrait alors échouer » | f36 |
| « Pour lancer l'agent, GitHub donne `eval "$(ssh-agent -s)"` » | f35 |
| « `ssh-agent -s` démarre l'agent et écrit des commandes de shell qui règlent ses variables d'environnement » | f38, f39 |
| « `$(...)` capture ce texte, comme dans la leçon sur les variables du shell » | leçon `variables-shell` |
| « `eval` le fait exécuter par ton terminal » | f41 |
| « L'agent démarre vide. `ssh-add` y ajoute ta clé privée et te demande sa passphrase » | f40 (man-ssh-agent), f43 (renvoi man-ssh-add) |
| « Passphrase et clé privée ne passent jamais sur le réseau » | f64 |
| Exemple 2, commentaire | relevé du 26 décembre 2026 |
| « Copie-la en entier, sans ajouter de retour à la ligne ni d'espace » | f46 ; « Sélectionne la ligne et copie-la » : f47 et module 0.0 |
| « Elle doit commencer par `ecdsa-sha2-nistp384` et finir par ton adresse » | relevé (`cat ~/.ssh/id_ecdsa.pub`) |
| Étapes 1 à 6 sur GitHub | f48, f49 |
| Attention : « La clé privée ne quitte jamais ton PC… C'est un secret, comme ceux du chapitre 6 » | règle de la formation (fiche, point de contrôle sécurité) ; leçon `gitignore` |
| « Tu la reconnais à sa première ligne, `-----BEGIN OPENSSH PRIVATE KEY-----` (relevé) » | relevé du 26 décembre 2026 (`head -n 1`) |
| « Si elle a fuité… supprime la clé de ta liste sur GitHub » | f61 |
| « Lance le test que propose GitHub » (`ssh -T git@github.com`) | f50 |
| « `-T` demande à `ssh` de ne pas ouvrir de terminal sur le serveur » | f56 |
| « Tout le monde se connecte avec l'utilisateur `git`, jamais avec son nom GitHub » | f57 |
| « C'est donc ta clé qui dit à GitHub qui tu es » | déduction de f57 et f53, écrite avec « donc » |
| Texte de la première connexion | f52 (texte de la doc, sans les `>`) |
| Liste des empreintes de GitHub | f55 |
| « Si l'empreinte est identique, tape `yes` » | f52 |
| « `ssh` la range alors dans `known_hosts` » | leçon `ssh-distant` (déjà enseigné) |
| « Si elle diffère, tape `no` : tu ne parles peut-être pas au vrai GitHub » | leçon `ssh-distant` (usurpation de serveur), sans renvoi |
| « Si ta clé n'est pas dans l'agent, `ssh` te demande ta passphrase » | f51 |
| Message `Hi USERNAME! …` | f53 |
| « La commande se termine avec le code 1 : c'est normal ici » ; « Vérifie que ton nom y figure » | f54 |
| Erreur 1, « `ssh -T koffi-kara-exemple@github.com` échoue ainsi » ; « `sudo`, qui n'utilise pas tes clés » | f57, f59 (renvoi gh-permission-denied en fin de la phrase suivante) |
| Erreur 1, « GitHub supprime même une clé restée un an sans servir » | f60 |
| Erreur 1, correction (comparer `ssh-add -l` à la liste, refaire l'étape 4) | f58 |
| Erreur 2, symptôme et code 2 | relevé du 26 décembre 2026 (nouveau shell sans les variables) |
| Erreur 2, « `ssh-add` a besoin de la variable `SSH_AUTH_SOCK`… Le code 2 veut dire : agent injoignable » | f42, f45 |
| Erreur 2, « `eval` ne l'avait réglée que dans l'ancien terminal » | déduction de f38 (« evaluated in the calling shell ») et de la leçon `path` |
| Erreur 2, « `ssh` te demandera alors ta passphrase à chaque push » | f5 |
| Mini-exercice 1, solutions | f11, f12 ; règle de la formation (clé privée) ; relevé (`Overwrite`) |
| Mini-exercice 2, solutions | f18, f35, f34, f47, f50 ; f55 (ligne ECDSA) ; f53, f54 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md` (0 bloquant, 2 majeurs, 18 mineurs). Décisions de l'intégrateur appliquées : phrase sur la première connexion, adresse noreply dans `-C`, « clé SSH » en B, « personal access token » au glossaire, libellés de l'interface entre « » sans gras (règle 21 corrigée), 2 000 mots au plus.

### Relevé refait
- Nouveau lancement le 26 décembre 2026 vers 13 h 40, mêmes conditions (OpenSSH 9.9p2, `expect`, `env -i`, `HOME` du dossier temporaire, aucune connexion, vrai `~/.ssh` non touché, agent arrêté, aucun `ssh-agent` restant), avec le commentaire `ID+koffi-kara-exemple@users.noreply.github.com` (adresse noreply de la leçon 9.1). Nouvelles empreinte, clé publique et PID dans les exemples 1 et 2. Transcription : `audits/releves/releve-complet.txt` ; l'ancienne est gardée sous `releve-complet-v1.txt`. Script mis à jour (`scripts/tout.exp`, passphrase retirée).
- Trace des textes des programmes (règle 2) : `audits/releves/chaines-openssh.txt` (`strings` sur `ssh-keygen`, `ssh` et `ssh-add` d'OpenSSH 9.9p2) : `Enter file in which to save the key`, `This key is not known by any other names.`, `Are you sure you want to continue connecting (yes/no/[fingerprint])? `, `Warning: Permanently added '%.200s' (%s) to the list of known hosts.`, `Error connecting to agent: %s`.
- Trois faits ajoutés : f65 (`ssh` sort avec 255 en cas d'erreur), f66 (socket de l'agent dans `$HOME/.ssh/agent/`), f67 (`known_hosts`, nouveaux serveurs ajoutés automatiquement).

### Changements
- [majeur] Première connexion : après le bloc de la doc, « Chez toi, comme au chapitre 4, la ligne `This key is not known by any other names.` s'ajoute. La question finit par `(yes/no/[fingerprint])?` (textes du programme `ssh`, relevés le 26 décembre 2026). » Puis « `ssh` la range alors dans `known_hosts` et l'annonce (`Warning: Permanently added …`)[^man-ssh] » (f67). Ces lignes ne sont pas présentées comme un relevé de connexion à github.com ; le remplissage de `Warning: Permanently added …` n'est pas inventé.
- [majeur] « Tu tapes ta passphrase une fois : l'agent garde ensuite ta clé déverrouillée[^man-ssh-agent]. » (f37).
- Tableau de `ssh-add -l` : « réponses principales » ; 1re ligne avec « (ou `Error connecting to agent: …`) » (chaîne du programme) ; 3e ligne « Une ligne `SHA256:…`, ici `384 SHA256:… ID+koffi-kara-exemple@users.noreply.github.com (ECDSA)` ».
- « L'agent démarre vide[^man-ssh-agent] » (f40) ; « Ta passphrase et ta clé privée restent sur ton PC : seule la preuve part vers GitHub[^man-ssh][^man-ssh-agent] » (f8, f64).
- `Enter file in which to save the key` : « texte du programme relevé le 26 décembre 2026 », avec la trace dans `chaines-openssh.txt`.
- Cas `y` à `Overwrite` : « Retire ensuite l'ancienne de ta liste sur GitHub (étape 4). »
- Étape 1, clé existante sans passphrase : « ajoutes-en une avec `ssh-keygen -p -f` suivi du chemin de la clé[^man-ssh-keygen] » (f31) ; passphrase oubliée : étape 2.
- Étape 1 : « ou un dossier `agent`[^man-ssh-agent] » (f66).
- Adresse noreply dans `-C` : commande d'Awa `-C "ID+ton-pseudo@users.noreply.github.com"`, « Mets ton adresse noreply, réglée à la leçon précédente » ; « L'adresse n'est qu'une étiquette[^gh-generer-cle] » (f20) ; exemples de Koffi et d'Aïcha (mini-exercice 2) avec leur adresse noreply ; « À retenir » : `"ton-adresse-noreply"`.
- Ligne 11 : renvoi à `ssh-keygen(1)` (f25) au lieu de Pro Git, tournure propre (« La clé publique porte le nom de la clé privée, suivi de `.pub` »). Pro Git reste pour `Created directory` (f32).
- « parfois fait de plusieurs mots » (leçon et Vocabulaire) ; « qui sert à chiffrer » (Vocabulaire).
- « New SSH key » (ou « Add SSH key ») (f48).
- `[^gh-tester]` ajouté après « GitHub n'en donne pas » (f53).
- Erreur 1, symptôme : « et `echo $?` affiche `255`[^man-ssh] » (f65).
- « Lis-la de l'intérieur » supprimé ; « `eval` le fait exécuter par Bash, ton shell » (f41).
- Sous l'exemple 1 : « Chez toi, l'empreinte, la clé et l'adresse seront les tiennes (les chemins montrés sont ceux d'Awa). »
- Mini-exercice 1, question 2 : « Lui envoie-t-il `id_ecdsa` ? Pourquoi ? » ; solution : « Lui envoyer `id_ecdsa.pub` ne servirait à rien : elle ne prouve rien. »
- « D'autres guides montrent `-t ed25519` ».
- Schéma : flèche 3 prolongée jusqu'au cadre du PC ; « ne sort jamais, protégée par passphrase » ; libellés de GitHub entre « » (« Settings », « SSH and GPG keys ») ; texte alternatif aligné. Rendu vérifié à 360 px.
- Règle 21 corrigée : « Settings », « Access », « SSH and GPG keys », « New SSH key », « Add SSH key », « Title », « Key » entre « » et sans gras, dans la leçon et le schéma.
- Glossaire : **clé SSH** (*SSH key*) en B ; **personal access token** en gras à sa première apparition (ligne 3), défini juste après, et ajouté au Vocabulaire (trois termes nouveaux, la limite).
- Longueur : coupes de l'expert (phrase d'intro de l'exemple 1, « D'où ce test », « Lis-la de l'intérieur », `echo $?`, dessin, « D'autres guides »), plus quelques autres sans style télégraphique (intro de l'exemple 2, « Rien à voir avec un agent d'IA », limite de l'analogie, phrase d'intro de la leçon). Recompte avec les fonctions de `contenu.py` : 1 971 mots.

### Corrections refusées
- Aucune. Une nuance : le renvoi `[^man-ssh]` demandé par l'intégrateur pour la phrase sur `This key is not known…` et `(yes/no/[fingerprint])?` n'est pas mis sur cette phrase, car la page `ssh(1)` ne contient pas ces textes (preuve : `grep` sans résultat dans `fabrication/pages/1556a3e3f9d86fb1.txt` ; ils viennent du programme, voir `chaines-openssh.txt`). Le renvoi `[^man-ssh]` est placé sur la phrase suivante (`known_hosts`, f67), que la page prouve, et la phrase renvoie au chapitre 4.

### Contrôles
- `contenu.py --lecon 0.2 cle-ssh --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 6 alertes `fait-sans-renvoi` (dates de mes relevés et des textes des programmes).
- `tableau_faits.py` : 58 renvois, 0 sortie sans date, 3 termes hors glossaire (**personal access token**, **clé SSH**, **passphrase** : lignes proposées ci-dessous).

### Table des affirmations (lignes ajoutées ou changées)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La clé publique porte le nom de la clé privée, suivi de `.pub` » | f25 |
| « …ou un dossier `agent` » | f66 |
| « ajoutes-en une avec `ssh-keygen -p -f`… » | f31 |
| « L'adresse n'est qu'une étiquette » | f20 |
| « l'agent garde ensuite ta clé déverrouillée » | f37 |
| « L'agent démarre vide » | f40 |
| « Ta passphrase et ta clé privée restent sur ton PC : seule la preuve part vers GitHub » | f8, f64 |
| « (ou `Error connecting to agent: …`) » | chaîne du programme `ssh-add` (`chaines-openssh.txt`) |
| « « New SSH key » (ou « Add SSH key ») » | f48 |
| « GitHub n'en donne pas » | f53 |
| « la ligne `This key is not known by any other names.` s'ajoute… `(yes/no/[fingerprint])?` » | chaînes du programme `ssh` (`chaines-openssh.txt`) ; leçon `ssh-distant` |
| « `ssh` la range alors dans `known_hosts` et l'annonce » | f67 ; chaîne `Warning: Permanently added …` |
| « et `echo $?` affiche `255` » | f65 |
| « Retire ensuite l'ancienne de ta liste sur GitHub » | f27 (recopier la nouvelle clé publique), f61 |

## Glossaire proposé

Mis à jour après la relecture 1 (décisions de l'intégrateur : « clé SSH » en B ; ajout de « personal access token » en A).

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| clé SSH (la) | B | *SSH key*, paire de clés | Paire de fichiers créée par `ssh-keygen` : une clé privée qui reste sur ton PC et une clé publique (`.pub`) que tu ajoutes à GitHub pour te connecter sans mot de passe | « klé ès-ès-ach » | 0.2 |
| passphrase (la) | A | phrase secrète | Mot de passe, parfois fait de plusieurs mots, qui sert à chiffrer la clé privée SSH sur le disque ; perdue, elle ne se récupère pas | « pass-fréïz » | 0.2 |
| personal access token (le) | A | PAT | Long code créé par GitHub, à coller à la place du mot de passe quand Git le demande en HTTPS ; à ne pas confondre avec le token d'un LLM | « peur-so-nal ak-sès to-keun » | 0.2 |

## Correction de l'intégrateur après le test visuel — 2026-12-26

- `visuel.py 0.2 --chapitre 9` a trouvé un bloquant : la page défilait en largeur sur un téléphone.
- La cause était le mini-exercice 2, question 2. L'empreinte `ECDSA key fingerprint is SHA256:…`
  était écrite en code dans la phrase, et ne passait pas à la ligne.
- Correction : la question renvoie à « la ligne ci-dessous », et l'empreinte est maintenant dans
  un bloc `text`.
- Contrôles : `contenu.py` 0/0, puis `visuel.py` 0/0 sur le chapitre réassemblé.

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx` (elle contient déjà la retouche de l'intégrateur : mini-exercice 2, question 2, empreinte dans un bloc `text`, forme gardée). Rapport : `../relecture-eleve-chapitre-9.md`.

### Changements
- Mineur 14 (`:387`) : sous l'exemple 1, « L'option `-f` y donnait le fichier : la question du fichier manque donc. » devient « Chez toi, `ssh-keygen` pose d'abord la question du fichier : appuie sur Entrée. Le relevé l'a évitée en fixant le fichier. » (c'est `ssh-keygen` qui pose la question, pas Git).
- Mineur 14 (`:415`) : « (les chemins montrés sont ceux d'Awa) » devient « Tes chemins porteront ton nom d'utilisateur, pas `awa`. »
- Gênant 5 (`:377`) : « Note-la dans ton gestionnaire de mots de passe (module 0.0). » devient « Note-la sur un papier rangé chez toi, ou dans un gestionnaire de mots de passe. » Aucun produit nommé (pas de source lue) ; plus de renvoi au module 0.0, qui n'en nomme aucun.
- Longueur : la version reçue faisait 2 003 mots avec ces ajouts. Coupe de « GitHub n'a reconnu aucune de tes clés. » (erreur 1 : le symptôme le dit déjà) et formulations plus courtes. Recompte avec les fonctions de `contenu.py` : 1 980 mots.

### Corrections refusées
- Aucune.

### Contrôles
- `contenu.py --lecon 0.2 cle-ssh --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 6 alertes `fait-sans-renvoi` (dates de mes relevés).
- `tableau_faits.py` : 58 renvois, 0 terme hors glossaire, 0 sortie sans date.
