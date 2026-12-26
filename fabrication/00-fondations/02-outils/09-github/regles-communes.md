# Règles communes du chapitre 9 « GitHub » (0.2)

Décidées par l'intégrateur le 26 décembre 2026. Elles reprennent les règles des chapitres 7 et 8
(`../08-enqueter-avec-git/regles-communes.md`), issues de leurs relectures, et en ajoutent de
nouvelles, propres au travail avec GitHub (18 à 26). Chaque rédacteur les applique dès la première
version.

## Reprises des chapitres 7 et 8

1. **Relevés dans un pseudo-terminal.** Chaque sortie montrée est relevée avec
   `script -q /dev/null <commande>` (macOS), pour avoir l'affichage du terminal d'Awa.
   Couper les couleurs (`git -c color.ui=never …` ou `--no-color`) et le pager
   (`git --no-pager …`), et retirer les `\r` du relevé.
2. **Preuve des relevés gardée.** Copie les transcriptions des relevés montrés dans
   `audits/releves/` de ta leçon.
3. **Un dépôt d'essai neuf par leçon.** Chaque leçon commence par un court bloc qui crée son dépôt
   d'essai depuis le dossier personnel : `cd ~`, un nom propre à la leçon (`kara-<id-de-la-notion>`),
   `git init -b main`, puis les commits nécessaires. Ne suppose pas l'état des dépôts des
   chapitres précédents. Pour les leçons qui partent d'un dépôt GitHub, voir la règle 20.
4. **Identités Git** : Koffi Mensah <koffi@example.com> et Aïcha Diallo <aicha@example.com>.
   Dis sous un exemple que le nom, l'adresse, la date et les identifiants seront ceux d'Awa.
5. **Vocabulaire** : « non enregistré(e)s dans un commit », jamais « non enregistré » seul ;
   jamais « commiter » ni « commité ». « **branche** (*branch*) » est en catégorie B,
   « **HEAD** » en A. Vérifie chaque terme en gras dans `docs/glossaire.md`. Propose les termes
   absents dans « Glossaire proposé ». `fork`, `issue`, `pull request` et `push` y sont déjà.
6. **Version de Git et langue** : pas de long avertissement dans la leçon. Le cadre du chapitre
   dira une fois que la formation installe Ubuntu 26.04 (Git 2.53), que les relevés sont faits
   avec Git 2.54, que les lignes `hint:` peuvent manquer ou changer, et que les messages de Git
   sont en français si Ubuntu est réglé en français.
7. **Accents** dans la prose et dans les messages de commit.
8. **Perte de travail** : ne dis pas « perdu pour toujours » quand Git peut encore le retrouver.
9. **Longueur** : 1 200 à 2 000 mots de prose.
10. **Journal** : parties Recherche, Plan, Rédaction, table des affirmations, « Glossaire
    proposé » ; plus tard « Corrections (relecture 1) — <date> », avec chaque correction refusée
    et sa preuve. Copie la version d'avant dans `brouillons/v1.mdx` avant toute correction.
11. **Dossier d'essai déjà présent** : ne propose jamais de le supprimer (`rm -r`). Dis de choisir
    un autre nom (`kara-<notion>-2`).
12. **Commande qui efface ou écrase** : dis ce qui est effacé, et fais lancer `git status` avant.
13. **Chemins** : aucun chemin réel de la machine de relevé (`/Users/…`, `/private/tmp/…`) dans
    les fichiers gardés ; remplace-les par `/home/awa/…`.
15. **Hash courts dans la prose** : 7 caractères ; l'empreinte complète seulement dans un bloc.
17. **Documentation de la bonne version.** La page `git-scm.com/docs/<commande>` décrit la
    **dernière** version de Git (2.98 en décembre 2026), pas Git 2.53 d'Awa. Pour tout
    comportement ou affichage précis, lis la page versionnée `git-scm.com/docs/<commande>/2.53.0`
    (ou la plus proche qui existe) et cite-la. Si les deux pages diffèrent, la leçon suit 2.53 et
    le dit au journal.

## Propres au chapitre 9

18. **Docs de GitHub : la version anglaise.** Les pages en français de `docs.github.com/fr/…`
    préviennent qu'elles « peuvent être traduites automatiquement ou par intelligence
    artificielle » : elles sont interdites comme source (`consignes/commun.md`, règle 3).
    Lis et cite `docs.github.com/en/…` (licence CC BY 4.0, à vérifier sur la page ou dans le
    dépôt `github/docs`). Tu peux donner la page française à Awa comme lecture facultative, sans
    la citer. Pro Git, chapitre 6 « GitHub », est permis (CC BY-NC-SA 3.0 : paraphrase, jamais
    de copie du texte ni des images).
19. **Aucune action réelle sur GitHub.** Tu ne crées aucun compte, tu ne te connectes à rien, tu
    ne pousses rien sur `github.com`, tu n'utilises ni `gh` ni l'API de GitHub, et tu n'ouvres
    aucune connexion `ssh` vers `github.com`. Tu ne lis ni ne modifies `~/.ssh`, `~/.gitconfig`
    ou les identifiants de la machine. Seule la lecture de pages avec `lire_page.py` touche le
    réseau.
20. **Relevés avec un « GitHub » local.** Pour `push`, `pull`, `fetch`, `clone`, les branches
    distantes et les forks, crée dans ton dossier temporaire des dépôts nus
    (`git init --bare`) qui jouent le rôle des dépôts GitHub. Dis-le au journal. Dans la leçon,
    les URL sont celles de GitHub (`git@github.com:koffi-kara-exemple/site-karite.git`) :
    - ce que Git affiche lui-même (`Enumerating objects…`, `* [new branch]`, `ahead 1`,
      `Your branch is up to date with 'origin/main'`) vient de ton relevé ; remplace seulement
      le chemin local par l'URL GitHub et dis-le au journal ;
    - les lignes que **GitHub** ajoute (lignes `remote:` comme le lien « Create a pull
      request ») ne peuvent pas être relevées : montre-les seulement si une page de la doc de
      GitHub les donne, avec sa citation ; sinon, ne les montre pas et dis en une phrase que
      GitHub peut ajouter des lignes `remote:`.
21. **L'interface de GitHub.** Elle change souvent, et elle est en anglais. Décris-la d'après la
    doc de GitHub, avec les noms de boutons et d'onglets en anglais, comme Awa les verra, écrits
    **entre « » et sans gras** (« New repository », « Fork », « Compare & pull request »,
    « Files changed »…) : le gras est réservé aux termes du glossaire (`consignes/redaction.md`,
    défaut 17 ; corrigé le 26 décembre 2026 après la leçon 9.1). Date l'interface
    une fois par leçon : « (interface décrite d'après la documentation de GitHub, décembre
    2026) ». Pas de capture d'écran ; un schéma SVG reste permis.
22. **Comptes fictifs.** Utilise ces noms, vérifiés libres sur GitHub le 26 décembre 2026 (ils
    restent fictifs) :
    - Koffi : `koffi-kara-exemple` ; Aïcha : `aicha-kara-exemple` ;
    - l'organisation de la coopérative : `cooperative-kara-exemple` ;
    - le dépôt du site : `site-karite` (d'origine sous `koffi-kara-exemple`, forké par Aïcha) ;
    - pour Awa : `ton-pseudo` dans les commandes qu'elle tape, en le disant.
    Jamais un vrai compte, jamais le dépôt d'une vraie personne. Seule exception : le dépôt de
    la formation, `https://github.com/DelRoos/ai-engineering`, qu'Awa a cloné au module 0.0.
23. **Clés SSH.** Pour un relevé de `ssh-keygen`, génère la clé dans ton dossier temporaire avec
    `-f <dossier>/id_ecdsa` (jamais dans `~/.ssh`). Type de clé : celui de la doc de GitHub, `ecdsa -b 384` le 26 décembre 2026 (corrigé après la leçon 9.2 ; ed25519 reste accepté). Nom de fichier : `~/.ssh/id_ecdsa` et `id_ecdsa.pub`. Ne montre **jamais** une clé privée,
    même d'essai, ni dans la leçon ni dans `audits/releves/`. La clé publique et l'empreinte
    d'une clé d'essai peuvent être montrées. Les empreintes des clés de `github.com` viennent de la
    page de la doc de GitHub qui les publie, citée mot pour mot. Dans la leçon, Awa travaille
    dans Ubuntu (WSL) : sa clé est dans `~/.ssh` d'Ubuntu, pas dans Windows.
24. **Sécurité et coût.** Un compte GitHub gratuit suffit : aucune carte bancaire, aucun
    abonnement. Pour la 2FA, propose une voie gratuite (application d'authentification ou
    GitHub Mobile) et les codes de récupération, d'après la doc de GitHub. Jamais un secret,
    un mot de passe ou un jeton dans un dépôt (rappel de `.gitignore`, chapitre 6). Pas de
    `git push --force` dans les exemples ; si la leçon en parle, une phrase de prudence suffit.
25. **Déjà enseigné, à ne pas refaire.** Au module 0.0, Awa a cloné le dépôt de la formation en
    HTTPS (`git clone`), l'a mis à jour avec `git pull`, et a lu GitHub Discussions sans compte.
    Au chapitre 4 de 0.2 (`ssh-distant`), elle a vu `ssh`, l'empreinte du serveur,
    `~/.ssh/known_hosts` et `~/.ssh/config`. Au chapitre 7, `merge`, les conflits, `rebase`,
    les branches de fonctionnalité et les messages de commit. Rappelle-les en une phrase, avec le
    renvoi, et n'y reviens pas.
26. **Entraide.** GitHub Discussions et les issues sont présentés comme facultatifs. Jamais
    d'aide humaine obligatoire (AGENTS.md § 6). Dans les exemples de revue et d'issues, le ton
    reste poli et précis : on commente le code, pas la personne.

## Périmètres des leçons (à ne pas empiéter)

| Leçon | Contient | Ne contient pas (renvoie en une phrase) |
| --- | --- | --- |
| 9.1 `compte-github` | Pourquoi un compte (publier, collaborer, portfolio) ; créer un compte gratuit (adresse e-mail vérifiée, choix d'un nom d'utilisateur sobre, visible de tous) ; plan gratuit ; activer la 2FA (application TOTP ou GitHub Mobile, codes de récupération, si la doc l'exige pour qui contribue, le dire avec la date) ; garder son adresse privée (adresse `noreply` de GitHub) et la régler dans `git config user.email` ; profil public | clé SSH (9.2), création d'un dépôt (9.3) |
| 9.2 `cle-ssh` | Pourquoi une clé (pas de mot de passe envoyé à chaque push ; GitHub refuse le mot de passe du compte pour Git en HTTPS, si la doc le dit) ; `ssh-keygen` avec le type donné par la doc de GitHub (`-t ecdsa -b 384`), phrase secrète, `~/.ssh/id_ecdsa` et `.pub` ; `ssh-agent` et `ssh-add` sous Ubuntu ; ajouter la clé publique sur GitHub (Settings > SSH and GPG keys) ; tester avec `ssh -T git@github.com` et vérifier l'empreinte publiée par GitHub ; la clé privée ne quitte jamais le PC | bases de `ssh` et `known_hosts` (chapitre 4) ; remotes (9.3) |
| 9.3 `github` | Créer un dépôt vide sur GitHub (« New repository », sans README) ; `git remote add origin`, `git remote -v` ; `git push -u origin main` ; ce qu'est un **remote** ; `git push` et `git pull` au quotidien ; `git clone` d'un dépôt en SSH ; inviter une collaboratrice (Settings > Collaborators), ajouté le 26 décembre 2026 après relecture ; push refusé quand le dépôt distant a des commits que tu n'as pas : `git pull` d'abord ; ne jamais pousser un secret | `clone` et `pull` du module 0.0 : rappel seulement ; branches distantes et `fetch` détaillés (9.4) |
| 9.4 `branches-distantes` | Les branches de suivi (`origin/main`) ; `git fetch` (récupère sans fusionner) et `git pull` = `fetch` + fusion ; `git branch -r` et `-a` ; `git status` « ahead / behind » ; pousser une nouvelle branche avec `git push -u origin <branche>` (branche amont) ; récupérer la branche d'un collègue (`git switch <branche>` qui la crée depuis `origin/<branche>`) ; supprimer une branche distante (`git push origin --delete`) et `git fetch --prune` | fork, PR (9.5) |
| 9.5 `fork-pr` | Fork : copie d'un dépôt dans ton compte ; cloner ton fork ; créer une branche, faire un commit, pousser vers ton fork ; ouvrir une **pull request** (base et compare, titre, description) ; PR depuis une branche du même dépôt ou depuis un fork ; brouillon de PR (*draft*) en une phrase ; les vérifications automatiques en une phrase (renvoi au chapitre 10) | revue et fusion de la PR (9.6), `upstream` (9.7) |
| 9.6 `revue-pr` | Onglet « Files changed » ; commenter une ligne ; suggestion de changement ; envoyer une revue (« Comment », « Approve », « Request changes ») ; répondre à une revue en poussant de nouveaux commits sur la même branche ; fusionner la PR (les trois façons : merge commit, squash, rebase) et supprimer la branche ; relire avec bienveillance | ouvrir la PR (9.5), mettre son fork à jour (9.7) |
| 9.7 `upstream` | Pourquoi un fork prend du retard ; `git remote add upstream <url>` ; `git fetch upstream` ; `git switch main` puis `git merge upstream/main` ; pousser vers ton fork (`origin`) ; le bouton « Sync fork » de GitHub ; ne travaille pas sur `main` de ton fork (branche par PR) | conflits (chapitre 7), PR (9.5) |
| 9.8 `issues` | À quoi sert une issue (bug, idée, tâche) ; chercher si elle existe déjà ; écrire un bon rapport (ce que tu as fait, attendu, obtenu, version, étapes pour reproduire) ; titre clair ; Markdown dans une issue (chapitre 5) ; labels, assignation, mention `@` en une phrase ; relier une PR à une issue avec un mot-clé (`Fixes #12`) qui la ferme à la fusion ; issues et Discussions de la formation : facultatives | revue de PR (9.6) |
