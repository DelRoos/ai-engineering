# Relecture expert (étape 8) : QCM des chapitres 5 et 6 (module 0.2)

Relu le 27 décembre 2026. Aucun fichier du dépôt modifié.

**Fichiers relus**
- 00-fondations/02-outils/qcm/05-vscode-et-markdown.yaml (q055 à q069)
- 00-fondations/02-outils/qcm/06-git-sur-ton-pc.yaml (q070 à q085)

**Contrôles faits**
- `outils/qcm.py … --valider` : RÉUSSI pour les deux, 0 bloquant, 0 alerte.
- Git 2.54.0 (macOS), dépôts temporaires neufs, identité de test, `GIT_CONFIG_GLOBAL=/dev/null`.
- Markdown : API de rendu de GitHub (`api.github.com/markdown`) et markdown-it 15.2.1.
- VS Code : pages officielles gardées dans `fabrication/pages/`.

**Bilan**

| QCM | Bloquants | Majeurs | Mineurs |
| --- | --- | --- | --- |
| Chapitre 5 | 1 | 5 | 8 |
| Chapitre 6 | 1 | 4 | 11 |

Les textes proposés sont en clair : dans le YAML, double les `\` et échappe les `"`.

---

# QCM 6 : Git sur ton PC

## Bloquant

**[bloquant] q082 b (l. 277) : la bonne réponse dit l'inverse de la vérité.**
- « `.gitignore` ignore les fichiers déjà suivis » se lit : Git exclut les fichiers suivis. La leçon (l. 1440) dit : « `.gitignore` n'agit jamais sur un fichier déjà suivi ». Aucune réponse n'est donc juste telle qu'écrite.
- **Correction minimale** : « `.gitignore` n'agit pas sur un fichier déjà suivi ; lancer `git rm --cached .env`, puis faire un commit ».
- **Mieux**, car la question copie l'exemple 3 et ne dit rien du secret resté dans l'historique. Vérifié : après le commit, `git show HEAD~1:.env` affiche encore la clé.
  - Énoncé : « `.env` était dans un commit. Aïcha l'ajoute à `.gitignore`, lance `git rm --cached .env`, puis fait un commit. Où est `.env` maintenant ? »
  - a : « Effacé du disque, mais lisible dans l'historique ». « Faux. `--cached` retire le fichier de l'index et le laisse sur le disque. »
  - b (juste) : « Sur le disque, et encore lisible dans l'historique ». « Juste. Git ne le suit plus, mais l'ancien commit garde son contenu. Si ce commit a été partagé, il faut changer la clé. »
  - c : « Sur le disque, et effacé de tout l'historique ». « Faux. Le nouveau commit ne change pas les anciens. »
  - d : « Sur le disque, et toujours suivi par Git ». « Faux. Après ce commit, `.gitignore` agit et Git ne le signale plus. »

## Majeurs

**[majeur] q083 d (l. 299) : explication fausse.**
- Elle dit que le `.gitignore` **racine** exclut `logs/`. Or le choix d vient de le déplacer : il n'y en a plus à la racine.
- **Preuve** : avec le fichier déplacé, `git status -s -u` affiche `logs/.gitignore`, `logs/debug.log` **et** `logs/important.log`. Plus rien n'est ignoré.
- **À écrire** : « Faux. Dans `logs/`, le motif `logs/` viserait `logs/logs/`. Plus rien ne serait ignoré, même `logs/debug.log`. »

**[majeur] q079 c (l. 211) : distracteur vrai dans un cas réel.**
- **Preuve** : avec une modification non indexée dans un **autre** fichier, `git revert --no-edit HEAD` réussit (code 0). Il refuse si le fichier modifié est celui du commit, ou si la staging area contient un changement. C'est aussi le choix le plus long (100 signes), avec l'anglicisme « edits ».
- **À écrire** : c « `git revert` modifie le commit fautif sur place, sans en ajouter un autre ». « Faux. Un commit ne change pas. `git revert` ajoute un nouveau commit qui fait l'inverse. »
- La leçon (l. 1015, 1127 et 1243) reprend la documentation (« working tree propre »). On peut l'y garder comme consigne.

**[majeur] q078 a, c (l. 189) : explications fausses pour ce `notes.txt`.**
- **Preuve**, fichier nouveau juste indexé : `git restore notes.txt` ne change rien et le statut reste `A  notes.txt`. `git rm notes.txt` **refuse** : `error: the following file has changes staged in the index`. Il ne supprime rien.
- **À écrire** :
  - a : « Faux. Sans `--staged`, la commande recopie la staging area vers le disque. `notes.txt` reste donc prêt pour le commit. »
  - c : « Faux. `git rm` sert à supprimer un fichier suivi. Ici, Git refuse, car `notes.txt` a des changements indexés. »
  - Énoncé : remplacer `notes.txt` par `accueil.md`, « un fichier déjà suivi qu'il vient de modifier ». Cela évite la copie de l'exemple 2 et le cas d'un dépôt sans commit, où `git restore --staged` répond `fatal: could not resolve 'HEAD'`. Résultats vérifiés aussi avec `accueil.md` : mêmes explications.

**[majeur] q070, q071, q073, q074, q075, q076, q080, q083, q085 : scénarios copiés des leçons.**

Origines : q070 et q071 = mini-exercices pourquoi-git-1 et 2 ; q073 = exemple 2 et mini-exercice config-git-2 (même adresse) ; q074 et q075 = mini-exercices premier-commit-2 et 1 ; q076 = ligne `MM catalogue.md`, expliquée mot pour mot l. 700 ; q080 = exemple 1 de reset ; q083 = exemple 2 de gitignore ; q085 = exemple 2 de tags (mêmes `v1.1-test`, `v0.1.0` et `bbc30d3`).

Remplacements (résultats Git exécutés pour q074, q076, q080, q083 et q085) :
- **q070** : « Le dernier commit de Koffi ne modifie que `tarifs.md`. Aïcha craint de ne plus trouver `index.md` si elle revient à ce commit. A-t-elle raison ? »
  - Juste : « Non, l'instantané contient aussi un lien vers `index.md` ».
  - Faux : « Oui, le commit ne contient que `tarifs.md` » ; « Oui, sauf si `index.md` est ajouté à chaque commit » ; « Non, car Git recopie tous les fichiers à chaque commit ».
- **q071** : « Koffi n'a plus de réseau. Laquelle de ces actions doit attendre ? »
  - Juste : « Envoyer ses commits vers GitHub ».
  - Faux : « Lire les anciens commits avec `git log` » ; « Comparer ses fichiers avec `git diff` » ; « Enregistrer un commit avec `git commit` ».
- **q073** : « Koffi a mis `koffi@perso.tg` en `--global`, et `koffi@coop-kara.org` en `--local` dans `site-karite/`. Il crée un autre dépôt, `site-marche/`. Quelle adresse y aura son premier commit ? »
  - Juste : « `koffi@perso.tg`, la valeur globale ».
  - Faux : « `koffi@coop-kara.org`, la dernière valeur réglée » ; « Aucune : Git demande une adresse pour chaque dépôt » ; « Les deux, l'une après l'autre ».
- **q074** : « Aïcha écrit `2 500` dans `prix.md` et lance `git add prix.md`. Elle écrit `2 800` et relance `git add prix.md`. Elle écrit `3 000`, puis lance `git commit -m "Prix"`. Quel prix est dans le commit ? »
  - Juste : « `2 800` ». Faux : « `2 500` » ; « `3 000` » ; « Aucun, Git refuse le commit ».
- **q075** : « Un dossier contient déjà `README.md` et `prix.py`. Koffi y lance `git init -b main`. Dans quel état sont ces fichiers ? »
  - Juste : « Non suivis, sur le disque seulement ».
  - Faux : « Dans la staging area, prêts pour le commit » ; « Déjà enregistrés dans un premier commit » ; « Suivis, mais marqués comme modifiés ».
- **q076** : montrer ce relevé, dans un bloc `text` :
  ```text
  A  contact.md
   M tarifs.md
  ?? brouillon.txt
  ```
  « Koffi lance `git commit -m "Contact"`. Que contient le commit ? »
  - Juste : « `contact.md` seulement ».
  - Faux : « `contact.md` et `tarifs.md` » ; « `tarifs.md` seulement » ; « Les trois fichiers ».
- **q080** : « Le dernier commit local de Koffi ajoute `tarifs.md` et `logo.svg`. Il veut les remettre hors de la staging area, sans les perdre, pour faire deux commits. Que tape-t-il ? »
  - Juste : « `git reset --mixed HEAD~1` ».
  - Faux : `git reset --soft HEAD~1` (les deux restent prêts) ; `git reset --hard HEAD~1` (les deux sont effacés) ; `git revert --no-edit HEAD` (ajoute un commit qui supprime les deux).
- **q083** : « `.gitignore` contient `*.log`, puis `/rapport.txt`. Le projet contient `app.py`, `rapport.txt`, `docs/rapport.txt` et `docs/sync.log`, tous non suivis. Lesquels Git voit-il encore ? »
  - Juste : « `app.py` et `docs/rapport.txt` ».
  - Faux : « `app.py` seulement » ; « `app.py` et `docs/sync.log` » ; « `app.py`, `docs/rapport.txt` et `docs/sync.log` ».
  - Si la question actuelle est gardée, corriger au moins d (voir plus haut).
- **q085** : « Koffi pose le tag `v1.0.0` sur le commit livré, puis fait trois nouveaux commits. Où est `v1.0.0` ? »
  - Juste : « Toujours sur le commit livré ».
  - Faux : « Sur le dernier commit, comme la branche » ; « Sur les quatre commits à la fois » ; « Nulle part : un nouveau commit l'efface ».

## Mineurs

- **q084 (l. 326) : bonne réponse visible sans savoir.** Elle fait 48 signes contre 16 à 19 pour les autres, et c'est la seule qui contient `-a` et un message. Garder a et c, puis écrire :
  - b : « `git commit -m "v1.0.0 : premiere version stable"` ». « Faux. Cette commande crée un commit, pas un tag. »
  - d : « `git tag v1.0.0 "Premiere version stable"` ». « Faux. Sans `-m`, Git prend ce texte pour un commit et répond `Failed to resolve`. » (exécuté)
- **q081, énoncé** : « `git reset --mixed HEAD~1` (sans option) » se contredit. Écrire : « `git reset HEAD~1` (mode `--mixed`, par défaut) ».
- **q081 c, d** : absurdes (« supprime le dossier `.git/` », « identiques dès que… plus d'un fichier »). Écrire c : « `--hard` crée un commit inverse ; `--mixed` recule la branche ». « Faux. Le commit inverse est le rôle de `git revert`. Les deux modes de `reset` reculent la branche. » Écrire d : « `--mixed` agit sur un fichier ; `--hard` agit sur tout le projet ». « Faux. Avec `HEAD~1`, les deux modes agissent sur tout le projet. »
- **q082 c** (si la question actuelle est gardée) : « ne prend pas de chemin et détruirait les edits » se contredit. Git répond `fatal: Cannot do hard reset with paths.` et ne touche à rien. Écrire : « Faux. Git refuse : `git reset --hard` ne prend pas de nom de fichier. »
- **q077 c** : `git show tarifs.md` ne donne pas d'erreur. Il montre le dernier commit, limité à ce fichier (exécuté). Écrire : « Faux. `git diff` lit aussi les fichiers `.md`. `git show` montre un commit déjà fait, pas ce qui est prêt. »
- **q077, longueur** : b fait 91 signes contre 56 à 71. Écrire : « Disque et staging area sont identiques ; utiliser `git diff --staged` ».
- **q075 d** (si la question actuelle est gardée) : ajouter la vraie réponse de Git. Écrire : « Faux. `git init` attend un dossier. Ici, Git répond `cannot mkdir README.md: File exists`. »
- **q080 d** (si la question actuelle est gardée) : écrire « Faux. Git cherche un fichier nommé `HEAD~1` et répond par une erreur. `git restore` ne déplace pas la branche. » (exécuté : `pathspec 'HEAD~1' did not match any file(s)`)
- **q072 c** : « refuse de valider sans ces deux valeurs » est vrai dans l'énoncé. Mais Git essaie d'abord de deviner l'identité (message exécuté : `unable to auto-detect email address`), et sur certains PC il peut y arriver. Écrire : « Juste. Git inscrit le nom et l'e-mail de l'auteur dans chaque commit. Ici, il ne les trouve pas, donc il s'arrête. »
- **q085 b** (si la question actuelle est gardée) : « en fin de commande » est inexact, car `-m` vient après. Écrire : « Passer l'identifiant du commit après le nom du tag ». Même formule dans la leçon, l. 1679. L'énoncé « oublie un tag » devient « s'aperçoit qu'elle a oublié le tag ».
- **Difficulté** : niveaux 1/2/3 = 4/10/2, soit 12 % de niveau 3 pour environ 20 % visés (guide § 7.1). Passer la nouvelle q082 en niveau 3.

---

# Couverture

- **Chapitre 5** : O3 a 15 questions ; les 5 notions en ont 3 chacune. Difficulté 5/7/3.
- **Chapitre 6** : O4 a 16 questions ; les 8 notions en ont 2 chacune. Difficulté 4/10/2.
- Tous les objectifs et notions des deux chapitres sont couverts. Les banques dépassent 12 questions et deux fois le tirage. Champs `objectif` et `notion` justes partout.
- Place de la bonne réponse : ch. 5 a4 b6 c3 d2 ; ch. 6 a5 b5 c4 d2. Pas de défaut.
- Bonne réponse la plus longue : 5 sur 15 (ch. 5) et 7 sur 16 (ch. 6). Écart net seulement pour q077, q082 et q084.
- Sans défaut propre : q060.

# Nombre de questions vérifiées

**31 sur 31** (15 + 16). Le comportement Git de toutes les questions du chapitre 6 a été exécuté, sauf q071 et q081, vérifiées sur la leçon.

# Non vérifié

- **VS Code n'est pas installé ici** (`code` introuvable) : badges, boutons, extension grisée, formatage et aperçu réel sont vérifiés dans la documentation, pas à l'écran. L'aperçu Markdown est approché par markdown-it 15.2.1 ; je n'ai pas contrôlé la version embarquée par VS Code.
- **`Ctrl+Entrée` dans Quick Open sur Mac** : la page « User interface » donne `⌃Enter`, alors qu'une recherche web (27 décembre 2026) renvoie aux notes de la version 1.44 avec `Cmd+Enter`. À trancher avant d'écrire la touche Mac.
- **Badge `A` dans `Staged Changes`** (q061 d) : absent de la leçon et de la page lue, qui ne citent que `U`, `M` et `D`. Mon remplacement de d le supprime.
- **Windows et WSL** : aucune commande Git rejouée sous ces systèmes, ni avec une autre version que 2.54.0.

À signaler : `exercices/33-trouver-le-commit-fautif/tests/test_exercice.py` est apparu comme modifié pendant ma relecture. Ce n'est pas moi.

Sources (raccourcis VS Code) :
- [User interface](https://code.visualstudio.com/docs/getstarted/userinterface)
- [Notes de la version 1.44](https://code.visualstudio.com/updates/v1_44)
- [Default keyboard shortcuts reference](https://code.visualstudio.com/docs/reference/default-keybindings)
