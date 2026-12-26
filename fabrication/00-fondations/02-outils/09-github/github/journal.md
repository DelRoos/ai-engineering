# Journal de fabrication — `0.2/github`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées (WebSearch) : « docs.github.com adding locally hosted code to GitHub git remote add origin push -u », « docs.github.com pushing commits to a remote repository rejected non-fast-forward », « docs.github.com creating a new repository "Initialize this repository with" », « GitHub docs removing sensitive data from a repository revoke secret compromised », « git pousser vers un dépôt distant git push origin main Pro Git français », « docs.github.com inviting collaborators to a personal repository "Add people" ».
- Règle commune 18 : seules les pages `docs.github.com/en/…` sont citées (licence CC BY 4.0, vérifiée dans le fichier `LICENSE` du dépôt `github/docs`, déjà en cache le 2026-12-25). Aucune page `docs.github.com/fr/…` n'est citée.
- Règle commune 17 : pour Git, pages versionnées `git-scm.com/docs/git-push/2.53.0`, `git-pull/2.53.0`, `git-remote/2.53.0` (la version d'Awa). Toutes trois existent.
- Pages lues avec `lire_page.py` le 2026-12-26 : « Adding locally hosted code to GitHub », « Creating a new repository », « About repositories », « Managing remote repositories », « Pushing commits to a remote repository », « Dealing with non-fast-forward errors », « Inviting collaborators to a personal repository », « Troubleshooting cloning errors », « Removing sensitive data from a repository », `git-push/2.53.0`, `git-pull/2.53.0`, `git-remote/2.53.0`.
- Pages déjà en cache, ouvertes et citées avec leur date de lecture : « About remote repositories » et « Error: Permission denied (publickey) » (lues le 2026-12-26 par une autre leçon du chapitre) ; Pro Git fr « Travailler avec des dépôts distants » (lue le 2026-12-03 ; une nouvelle lecture a rendu le cache, `date_consultation` reste donc 2026-12-03).

### Écarté
- Pages `docs.github.com/fr/…` et versions « enterprise-server » : interdites (règle 18) ou hors sujet (GitHub Enterprise).
- Tutoriels Atlassian, DataCamp : la documentation officielle et Pro Git suffisent.
- `git-scm.com/docs/git-push/fr` : traduction ; je cite la page anglaise versionnée.
- Page « Quickstart for repositories » : elle fait cocher « Initialize this repository with a README », l'inverse de ce qu'il faut pour pousser un dépôt existant.

### Doutes
- La page « Creating a new repository » écrit « select , then click New repository » : l'icône du bouton n'est pas dans le texte lu. La leçon dit seulement « le bouton en haut à droite ».
- La page « Adding locally hosted code » ne dit pas si la page Quick Setup propose un choix SSH/HTTPS. La leçon ne l'affirme pas : elle fait vérifier la forme de l'URL, et l'écrire sous la forme SSH sinon (forme donnée par « Managing remote repositories »).

## Extraction — 2026-12-26

### Décisions
- 64 faits, 15 sources ; `sources.py` : 0 bloquant.
- f34 (sortie de push selon le transport), f62 (dépôt « distant » sur la même machine) : gardés pour justifier la méthode des relevés (journal), non cités dans la leçon.
- Contradiction notée : la page « Managing remote repositories » montre `fatal: remote origin already exists.`, alors que Git 2.54 affiche `error: remote origin already exists.` (relevé). La leçon montre le relevé ; le fait f48 ne cite que l'explication de la doc, pas le préfixe.
- Contradiction notée : la page « Dealing with non-fast-forward errors » montre `! [rejected] main -> main (non-fast-forward)` et un vieux texte d'aide ; Git 2.54 affiche `(fetch first)` et des lignes `hint:` différentes quand le dépôt distant a des commits inconnus en local. La leçon montre le relevé.

### Écarté
- `git push --force-with-lease`, `git pull --rebase` en détail, `git remote rename`/`rm` : hors périmètre (9.3 demande remote, push, pull, clone, push refusé).

### Doutes
- aucun sur les faits retenus.

## Plan — 2026-12-26

### Décisions
- Ordre : problème (Koffi et Aïcha s'envoient des fichiers), dépôt d'essai `kara-github` (règle 3), le remote (dépôt distant, nom court, URL SSH), analogie, créer le dépôt vide (sans README), relier et premier push (`-u`), schéma, exemple 1, quotidien (clone SSH, push, pull, collaborateur), exemple 2, push refusé (pourquoi, puis quoi faire), exemple 3, réglage `pull.rebase false`, prudence `--force`, `<Attention>` secrets, 2 erreurs, 2 mini-exercices.
- Point décisif relevé : avec Git 2.53/2.54 et sans réglage `pull.*`, `git pull` sur des historiques divergents s'arrête (`fatal: Need to specify how to reconcile divergent branches.`), comme le dit la doc 2.53 (f37 : `--ff-only` « is the default »). La leçon doit donc donner la sortie : `git pull --no-rebase` (fusion, chapitre 7), et le réglage `git config --global pull.rebase false`. La leçon `config-git` n'a pas réglé `pull.rebase` (vérifié dans `cours/06-git-sur-ton-pc.mdx`). J'ai choisi la fusion plutôt que le rebase : c'est ce que le module 0.0 a décrit (`git pull` = fetch + fusion) et ce que la leçon 9.4 annonce (« `git pull` = `fetch` + fusion »).
- Pour que l'exemple 2 soit vrai, Aïcha doit pouvoir pousser sur le dépôt de Koffi : une phrase sur l'invitation de collaboratrice (Settings, Collaborators, Add people), sourcée. Aucune leçon du chapitre n'a ce point dans son périmètre ; je le signale dans le rapport.
- Analogie : le cahier de caisse de la coopérative au bureau de Kara. Limites : GitHub refuse une copie quand l'autre a ajouté des pages qu'on n'a pas (un secrétaire, lui, collerait tout) ; seuls les commits voyagent.
- Erreurs : `src refspec main does not match any` (dépôt sans commit) et `remote origin already exists` (URL mal tapée, `set-url`). L'erreur `Permission denied (publickey)` est seulement nommée, avec renvoi à la leçon 9.2 (son périmètre).
- Mini-exercice 2 : Awa publie son propre dépôt et joue Aïcha avec un second clone dans un autre dossier ; elle peut ainsi tout faire seule, sur un seul PC.
- Termes en gras : **remote** (A, absent du glossaire : proposé), **push** (A, déjà au glossaire), **git pull** (A, déjà au glossaire, rappel du module 0.0).

### Écarté
- Montrer les lignes `remote:` du clone ou du pull : celles du relevé viennent de `git-upload-pack` local, pas de GitHub (règle 20). Elles sont coupées (`…`), et la leçon dit que GitHub peut ajouter des lignes `remote:`.
- `git push --force` : une phrase de prudence, sans exemple (règle 24).
- La vérification de `check.py` citée par la fiche (« vus dans la notion `github` ») : `check.py` ne cherche des secrets que dans les dossiers d'exercices de la formation (`outils/check.py`, fonction `secrets`), pas dans le dépôt d'Awa ; le présenter ici aurait été trompeur. La leçon renvoie au `.gitignore` (chapitre 6) et au chapitre 10 (`proteger-depot`). À trancher par l'intégrateur.

### Doutes
- `origin/HEAD` apparaît dans le `git log` de Koffi après un pull (relevé, Git 2.54). Je ne l'explique pas (branches de suivi : 9.4), je dis seulement que les étiquettes `origin/…` montrent où en était GitHub et renvoie à 9.4.

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026, vers 13 h (heure de Lomé), dans le dossier temporaire `ch9-github/` (hors du dépôt), avec **Git 2.54.0** (`git --version`) sous macOS, dans un pseudo-terminal (`script -q /dev/null bash scripts/tout.sh < /dev/null`), `LANG=C LC_ALL=C TZ=Africa/Lome`, couleurs coupées et sans pager dans un fichier de configuration propre au relevé (`GIT_CONFIG_GLOBAL`, avec `init.defaultBranch = main`), `HOME` du relevé (un dossier pour le PC de Koffi, un pour celui d'Aïcha, un pour le mini-exercice 2). `user.name` et `user.email` réglés en local dans chaque dépôt (sans `--global`) : Koffi Mensah <koffi@example.com>, Aïcha Diallo <aicha@example.com>, et « Awa Exemple » <awa@example.com> pour le mini-exercice 2. Aucun nom n'apparaît dans les sorties montrées.
- Règle 20, le « GitHub » local : les dépôts GitHub sont des dépôts nus (`git init --bare -b main`) rangés dans `<dossier-temporaire>/github/koffi-kara-exemple/site-karite.git` et `<dossier-temporaire>/github/ton-pseudo/kara-github.git`. Pour que Git affiche les vraies URL de GitHub sans aucune connexion réseau, `GIT_SSH_COMMAND` pointe vers un faux `ssh` (`audits/releves/scripts/fakessh`) : Git l'appelle comme il appellerait `ssh git@github.com "git-receive-pack 'koffi-kara-exemple/site-karite.git'"`, et le script lance cette commande dans le dossier local qui joue GitHub (`GIT_SSH_VARIANT=simple`). Aucune connexion vers `github.com` (règle 19). Conséquence : les lignes `To github.com:koffi-kara-exemple/site-karite.git`, `From github.com:…` et `error: failed to push some refs to 'github.com:…'` sont celles que Git a vraiment écrites ; je n'ai remplacé aucun chemin dans les sorties montrées.
- Ce qui reste propre au relevé : les lignes `remote: …` (envoyées par le `git-upload-pack` local, GitHub peut écrire autre chose) et `Delta compression using up to 8 threads` (dépend du nombre de cœurs du PC). Elles sont coupées dans la leçon (`…`), et les extraits sont annoncés comme tels.
- Les lignes de progression (`Counting objects: 25% …`) sont réécrites sur place dans un terminal ; le relevé brut les garde collées. Elles sont coupées dans la leçon.
- `git pull --no-rebase` a été relevé avec `GIT_EDITOR=true` : l'éditeur garde le message proposé, comme Awa qui enregistre et quitte nano sans rien changer. Le message relevé du merge commit est `Merge branch 'main' of github.com:koffi-kara-exemple/site-karite`.
- Le mini-exercice 2 a été relevé de bout en bout (`audits/releves/releve-mini2.txt`) : push `* [new branch]`, clone `kara-github-aicha`, push, puis `git pull` avec `Fast-forward` et `equipe.md`.
- Transcriptions dans `audits/releves/releve-complet.txt` et `releve-mini2.txt`, scripts dans `audits/releves/scripts/`. Chemins réels remplacés : dossier personnel du relevé par `/home/awa`, dossier temporaire par `<dossier-temporaire>`. Les lignes `Initialized empty Git repository in …` ne sont pas montrées dans la leçon.
- Interface (règle 21) : noms de boutons en anglais, en gras, d'après la doc de GitHub (**New repository**, **Public**, **Private**, **Create repository**, **Quick Setup**, **Settings**, **Collaborators**, **Add people**), datée une fois : « (Interface décrite d'après la documentation de GitHub, décembre 2026.) ». `tableau_faits.py` les liste comme « termes en gras absents du glossaire » : ce sont des libellés d'interface, pas des termes du glossaire.
- Offre gratuite datée : « autant de collaborateurs que tu veux (offre relevée le 26 décembre 2026) ».
- Schéma `assets/github-schema.svg` : 7 éléments (GitHub/origin, deux PC, quatre flèches numérotées, légende, nom court origin). Le sens ne tient pas à la couleur : numéros 1 à 4 avec légende, trait plein (envoi) et pointillés (récupération) avec légende. Texte à 28 px dans un `viewBox` de 720 de large, rendu vérifié avec `rsvg-convert -w 360` (lisible). Les noms (kara-github, site-karite, koffi-kara-exemple) et les commandes sont ceux des exemples.
- Transparence (règle 11 de `commun.md`) : j'ai ouvert `outils/contenu.py` pour savoir comment il compte les mots (il n'affiche rien quand tout passe) et j'ai refait son calcul (`nb_mots`, `sans_code`, sans les balises, les renvois ni le texte alternatif) : 1 951 mots de prose. Conclusion : dans la cible, près du haut ; la notion ne demande pas de coupe, car push refusé et pull divergent font partie du périmètre 9.3.
- Alertes `fait-sans-renvoi` de `sources.py` (10) : toutes portent sur la date de mes propres relevés (« Sortie relevée le 26 décembre 2026 ») ou la date de l'interface. Pas de source externe possible ni utile.

### Écarté
- Montrer la sortie complète du `git pull` refusé : 12 lignes `hint:` ; un extrait garde la ligne `From`, la première ligne `hint:`, la ligne `pull.rebase false  # merge` et la ligne `fatal:`.
- Montrer le message `Repository not found` comme sortie d'un push : non relevable (message de GitHub) ; la doc ne le décrit que pour un clone, la leçon le dit ainsi.

### Doutes
- Lignes `hint:` : elles peuvent manquer ou changer avec Git 2.53 (le cadre du chapitre le dira, règle 6). La ligne `fatal: Need to specify how to reconcile divergent branches.` et le comportement par défaut sont confirmés par la doc 2.53 (f37).
- `pack-reused 0 (from 0)` : affichage de Git 2.54 ; il peut différer légèrement avec Git 2.53. Sans effet sur le raisonnement.
- Le poids de 334 octets est celui du relevé ; chez Awa, il sera du même ordre pour ces deux petits fichiers.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un dépôt distant est une autre copie de ton projet, hébergée ailleurs, sur Internet ou sur un réseau » | f1 |
| « Collaborer, c'est y envoyer tes commits et y prendre ceux des autres » | f2 (même renvoi que la phrase précédente) |
| « Pour joindre ce dépôt, Git a besoin de son adresse, son URL » | f3 |
| « Le remote principal s'appelle en général `origin` » | f4 |
| « `git clone` crée tout seul le remote `origin` » | f47 |
| « GitHub accepte deux sortes d'URL : HTTPS et SSH… Une URL SSH a cette forme » | f5 |
| « Tu travailles en SSH, avec la clé de la leçon précédente » | règle de la formation (chapitre 9 : leçon 9.2) ; f6 |
| « clique sur le bouton en haut à droite… puis sur **New repository** » | f8 |
| « Le nom compte 100 caractères au plus : lettres sans accent, chiffres, point, tiret et tiret bas » | f9 |
| « Un dépôt **Public** est lisible par tout le monde… **Private**… toi et les personnes que tu invites » | f56, f57 (f10 pour le choix) |
| « Ne coche ni README, ni `.gitignore`, ni licence. La doc de GitHub le demande, pour éviter des erreurs et un conflit de fusion » | f12 (gh-local-code) ; f11 (conflit de fusion, gh-new-repo) |
| « GitHub aurait un commit que ton dépôt n'a pas, et ton premier push serait refusé » | déduction, annoncée (« Tu le comprendras plus bas »), à partir de f42/f43 |
| « Tu pourras ajouter ces fichiers après le push » | f12 |
| « Clique sur **Create repository** » | f13 |
| « En haut, un bouton copie l'URL du dépôt » | f14 |
| « Si elle commence par `https://`, écris-la toi-même sous la forme SSH » | f50 (gh-remotes) |
| « `git remote add origin <url>` enregistre le remote `origin` avec cette URL » | f18 |
| « `git remote -v` affiche chaque nom avec son URL, pour vérifier » | f15 (gh-local-code) ; f19 |
| « `git push -u origin main` envoie ta branche `main` vers la branche `main` d'`origin` » | f21 ; f16 |
| « Git envoie seulement les données qui manquent sur GitHub » | f20 |
| « L'option `-u` retient `origin/main` comme branche amont… `git push` et `git pull` sans argument savent ensuite où aller » | f23, f22 |
| « `*` marque une branche nouvelle sur GitHub » | f25 |
| « L'avant-dernière ligne du push confirme l'effet de `-u` » ; « `git status` dit que `main` est à jour » | relevé du 26 décembre 2026 |
| « Une ligne coupée ici donne le poids de ce push : 334 octets » | relevé du 26 décembre 2026 |
| « GitHub peut aussi ajouter ses propres lignes, qui commencent par `remote:` » | règle commune 20 (formulation imposée), sans renvoi |
| « Si ta clé a une phrase secrète, SSH peut te la demander » | f7 |
| « si Git répond `Permission denied (publickey)`, GitHub a refusé ta connexion » | f64 |
| « Sans argument, il pousse la branche courante vers sa branche amont » | f22, f24 |
| « Le clone règle tout seul `origin` et la branche amont de `main` » | f33 (renvoi doc-git-push) ; f47 (origin, déjà prouvé plus haut) |
| « Il lance d'abord `git fetch`, qui les télécharge, puis il les intègre dans ta branche » | f63, f35 |
| « Koffi l'invite donc : **Settings**, puis **Collaborators**, puis **Add people**. Aïcha devient collaboratrice quand elle accepte » | f54, f55 |
| « Le plan gratuit permet autant de collaborateurs que tu veux (offre relevée le 26 décembre 2026) » | f53 |
| « La ligne `4731d09..be9c0e6` dit que `main` est passée de l'ancien commit au nouveau » | relevé ; format `<old>..<new>` de la sortie de push (doc git-push, section OUTPUT) |
| « Git a donc fait un fast-forward » | relevé (`Fast-forward`) ; leçon `fusionner` |
| « Un push marche si tu as le droit d'écrire et si personne n'a poussé entre-temps » | f45 |
| « Le commit d'Aïcha sortirait de `main` sur GitHub : son travail disparaîtrait du site partagé » | f28 |
| « Git refuse donc ce push : ce n'est pas un fast-forward. Le symbole `!`… Git n'a même pas essayé de l'envoyer » | f29, f26, f27 (renvoi doc-git-push en fin de la troisième phrase) |
| « rien n'a changé, ni chez toi ni sur GitHub » | déduction de f27 (« did not try to send the ref at all ») |
| « récupérer d'abord les commits de l'autre, et les fusionner avec les tiens » | f46 |
| « `git pull` fait les deux en une seule commande » | f44 |
| « Cette fusion crée un merge commit… ton push devient un fast-forward : GitHub l'accepte » | f30, f31 |
| « Par défaut, `git pull` ne fait que des fast-forward. Il s'arrête si les deux historiques ont divergé » | f37 |
| « `git pull --no-rebase` lance une fusion, comme `git merge` » | f38 |
| « La ligne `From` montre que le commit d'Aïcha est téléchargé. Mais il n'est pas fusionné » | relevé (ligne `From`, puis `fatal:`) ; f63 |
| « Git ouvre nano avec un message déjà prêt » | leçon `config-git` (core.editor nano) et leçon `fusionner` (éditeur pour un merge commit) ; message relevé |
| « Les étiquettes `origin/…` montrent où en était GitHub au dernier pull » | déduction du relevé ; renvoi à la leçon 9.4 |
| « règle ton choix une fois pour toutes » (`git config --global pull.rebase false`) | f39 |
| « La valeur `false` veut dire « fusionner » » | f40 |
| « Tu peux aussi l'annuler avec `git merge --abort` » | f41 |
| « `git push --force`… sert seulement quand on veut vraiment perdre de l'historique » | f32 |
| « Ne pousse jamais un secret : mot de passe, clé d'API, jeton, fichier `.env` » | f17 (`.env` et jeton : règle commune 24, glossaire « secret ») |
| « Sur un dépôt public, tout le monde peut le lire » | f56 |
| « Avant ton premier push, lance `git status` et vérifie ton `.gitignore` (chapitre 6) » | règle de la formation (fiche, point sécurité ; leçon `gitignore`) |
| « Si un secret est parti, change-le ou révoque-le tout de suite » | f58 |
| « L'effacer dans un nouveau commit ne suffit pas : il reste dans les anciens commits » | déduction (chapitre 6 : un commit garde l'instantané) |
| « Il reste aussi dans les clones des autres, que tu ne peux pas nettoyer » | f59 |
| « GitHub bloque certains secrets qu'il reconnaît, sur les dépôts publics » | f60, f61 |
| Erreur 1, « Sans commit, la branche `main` n'existe pas encore » | leçon `branches` (une branche est un pointeur vers un commit) + relevé |
| Erreur 2, « Le nom `origin` existe déjà dans son dépôt, avec l'URL fausse » | f48 |
| Erreur 2, « la doc de GitHub décrit le message `Repository not found` pour un clone… » | f51 |
| Erreur 2, « Change l'URL du remote existant avec `git remote set-url` » | f49 |
| Erreur 2, « copie et colle l'URL depuis la page du dépôt » | f52 |
| Mini-exercice 2, « Le nom ajouté après l'URL de `git clone` choisit le dossier, comme au module 0.0 » | module 0.0 (déjà enseigné) + relevé `Cloning into 'kara-github-aicha'...` |
| Mini-exercice 2, « `git pull` affiche donc une ligne `Fast-forward`, puis `equipe.md` » | relevé du 26 décembre 2026 (`releve-mini2.txt`) |
| Toutes les sorties `text` | relevé du 26 décembre 2026 (Git 2.54.0), `audits/releves/` |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| remote (le) | A | dépôt distant | Nom court (`origin` en général) associé à l'URL d'un autre dépôt, vers lequel tu pousses (`git push`) et depuis lequel tu tires (`git pull`) ; `git remote -v` les affiche | « ri-mote » | 0.2 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md` (0 bloquant, 4 majeurs, 15 mineurs). Décisions de l'intégrateur appliquées (message du 26 décembre 2026), dont la règle 21 corrigée et l'ajout de l'invitation de collaboratrice à mon périmètre dans `regles-communes.md`.

### Majeurs (tous appliqués)
- **Algorithme de hash** : une phrase « garde la valeur par défaut, SHA-1 » (f65, `gh-new-repo`), avec sa raison : mon dépôt est en SHA-1, constaté par `git rev-parse --show-object-format` → `sha1` (relevé du 26 décembre 2026, `audits/releves/releve-hash.txt`), et Git ne peut pas pousser entre deux algorithmes différents (f66, `gh-pushing`).
- **Secrets** : `git status` remplacé par `git log --stat` (leçon `git-log-avance`, chapitre 8), qui liste les fichiers de chaque commit ; plus aucun `.env` ni fichier de mots de passe ne doit y figurer ; `.gitignore` en plus.
- **Qui refuse le push** : analogie (« Git, lui, refuse d'envoyer ta copie »), paragraphe du refus (« Ton Git refuse donc d'envoyer… `rejected`… Un refus de GitHub lui-même s'afficherait `remote rejected` », f27 et f68, `git-push/2.53.0`), mini-exercice 1 (question et solution), et une demi-phrase sur `--force` (« Elle lève le refus de ton Git, et GitHub accepterait : le commit d'Aïcha sortirait de `main` »). Ce dernier point est une déduction de f27/f68 (le refus `rejected` est local) ; je n'ai pas relevé de `--force` (règle 24).
- **Dernière ligne du push** : « La dernière ligne du push, `branch 'main' set up to track 'origin/main'`, confirme l'effet de `-u`. »

### Mineurs (tous appliqués)
- Renvoi `[^gh-new-repo]` ajouté après « conflit de fusion » (f11).
- Bouton de création : la leçon donne `https://github.com/new` (adresse citée par la page, f67) et dit que le menu du coin en haut à droite propose aussi la page « New repository » (f8). Aucune icône décrite.
- Exemple de transformation de l'URL `https://…` en `git@github.com:…` (f50, `gh-remotes`).
- `git remote -v` présenté comme déjà tapé au module 0.0 (règle 25).
- « branche amont (*upstream*) » et « `-u` (`--set-upstream`) », sans gras (le terme sera défini en 9.4).
- Invitation : étape finale ajoutée (« Il cherche `aicha-kara-exemple` et clique sur « Add aicha-kara-exemple to site-karite ». Aïcha reçoit un e-mail », f71 et la page « Inviting collaborators », étape « Click Add NAME to REPOSITORY ») ; droit d'écriture sourcé par une nouvelle page lue le 26 décembre 2026, « Permission levels for a personal account repository » (f70 : « can pull (read) … and push (write) changes »). L'URL demandée a été redirigée vers `docs.github.com/en/repositories/…/permission-levels-for-a-personal-account-repository` ; je cite l'URL du cache.
- « `git pull` peut faire les deux » (au lieu de « fait »).
- Raison du choix de la fusion : elle ne réécrit aucun commit ; la doc dit le mode rebase « potentially dangerous » sur un historique publié (f69).
- `fetch first` traduit (« récupère d'abord »).
- `origin/…` : « au dernier pull ou push ».
- Ordre en cas de conflit dans la solution du mini-exercice 1 : la fusion s'arrête avant nano ; régler, `git add`, `git commit` (chapitre 7).
- Erreur 2 : la faute est dans le nom du dépôt (`site-karitte`), plus dans le compte (règle 22). Relevé refait (`audits/releves/releve-erreur2.txt`, script `err2.sh`) : même message `error: remote origin already exists.`
- Prononciation « ri-mote » (leçon, Vocabulaire et Glossaire proposé).
- Vocabulaire, `git pull` : « (fetch, puis intégration : fast-forward ou fusion) ».
- Trace : `gitconfig` du relevé gardé dans `audits/releves/scripts/gitconfig`. Pour rejouer, le placer dans `<dossier-temporaire>/gitconfig` (chemin lu par `env.sh`).

### Règle 21 corrigée
- Libellés de l'interface de GitHub écrits entre « » et sans gras : « New repository », « Public », « Private », « Create repository », « Quick Setup », « Settings », « Collaborators », « Add people », « Add aicha-kara-exemple to site-karite ». Le SVG ne contient aucun libellé d'interface. `tableau_faits.py` ne liste plus que `remote` hors glossaire.

### Longueur
- Les ajouts portaient la leçon à 2 095 mots (bloquant). Coupes faites, sans style télégraphique : phrase « La ligne `4731d09..be9c0e6`… » (proposée par l'expert), « Koffi n'avait fait aucun commit depuis » réduite, dernière phrase du mini-exercice 2, phrase d'annonce « Cette leçon t'apprend… », détail des horaires dans le problème, paragraphe « Pour le faire chez toi » réduit à un renvoi au mini-exercice 2, phrase sur l'empreinte SSH (déjà en 9.2), phrase `Repository not found` de l'erreur 2 (conditionnelle, non relevable), quelques reformulations. Résultat : 1 992 mots (compte de `contenu.py`).

### Refusé
- Aucune correction refusée.

### Contrôles après corrections
- `contenu.py --lecon 0.2 github --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 10 alertes `fait-sans-renvoi` (dates des relevés et de l'interface).
- `tableau_faits.py` : 48 renvois, 1 terme hors glossaire (`remote`, proposé), 0 sortie sans date.

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx`. Rapport : `../relecture-eleve-chapitre-9.md`.

### Appliqué
- **Gênant 1 (bloc de l'exemple 1)** : avant le bloc, « Lis ce bloc sans le taper : il vise le dépôt de Koffi. Chez toi, tu taperas les mêmes commandes avec ton pseudo (mini-exercice 2). » Après la sortie : si Awa l'a tapé quand même, `git remote set-url origin <ton-url>` change l'URL, ou `git remote remove origin` retire le remote. Ces deux commandes sont prouvées par la page `git-remote/2.53.0` déjà lue (f72 : « Remove the remote named <name>… » ; f73 : « Change URLs for the remote. »).
- **Gênant 7 (invitation)** : « Sous le nom du dépôt, il ouvre l'onglet « Settings » du dépôt, pas les réglages de son compte », d'après la page « Inviting collaborators » (f74 : « Under your repository name, click Settings. »). Libellés entre « », sans gras (règle 21).
- **Mineur 15** : « Ce push pèse 334 octets (relevé), presque rien pour ton forfait. » 334 octets est la valeur de `releve-complet.txt` (`Writing objects: 100% (4/4), 334 bytes`).

### Longueur
- Les ajouts portaient la leçon à 2 040 mots. Coupes : « Collaborer, c'est y envoyer tes commits… » (redit par l'analogie et les définitions de push et pull) ; la phrase sur la protection de push de GitHub (filet présenté comme peu fiable, le chapitre 10 traite la protection des secrets) ; la dernière phrase de la solution 3 du mini-exercice 1 (déjà montrée dans l'exemple 3) ; l'introduction de l'exemple 1, resserrée. Résultat : 1 997 mots.
- La source `gh-pushing` reste citée (algorithme de hash) ; les faits f60 et f61 ne sont plus utilisés dans la leçon.

### Refusé
- Aucun.

### Contrôles
- `contenu.py --lecon 0.2 github --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 10 alertes `fait-sans-renvoi` (dates des relevés et de l'interface).
- `tableau_faits.py` : 49 renvois, 0 terme hors glossaire, 0 sortie sans date.

## Correction après relecture expert du QCM — 2026-12-26

Version d'avant copiée dans `brouillons/v3.mdx`. Problème signalé : la leçon disait qu'un README coché sur GitHub ferait refuser le premier push, sans dire comment en sortir ; la règle « `git pull --no-rebase`, puis `git push` » ne marche pas dans ce cas.

### Relevé
- Refait le 26 décembre 2026, Git 2.54.0, même procédé (pseudo-terminal, dépôt nu local qui joue GitHub, faux `ssh`) : script `audits/releves/scripts/readme.sh`, transcription `audits/releves/releve-readme.txt`. Le dépôt nu `koffi-kara-exemple/site-karite-readme.git` reçoit d'abord un commit « Initial commit » avec un `README.md` (« # site-karite-readme »), sans lien avec le dépôt local. Le contenu exact du README que crée GitHub n'est pas sourcé : seul compte qu'il existe un `README.md` des deux côtés.
- Constats : push refusé (`! [rejected] main -> main (fetch first)`) ; `git pull --no-rebase` : `There is no tracking information for the current branch.` (code 1, le `-u` n'a rien réglé puisque le push a échoué) ; `git pull --no-rebase origin main` : `fatal: refusing to merge unrelated histories` (code 128) ; `git pull --no-rebase --allow-unrelated-histories origin main` : `CONFLICT (add/add): Merge conflict in README.md` (code 1) ; après résolution, `git add README.md`, `git commit`, puis `git push -u origin main` passe (`4832986..a0e8b62  main -> main`).

### Décisions
- Sortie retenue, sans `--force` : `git pull --no-rebase --allow-unrelated-histories origin main`, puis résolution du conflit éventuel (chapitre 7), puis `git push -u origin main`. Source : `git-pull/2.53.0`, option `--allow-unrelated-histories` (f75 : « By default, git merge command refuses to merge histories that do not share a common ancestor… »). Autre voie écartée : recréer le dépôt GitHub sans README (plus de clics, et la suppression d'un dépôt n'est pas sourcée ici).
- Nouvel encadré `<Erreur titre="Premier push refusé : le dépôt GitHub a déjà un README">` (symptôme, cause, correction) ; la phrase de la section « Créer le dépôt vide » renvoie à cet encadré ; la puce de « À retenir » sur le push refusé renvoie aussi à « l'erreur dédiée ».
- Pour rester sous 2 000 mots, l'ancien encadré « error: remote origin already exists. » est retiré : son contenu passe dans la note qui suit l'exemple 1 (le message relevé, puis `git remote set-url` ou `git remote remove`), et le conseil « copie l'URL plutôt que de la taper » passe dans le paragraphe « Quick Setup » (`gh-erreurs-clonage`). Le QCM qui s'appuierait sur cet encadré doit vérifier que le message et `set-url` restent dans la leçon (ils y sont).
- Autres coupes : phrase sur la phrase secrète SSH (vue en 9.2), commentaire du graphe resserré, renvoi `origin/…` raccourci, solution 2 du mini-exercice 1, phrase « Les lignes `hint:` le disent aussi », problème de départ resserré.

### Contrôles
- `contenu.py --lecon 0.2 github --executer` : 0 bloquant, 0 alerte ; 1 993 mots.
- `sources.py` : 0 bloquant, 13 alertes `fait-sans-renvoi` (dates de relevés).
- `tableau_faits.py` : 48 renvois, 0 terme hors glossaire, 0 sortie sans date.
