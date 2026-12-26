# Journal du chapitre 9 « GitHub » (module 0.2)

## Chapitre — 2026-12-26

- 8 leçons, écrites en parallèle par 8 rédacteurs (`redacteur-lecon`) : `compte-github`, `cle-ssh`,
  `github`, `branches-distantes`, `fork-pr`, `revue-pr`, `upstream`, `issues`. Objectif O6.
- Règles communes : `regles-communes.md`. Elles reprennent celles des chapitres 7 et 8, dont la
  règle 17 (docs versionnées de Git), et en ajoutent de nouvelles, numérotées 18 à 26 :
  - docs de GitHub en anglais seulement, car les pages françaises sont traduites automatiquement ;
  - aucune action réelle sur GitHub ;
  - relevés faits avec des dépôts nus locaux ;
  - interface décrite d'après la doc, et datée ;
  - comptes fictifs ;
  - clés SSH d'essai ;
  - coût zéro.
- Comptes fictifs : `koffi-kara-exemple`, `aicha-kara-exemple`, `cooperative-kara-exemple`,
  `awa-exemple` et `ton-pseudo`. L'API publique de GitHub répondait 404 pour chacun le
  26 décembre 2026 (requête sans authentification, avec ces seuls noms).
- Consignes des exercices ex35 à ex39 : `consignes-exercices.md`. C'est une première version, à
  ajuster après les leçons.
- Lancement : le premier essai a échoué, parce que le contrôle automatique des actions n'a pas
  répondu. Le deuxième a réussi.

## Décisions de cohérence pendant la rédaction — 2026-12-26

Toutes viennent du rapport du rédacteur de 9.3 `github`.

- **`git pull` sur des historiques divergents.** Sans réglage, Git s'arrête. La doc 2.53 le
  confirme : `--ff-only` est le comportement par défaut. La leçon 9.3 fait taper
  `git pull --no-rebase` et propose `git config --global pull.rebase false`. Les rédacteurs de
  9.4, 9.5, 9.6 et 9.7 ont été prévenus, par message, de reprendre ce choix avec un renvoi à 9.3.
- **Inviter une collaboratrice** (Settings > Collaborators > Add people) : 9.3 l'explique, et
  les autres leçons y renvoient.
- **Faux `ssh` pour les relevés.** `GIT_SSH_COMMAND` pointe vers un script qui lance
  `git-upload-pack` ou `git-receive-pack` dans le dépôt nu local. Git affiche ainsi
  lui-même l'URL GitHub, sans aucune connexion. Cette technique a été proposée aux autres
  rédacteurs.
- **Point pour le mainteneur.** Selon la fiche, la vérification des secrets par `check.py` est
  « vue dans la notion `github` ». Or `check.py` ne cherche que dans les exercices de la
  formation. La leçon s'appuie donc sur `.gitignore` (chapitre 6), sur la révocation d'un
  secret poussé (doc de GitHub) et sur un renvoi au chapitre 10. Il reste à décider s'il faut
  corriger la phrase de la fiche.
- **Type de clé SSH (9.2).** La règle 23 et le périmètre de 9.2 prévoyaient ed25519, et ce choix
  venait de mémoire, sans source. La page anglaise de GitHub « Generating a new SSH key… »,
  lue le 26 décembre 2026, donne `ssh-keygen -t ecdsa -b 384`, avec un repli sur
  `-t rsa -b 4096`. Le source Markdown de `github/docs` dit la même chose. Le rédacteur a suivi la
  source, et ce choix est accepté. La règle 23 et le périmètre sont corrigés : la clé est
  `~/.ssh/id_ecdsa`.
- **Libellés de l'interface (règle 21).** Les exemples de la règle mettaient les boutons en gras,
  ce qui contredit `consignes/redaction.md` (défaut 17 : chaque terme en gras est au glossaire).
  9.1 a suivi la consigne, en écrivant les libellés entre « » sans gras ; 6 leçons ont suivi
  l'exemple. Décision : les libellés s'écrivent en anglais entre « » et sans gras. La règle est
  corrigée. Le rédacteur de 9.5 a été prévenu ; pour 9.2, 9.3, 9.4, 9.6, 9.7 et 9.8, le changement
  sera ajouté aux corrections après relecture.
- **2FA.** La fiche prévoit « authentification à deux facteurs (2FA) (A) », mais le glossaire a
  déjà « double authentification (la) », B, depuis le module 0.0. 9.1 suit le glossaire. La fiche
  est à aligner, sur décision du mainteneur.

## Relectures expert

| Leçon | Bloquants | Importants | Mineurs | Rapport |
| --- | --- | --- | --- | --- |
| 9.8 `issues` | 0 | 4 | 15 | `issues/audits/relecture-1-expert.md` ; corrections renvoyées au rédacteur avec la règle 21 corrigée |
| 9.4 `branches-distantes` | 0 | 3 | 9 | `branches-distantes/audits/relecture-1-expert.md` ; majeur : vérification sans `fetch` avant `push --delete` ; corrections renvoyées au rédacteur |
| 9.7 `upstream` | 0 | 2 | 14 | `upstream/audits/relecture-1-expert.md` ; `git pull --ff-only` après « Sync fork » (décision de l'intégrateur) ; corrections renvoyées |
| 9.3 `github` | 0 | 4 | 15 | `github/audits/relecture-1-expert.md` ; relevés rejoués sans écart ; l'invitation d'une collaboratrice entre dans le périmètre de 9.3 ; la ligne 184 de la fiche (`check.py` contre les secrets) est à corriger par le mainteneur ; corrections renvoyées |
| 9.2 `cle-ssh` | 0 | 2 | 18 | `cle-ssh/audits/relecture-1-expert.md` ; sécurité vérifiée (aucune clé privée, empreintes exactes) ; « clé SSH » passe en B (fiche à aligner par le mainteneur) ; corrections renvoyées |
| 9.6 `revue-pr` | 0 | 7 | 16 | `revue-pr/audits/relecture-1-expert.md` ; « Submit review » manquant, « Commit suggestion » incomplet, messages alignés sur 9.5 (impératif) ; corrections renvoyées |
| 9.1 `compte-github` | 0 | 5 | 18 | `compte-github/audits/relecture-1-expert.md` ; `TODO` KeePassXC levé (taille de l'installeur relevée sur la page des versions) ; exemple 2 réduit (règle 25) ; corrections renvoyées |
| 9.5 `fork-pr` | 0 | 6 | 12 | `fork-pr/audits/relecture-1-expert.md` ; relevés rejoués sans écart ; dépôt de Koffi à dire public ; doute sur les libellés des menus mis dans la leçon ; corrections renvoyées |

## Corrections après relecture expert (vérifiées par l'intégrateur)

- 9.8 `issues` corrigée : 19 corrections appliquées, aucune refusée ; 1 982 mots ; `contenu.py` 0/0 et `sources.py` 0 bloquant, revérifiés par l'intégrateur.
- 9.4 `branches-distantes` corrigée : 12 corrections appliquées, relevé refait (nouveaux hash), aucune refusée ; 1 996 mots ; contrôles revérifiés par l'intégrateur à 0 bloquant.
- 9.3 `github` corrigée : 19 corrections appliquées, aucune refusée ; 1 992 mots ; contrôles revérifiés par l'intégrateur à 0 bloquant.
- 9.7 `upstream` corrigée : 15 corrections appliquées, 1 suggestion facultative refusée (manque de place), relevé refait ; 1 991 mots ; contrôles revérifiés par l'intégrateur à 0 bloquant.
- **Hors périmètre, signalé par l'expert de 9.1.** Ligne 777 de
  `00-fondations/00-preparer-son-pc/cours/05-sauvegarder-et-verifier.mdx` : « Depuis mars 2023,
  GitHub impose aux contributeurs d'activer la double authentification (2FA) ». La source dit :
  « As of March 2023, GitHub required all users who contribute code on GitHub.com to enable… 2FA ».
  Elle précise aussi que seuls les comptes qui ont reçu une notification y sont tenus.
  L'intégrateur juge la phrase fidèle pour l'essentiel. Il ne la modifie pas, car le module 0.0
  attend la validation du mainteneur, et la signale.
- 9.2 `cle-ssh` corrigée : les 20 corrections et les 5 décisions sont appliquées, aucune n'est
  refusée. Un renvoi a été déplacé, avec sa preuve. Le relevé a été refait avec l'adresse
  noreply. La leçon fait 1 971 mots. Les contrôles ont été relancés : 0 bloquant. L'intégrateur a
  vérifié qu'aucune clé privée n'est gardée : la seule trace est la ligne d'en-tête, dans le relevé.
- **À traiter au cadre et pendant la relecture d'Awa** (signalé par l'expert de 9.5). En 9.7,
  les horaires et le savon arrivent après le fork, alors qu'ils existent déjà en 9.3. C'est un
  défaut de continuité du récit entre les leçons.
- **Fiche, à décider par le mainteneur.** Le vocabulaire range « GitHub Actions, CI » sous
  `fork-pr`, mais le périmètre de 9.5 renvoie ces deux termes au chapitre 10.
- 9.6 `revue-pr` corrigée : les 23 corrections et les décisions de l'intégrateur sont appliquées,
  aucune n'est refusée, et les relevés ont été refaits, alignés sur 9.3 et 9.5. Pour tenir la
  longueur, deux passages ont été retirés : la Note « Pour t'entraîner seule » et l'erreur 2, dont
  le message reste dans le corps de la leçon. L'intégrateur accepte ces retraits. La leçon fait
  1 985 mots, et les contrôles ont été revérifiés : 0 bloquant.
- 9.5 `fork-pr` corrigée : les 18 corrections et les décisions sont appliquées, aucune n'est
  refusée. La leçon fait 1 978 mots. Les contrôles ont été revérifiés : 0 bloquant.
- 9.1 `compte-github` corrigée : les 5 majeurs et 16 mineurs sur 18 sont appliqués. Les deux
  mineurs facultatifs restants sont laissés faute de place, avec leur raison au journal de la
  leçon. Le `TODO` sur KeePassXC est levé. La leçon fait 1 989 mots, et les contrôles ont été
  revérifiés : 0 bloquant.

## Glossaire après les relectures expert — 2026-12-26

L'intégrateur a ajouté 14 termes dans la section « Outils du développeur » de `docs/glossaire.md`,
dans l'ordre alphabétique : adresse noreply, branche amont, branche de suivi à distance, clé SSH (B),
codes de récupération, draft pull request, fetch, mot-clé de fermeture, passphrase, personal
access token, remote, squash, TOTP, upstream. Trois définitions sont revues : `fork`,
`pull request`, et `label`, qui reçoit un second sens pour GitHub. `tableau_faits.py` ne trouve
plus aucun terme hors glossaire dans les 8 leçons.

Point ouvert pour le mainteneur : le style des messages de commit. La leçon 7.7 enseigne un
titre à l'impératif. Les chapitres 6, 8 et la plupart des leçons du chapitre 9 utilisent des
groupes nominaux (« Horaires du marché »), et 9.5 et 9.6 l'impératif (« Ajoute la page des
points de vente »). Faut-il harmoniser ? Il faudrait alors refaire les relevés.

## Cadre et assemblage — 2026-12-26

Intégrateur : Claude Code (sous-agent). Consigne suivie : `outils/production/consignes/chapitre.md`.
Modèle de forme : `../08-enqueter-avec-git/cadre.mdx`. Règles : `regles-communes.md` (6, 18 à 26),
et les décisions de cohérence ci-dessus (`git pull --no-rebase`, `pull.rebase false`, `--ff-only`
en 9.7, clé `ecdsa`, libellés entre « » sans gras). Seuls faits permis : les 8 leçons et leurs
`sources.yaml`. Aucune leçon, ni la fiche, ni le glossaire n'ont été modifiés.

### Ce que contient `cadre.mdx`

- Front matter : id "0.2", chapitre 9, titre « GitHub », objectifs [O6], prérequis ["0.1"],
  brouillon, version 1, 2026-12-26 (champs alignés sur le cadre du chapitre 8).
- Objectifs : O6, libellé de la fiche, puis ce que le chapitre en couvre. GitHub Actions est
  renvoyé au chapitre 10.
- Prérequis : compte GitHub gratuit, sans rien à payer ni moyen de paiement ni abonnement (9.1,
  règle 24) ; application TOTP ou KeePassXC (9.1) ; chapitres 4 à 8 et module 0.0 (règle 25).
- Pourquoi (249 mots, mesure `contenu.nb_mots`) : fichiers échangés par message (9.3), règle de
  la présidente (9.5), présidente et clients lecteurs du site (9.6), total faux oublié (9.8), puis
  la liste des 8 leçons.
- Une `<Note>` avant `{/* NOTIONS */}` (règle 6) : Git 2.54 pour les relevés, Ubuntu 26.04 avec
  Git 2.53, lignes `hint:`, messages en français, hash, dates et numéros différents ; interface
  en anglais d'après la doc de décembre 2026 (règle 21) ; relevés faits avec des dépôts locaux,
  lignes `remote:` possibles (règle 20) ; comptes fictifs et `ton-pseudo` (règle 22) ; un dépôt
  d'essai par leçon qui fait taper des commandes (règle 3 ; 9.2 n'en crée pas, 9.5 à 9.7 se
  lisent sans taper).
- 5 erreurs fréquentes, chacune avec « À relire » ; un résumé de 10 points (`contenu.py` alerte
  au-delà de 10) ; le seul `<Vocabulaire>` du chapitre (22 termes) ; 2 sources.

### D'où viennent les erreurs citées

| Erreur du cadre | Leçons d'origine | Message | Renvoi |
| --- | --- | --- | --- |
| `! [rejected] main -> main (fetch first)` | 9.3 (exemple 3), 9.6 (erreur « fetch first ») | relevé du 26 décembre 2026 (9.3) ; `fatal: Need to specify…` relevé en 9.3 et 9.6 | aucun |
| `Permission denied (publickey).` | 9.2 (erreurs 1 et 2), 9.3 (exemple 1) | texte de 9.2 ; `Could not open a connection…` relevé en 9.2 | `gh-permission-denied` (définition de 9.2) |
| « up to date », mais il manque des commits | 9.4 (la photo, erreur « invalid reference »), 9.7 (erreur 1) | `fatal: invalid reference: page-recettes`, relevé en 9.4 | aucun |
| `fatal: Not possible to fast-forward, aborting.` | 9.7 (erreur 2), 9.5 (erreur « commit de trop ») | relevé du 26 décembre 2026 (9.7) | aucun |
| Un secret est parti sur GitHub | 9.3 (Attention), 9.2 (Attention), 9.1 (mini-exercice 1) | symptôme seulement | `gh-donnees-sensibles` (définition de 9.3) |

Aucune sortie nouvelle : chaque message est recopié d'une leçon, et les corrections ne
reprennent que des commandes montrées dans les leçons. Les 2 notes du cadre ont le texte exact
de leur définition dans les leçons.

### Vocabulaire

22 termes en gras dans les leçons, recopiés de `docs/glossaire.md` (« Se dit aussi »,
définition, prononciation), par ordre alphabétique : adresse noreply, branche amont, branche de
suivi à distance, clé SSH, code review, codes de récupération, double authentification, draft
pull request, fetch, fork, git pull, issue, label, mot-clé de fermeture, passphrase, personal
access token, pull request, push, remote, squash, TOTP, upstream. Termes B sous leur forme
française (branche amont, branche de suivi à distance, clé SSH, codes de récupération, double
authentification, mot-clé de fermeture), termes A en anglais. Pour `label`, seul le sens 2
(GitHub) du glossaire est repris, mot pour mot sans le « 2. » ; le sens 1 (machine learning) ne
sert pas ici. Aucun terme absent du glossaire.

### Assemblage et contrôles

- `~/.venvs/ai-engineer/bin/python fabrication/scripts/assembler.py 0.2 9` :
  `00-fondations/02-outils/cours/09-github.mdx`, 8 schémas copiés dans
  `00-fondations/02-outils/assets/`. Rapport d'assemblage sans constat : aucune alerte
  `source-deux-definitions`.
- Même page citée sous deux identifiants (pas d'alerte, mais deux notes pour une page) :
  `gh-depots-distants` (9.2) et `gh-about-remotes` (9.3) ; `gh-permission-denied` (9.2) et
  `gh-permission-refusee` (9.3) ; `gh-pushing` (9.3) et `github-pousser` (9.4) ; `gh-ref-forks`
  (9.5) et `gh-forks` (9.7) ; `gh-fork-a-repo` (9.5) et `gh-fork-repo` (9.7). À harmoniser dans les
  leçons si le mainteneur le souhaite.
- `outils/contenu.py … --executer` : premier passage 1 bloquant (`interdit` : le mot « carte
  bancaire » dans les prérequis, même pour dire qu'elle n'est pas demandée) et 1 alerte
  (3 phrases de plus de 20 mots, toutes dans le cadre). Corrigé dans le cadre : « Rien à payer,
  aucun moyen de paiement à enregistrer, aucun abonnement » (formule de 9.1), lignes « À relire »
  et un point du résumé raccourcis. Passage final : **0 bloquant, 0 alerte**.
- Un seul `<Vocabulaire>` dans le chapitre assemblé.
- Longueur : 17 757 mots de prose (hors code, front matter, notes de bas de page, balises,
  commentaires et textes alternatifs ; mesure `contenu.nb_mots` sur `contenu.sans_code`). C'est
  au-dessus des 16 000 du guide : 8 leçons proches de 2 000 mots chacune.
- `visuel.py` non lancé (fait par l'intégrateur).

### Incohérences vues entre les leçons (pour la relecture d'Awa et le mainteneur)

- **Page contact** : en 9.3, Aïcha a déjà poussé « Page contact » (`contact.md`) ; en 9.4
  (mini-exercice 2), Koffi crée `page-contact` ; en 9.7, Aïcha « veut maintenant écrire la page
  contact ».
- **Horaires et savon** : en 9.3, Aïcha pousse les horaires et Koffi le savon ; en 9.7, les deux
  commits sont de Koffi, faits après le fork (déjà signalé par l'expert de 9.5). En 9.6, Koffi
  refait « Ajoute le savon au catalogue » pendant la relecture.
- **Page de l'équipe** : `equipe.md` apparaît en 9.3 (mini-exercice 2, dépôt d'Awa), en 9.5
  (mini-exercice 2, proposée par Aïcha) et en 9.7 (erreur 1, poussée par Koffi).
- **Horaires du marché** : 7 h à 13 h (9.3, 9.4, 9.5), 6 h après la relecture (9.6), « jusqu'à
  14 h » (9.7, erreur 2).
- **Prix du savon** : 800 FCFA en 9.3, alors que le chapitre 8 donne 900 FCFA comme bon prix.
- **Messages de commit** : groupes nominaux (« Ajout du savon au catalogue », 9.3 et 9.7) et
  impératif (« Ajoute le savon au catalogue », 9.6) pour le même changement (point déjà ouvert
  ci-dessus).
- **Dépôt de 9.8** : l'issue est ouverte dans `koffi-kara-exemple/site-karite`, mais le dépôt
  d'essai `kara-issues` n'a pas de remote ; la leçon le dit, sans contradiction de commande.

### Doutes

- Le Pourquoi fait 249 mots, à la limite des 250 : toute phrase ajoutée devra en retirer une.
- La Note dit « un dépôt d'essai par leçon qui fait taper des commandes » plutôt que « chaque
  leçon » : 9.2 n'a pas de dépôt, et 9.5 à 9.7 suivent Aïcha en lecture seule.
- L'erreur « Un secret est parti sur GitHub » n'a pas de message exact : c'est un symptôme lu
  dans `git log --stat`, comme deux erreurs du cadre du chapitre 8.

## Contrôles de l'intégrateur après l'assemblage — 2026-12-26

- `contenu.py 00-fondations/02-outils/cours/09-github.mdx --executer` : 0 bloquant, 0 alerte. Le
  chapitre a un seul `<Vocabulaire>` et 20 encadrés `<Erreur>` (ceux des leçons et 5 dans le cadre).
- Longueur : 17 757 mots de prose, au-dessus de la limite de 16 000. Le chapitre 9 rejoint donc les
  chapitres 3, 6 et 7, dont la longueur reste à trancher par le mainteneur.
- `visuel.py 0.2 --chapitre 9` : 1 bloquant au premier passage, une empreinte SSH dans une phrase
  de 9.2. Après correction et nouvel assemblage : 0 bloquant, 0 alerte.
- Incohérences de récit relevées par l'agent du cadre : page contact, horaires et savon, `equipe.md`,
  heures du marché, prix du savon. Chaque leçon recrée son propre dépôt d'essai, et la `<Note>` du
  cadre le dit. Ces incohérences sont confiées à la relecture d'Awa, qui dira si elles la gênent.
- Une même page de GitHub est citée sous deux identifiants dans des leçons différentes, pour 5 pages.
  Le contrôle ne le signale pas et rien n'est faux. C'est une harmonisation à faire plus tard,
  sans urgence.

## Relecture élève du chapitre (étape 7) — 2026-12-26

Rapport : `relecture-eleve-chapitre-9.md`. Il compte 0 bloquant, 10 gênants et 10 mineurs. Awa a
réussi 14 mini-exercices sur 16 ; `compte-github-1` n'est réussi qu'en partie, et `github-2` ne
peut pas se faire pendant la relecture, car il demande un vrai compte. Elle n'a fait aucun geste
sur github.com.

- Corrections envoyées aux rédacteurs : 9.1 (gênants 1 à 6, mineurs 12 et 13), 9.2 (mineur 14 et
  gênant 5), 9.3 (gênants 1 et 7, mineur 15), 9.5 (mineurs 16 et 17), 9.6 (gênants 8 à 10,
  mineurs 11 et 18), 9.7 (mineurs 11 et 19), 9.8 (mineur 18).
- Cadre, corrigé par l'intégrateur. Les lignes « À relire » donnent maintenant le titre de chaque
  leçon (mineur 20). La `<Note>` dit aussi que l'histoire de Koffi et Aïcha repart à chaque leçon
  (mineur 11). L'ancienne version est gardée dans `brouillons/cadre-v1.mdx`.

## QCM chapitre 9 — 2026-12-26

Rédacteur : Claude Code (sous-agent). Consigne suivie : `outils/production/consignes/qcm.md`, `docs/guide-pedagogique.md` § 7, `regles-communes.md` (règles 21 à 24) et les défauts du QCM du chapitre 8 (`08-enqueter-avec-git/journal.md`, « QCM chapitre 8 — corrections après relecture expert »). Matière : les 8 `lecon.mdx` du chapitre, lues en entier, leurs relevés dans `audits/releves/`, et la décision « `git pull` sur des historiques divergents » de ce journal.

Fichier : `00-fondations/02-outils/qcm/09-github.yaml` (module "0.2", chapitre 9, tirage 5, seuil 0.8, brouillon, 2026-12-26).

- **Questions** : 20, de `0.2-q124` à `0.2-q143`, sans trou, toutes `unique`, 4 choix, objectif O6.
- **Par notion** : compte-github 2, cle-ssh 3, github 3, branches-distantes 3, fork-pr 2, revue-pr 3, upstream 2, issues 2.
- **Difficulté** : niveau 1 : 6 ; niveau 2 : 10 ; niveau 3 : 4.
- **Position de la bonne réponse** : a 5, b 5, c 5, d 5 (a : q125, q130, q134, q138, q141 ; b : q127, q128, q133, q136, q142 ; c : q124, q129, q135, q139, q143 ; d : q126, q131, q132, q137, q140).
- **Longueur** : la bonne réponse n'est le choix le plus long (ni à égalité) dans aucune question (0/20, compté par script).
- **Phrases** : 20 mots au plus dans les énoncés, les choix et les explications (compté par script, code en ligne compté pour un mot). Chaque explication commence par « Juste. » ou « Faux. ». Aucune occurrence de « commiter ».
- **Interdits du chapitre respectés** : aucune clé privée ; clé ECDSA `id_ecdsa` (règle 23) ; aucun `--force` ; aucune question qui suppose une action réelle sur github.com ; libellés de GitHub en anglais, entre « », sans gras, tous repris des leçons ; comptes fictifs de la règle 22 seulement (les autres personnages n'ont pas de nom de compte) ; `git pull` divergent : Git s'arrête, la leçon fait taper `git pull --no-rebase` (q129).

### Preuve de chaque question

| Question | Notion | Fait ou relevé qui la prouve |
| --- | --- | --- |
| q124 | compte-github | Leçon 9.1, étape 5 : « Seuls tes futurs commits prendront cette adresse : les anciens gardent la leur » ; `%ae` (exemple 1). |
| q125 | compte-github | Leçon 9.1, étape 3 : « Generate new recovery codes » : « les anciens ne valent plus rien » ; codes « chacun à usage unique » ; étape 2 : la 2FA « ajoute un second verrou ». |
| q126 | cle-ssh | Leçon 9.2 : « Un voleur du fichier devrait encore deviner ta passphrase » ; `<Attention>` : « Si elle a fuité, ou si ton PC est volé, supprime la clé de ta liste sur GitHub. Crée-en ensuite une nouvelle » ; « C'est donc ta clé qui dit à GitHub qui tu es ». |
| q127 | cle-ssh | Leçon 9.2, tableau de `ssh-add -l` : `The agent has no identities.` = « Un agent tourne, mais il est vide » → `ssh-add`. Relevé : `cle-ssh/audits/releves/releve-complet.txt`, ligne 61. `Overwrite (y/n)?` et son effet : étape 2. |
| q128 | cle-ssh | Leçon 9.2, étape 5 : succès = code 1 ; `<Erreur>` « Permission denied (publickey). » : `echo $?` affiche `255` (man ssh), causes `git` et `sudo` ; `<Erreur>` de l'agent : code 2 pour `ssh-add`. |
| q129 | github | Relevé `github/audits/releves/releve-complet.txt`, lignes 127 à 141 (sortie recopiée sans changement, lignes `hint:` du milieu coupées par « … ») ; leçon 9.3, exemple 3 : « Le commit d'Aïcha est téléchargé (ligne `From`), mais pas fusionné » ; `git pull --no-rebase` (décision de cohérence). Les rôles sont inversés par rapport à l'exemple (c'est Aïcha qui tire). |
| q130 | github | Leçon 9.3 : « Ne coche ni README […] GitHub aurait un commit que ton dépôt n'a pas, et ton premier push serait refusé » ; `<Erreur>` `src refspec main does not match any` et `error: remote origin already exists.` (relevés de la leçon). Aucune sortie montrée. |
| q131 | github | Leçon 9.3, `<Attention>` : « change-le ou révoque-le tout de suite » ; il reste dans les anciens commits et les clones ; dépôt « Public » lisible par tout le monde. |
| q132 | branches-distantes | Leçon 9.4, « Supprimer une branche distante » : après un `git fetch`, `git log --oneline origin/main..origin/page-recettes` doit être vide ; exemple 3 : « La suppression n'en efface donc aucun ». Nom de branche nouveau (`page-livraison`). |
| q133 | branches-distantes | Leçon 9.4 : `git fetch` « ne fusionne rien », `git log --oneline main..origin/main` ; `git pull` = fetch + fusion ; la photo ne bouge pas sans échange réseau ; `git branch -r` liste les branches de suivi. |
| q134 | branches-distantes | Relevé `branches-distantes/audits/releves/releve-complet.txt`, lignes 171 et 172. Seuls des noms fictifs changent : `page-recettes` devient `page-produits` (même longueur, alignement gardé) et « Page des recettes » devient « Page des produits ». Leçon : `gone` = la branche amont n'existe plus ; la branche locale reste (`git branch -d`) ; « Seule l'étiquette part, sur le serveur ». |
| q135 | fork-pr | Leçon 9.5 : « La branche `base` reçoit les changements […] La branche `compare` les contient » ; formulaire « base branch », « head fork », « compare branch ». |
| q136 | fork-pr | Leçon 9.5 : « Juste après le fork, tu n'as encore aucun fichier chez toi […] Tu dois donc cloner ton fork » ; `git clone` donne le nom `origin` ; sans droit d'écriture, pas de push. Dépôt `cooperative-kara-exemple/catalogue` : celui de la leçon 9.8 (`Fixes cooperative-kara-exemple/catalogue#3`). |
| q137 | revue-pr | Leçon 9.6 : « "Request changes" est seulement un signal. Il n'empêche la fusion que si le dépôt a une règle qui l'exige » ; « Fusionner demande les droits d'écriture » ; répondre en poussant sur la même branche. |
| q138 | revue-pr | Leçon 9.6 : « Start a review », « Add review comment », « Jusqu'à l'envoi, ces commentaires sont en attente : toi seul les vois » ; « Sans ce dernier clic, tes commentaires restent en attente » ; « Viewed » replie le fichier. |
| q139 | revue-pr | Leçon 9.6, « Fusionner : trois façons » : « Merge pull request » fait un merge commit ; squash = un seul commit ; rebase = « avec toujours de nouveaux hash » ; exemple 3 : « Le merge commit garde les trois commits d'Aïcha et leurs hash ». |
| q140 | upstream | Leçon 9.7, « Sync fork » : « Ce bouton met à jour ton fork sur GitHub, pas ton clone » ; puis `git switch main` et `git pull --ff-only` depuis `origin` ; sans `git fetch upstream`, `upstream/main` ne bouge pas. |
| q141 | upstream | Leçon 9.7 : « Le `main` d'Aïcha a pour branche amont `origin/main`, et pas `upstream/main`. Le remote `upstream` est un nom de dépôt ; la branche amont est un réglage de chaque branche » ; `<Erreur>` 1 : `git status` compare à `origin/main`, jamais à `upstream/main` ; leçon 9.4 : `git clone` règle la branche amont de la branche par défaut. |
| q142 | issues | Leçon 9.8 : mots-clés lus « dans la description d'une pull request ou dans un message de commit » ; « Pour défaire la liaison, retire le mot-clé de la description […] Un mot-clé resté dans un message de commit fermera quand même l'issue » ; le mot-clé agit à l'arrivée dans la branche par défaut. La fusion par « Merge pull request » est précisée pour que le commit arrive tel quel. |
| q143 | issues | Leçon 9.8, « Écrire un rapport qu'on peut reproduire » : titre clair (« Bug » ou « Urgent !!! » ne disent rien), tableau des quatre rubriques, sortie « copiée, jamais résumée » ; mentions : « Mentionne seulement les personnes concernées ». |

Distracteurs tirés des erreurs des leçons : `--global` cru rétroactif ; codes à usage unique crus tous usés ; 2FA désactivée ; passphrase crue suffisante ; mot de passe du compte confondu avec la clé ; agent relancé au lieu de `ssh-add` ; `Overwrite` → `y` ; codes 1, 2 et 255 confondus ; `fetch` cru absent ou fusion crue faite ; README coché ; `src refspec` et `remote origin already exists` ; secret effacé par un nouveau commit ; `.gitignore` après coup ; `ahead`/`behind` inversés ; photo lue sans fetch ; `--prune` cru destructeur de la branche locale ; `base` et `compare` inversés ; clone de l'original au lieu du fork ; « Request changes » cru bloquant ; commentaires en attente ; squash et rebase contre merge commit ; « Sync fork » cru mettre à jour le clone ; remote `upstream` confondu avec la branche amont ; mot-clé de commit oublié ; sortie résumée.

Validation :

```text
$ ~/.venvs/ai-engineer/bin/python outils/qcm.py 00-fondations/02-outils/qcm/09-github.yaml --valider
== QCM 0.2
  → RÉUSSI : 0 bloquant(s), 0 alerte(s)

$ ~/.venvs/ai-engineer/bin/python outils/qcm.py 00-fondations/02-outils --valider --rediges
== QCM 0.2
  ! alerte brouillon : 9/10 chapitres rédigés. Validation partielle.
  → RÉUSSI : 0 bloquant(s), 1 alerte(s)
```

Sans `--rediges`, la validation du module passe aussi (0 bloquant, 0 alerte) : le bloquant `objectif-peu-evalue : O6` du chapitre 8 a disparu. Aucun identifiant en double dans `qcm/` (143 questions dans 9 fichiers).

### Doutes

- q129 et q134 reprennent des sorties relevées dans des exemples des leçons (9.3, exemple 3 ; 9.4, exemple 3). La question porte sur la lecture de la sortie, avec d'autres rôles (q129) ou d'autres noms (q134). L'expert peut juger cela trop proche, comme pour I4 au chapitre 8.
- q134 : le changement de nom de branche et de message de commit est fait à la main dans le relevé, sans le rejouer avec Git ; les hash `c14d754` et `442f332` sont gardés.
- q126 b : « La clé volée resterait dans sa liste » est une déduction. La leçon dit que la clé identifie en SSH, pas explicitement qu'un changement de mot de passe garde les clés SSH.
- q130 : la question ne montre pas le message du refus, et ne dit pas comment s'en sortir. Point levé par l'expert (`audits/relecture-qcm-expert.md`, « Vérifications demandées ») : le push est refusé avec `(fetch first)`, la question est juste. Le remède (« README coché ») est confié au rédacteur de la leçon 9.3 ; le QCM n'en dit rien.
- q137 c : « Avoir relu ne donne aucun droit de plus » est une déduction de « Fusionner demande les droits d'écriture » et de « Toute personne qui a l'accès en lecture au dépôt peut relire et commenter ».
- q131 b : le rôle de `.gitignore` (prochains ajouts seulement) vient du chapitre 6, pas des leçons du chapitre 9.

## Corrections après la relecture élève (vérifiées par l'intégrateur) — 2026-12-26

Chaque rédacteur a repris sa leçon par SendMessage, a copié l'état d'avant dans `brouillons/v2.mdx` et a noté ses corrections dans le `journal.md` de sa leçon. Aucune correction n'a été refusée.

| Leçon | Points d'Awa | Mots après | `contenu.py` | `sources.py` |
| --- | --- | --- | --- | --- |
| 9.1 compte-github | gênants 1 à 6, mineurs 12 et 13 | 1 999 | 0 / 0 | 0 bloquant, 4 alertes |
| 9.2 cle-ssh | gênant 5, mineur 14 | 1 980 | 0 / 0 | 0 bloquant, 6 alertes |
| 9.3 github | gênants 1 et 7, mineur 15 | 1 997 | 0 / 0 | 0 bloquant, 10 alertes |
| 9.5 fork-pr | mineurs 16 et 17 | 1 971 | 0 / 0 | 0 bloquant, 8 alertes |
| 9.6 revue-pr | gênants 8 à 10, mineurs 11 et 18 | 1 980 | 0 / 0 | 0 bloquant, 8 alertes |
| 9.7 upstream | mineurs 11 et 19 | 1 971 | 0 / 0 | 0 bloquant, 9 alertes |
| 9.8 issues | mineur 18 | 1 993 | 0 / 0 | 0 bloquant, 6 alertes |

Les alertes `fait-sans-renvoi` portent sur les dates de relevé ou de l'interface, et sur des prix inventés des exemples. Aucun chemin réel ne reste ; les chemins `/home/awa/…` sont ceux de la persona.

**Nouvelles sources :**
- 9.1 : FreeOTP (`freeotp.github.io`) et le guide de KeePassXC ;
- 9.3 : f72 à f74 (`git remote set-url`, `git remote remove`, onglet « Settings ») ;
- 9.6 : f67 (gh-merging) et deux relevés de suppression de branche (`suppr.sh`) ;
- 9.8 : `gh-assigning` (f59, f60).

Les nouvelles pages de `fabrication/pages/` attendent, comme les autres, la décision sur leur licence avant tout commit.

**Cadre (intégrateur) :**
- points 11 et 20 ;
- gênant 5 : la ligne du `<Prerequis>` « Tu as un gestionnaire de mots de passe » devient « Il t'a conseillé un gestionnaire de mots de passe. La leçon 9.1 en propose un gratuit : KeePassXC. » ;
- les lignes « À relire » sont en listes, pour supprimer les phrases de plus de 20 mots ajoutées par l'intégrateur.

**Glossaire :** ajout de « dépôt nu » (B, *bare repository*), employé par la leçon 9.4 et les exercices 35 à 38.

**Après le réassemblage :** `contenu.py --executer` sur `cours/09-github.mdx` donne 0 bloquant et 0 alerte, avec 1 `<Vocabulaire>` et 19 `<Erreur>`. `visuel.py 0.2 --chapitre 9` donne 0 bloquant et 0 alerte.

## QCM chapitre 9 — corrections après relecture expert — 2026-12-26

Rapport : `audits/relecture-qcm-expert.md` (1 bloquant, 4 majeurs, 8 mineurs). Décisions de l'intégrateur reçues le 26 décembre 2026. Version d'avant : `audits/qcm-v1.yaml`. Aucun point refusé.

Relevés neufs, faits dans un pseudo-terminal (`script -q /dev/null bash scripts/tout.sh`), Git 2.54.0, dans un dossier temporaire, sans aucune connexion. Scripts et transcriptions dans `audits/releves-qcm/`, chemins remplacés par `/home/awa/…` et `<dossier-temporaire>` (règle 13) :

- `q129-git-status-diverge/` : copie de `github/audits/releves/scripts/tout.sh` (même faux `ssh`, qui fait afficher l'URL GitHub par Git), arrêtée après le pull refusé, avec `git status` en plus.
- `q134-supprimer-branche-locale/` : copie de `branches-distantes/audits/releves/scripts/tout.sh`, avec `page-produits`, `produits.md` et « Page des produits » dès le départ (aucune retouche après coup). Les copies ERR1, ERR2, MINI1 et MINI2 sont retirées. Les quatre façons de supprimer la branche locale sont ajoutées à la fin.

| Point | Question | Ce qui a été fait |
| --- | --- | --- |
| Bloquant | q128 | La leçon `cle-ssh` n'a aucun relevé de `Permission denied (publickey).` : ce texte vient de la doc de GitHub (règle 19 : aucune connexion à github.com). La question est donc remplacée, comme le prévoit la décision, par une question sur une sortie relevée : `Enter passphrase…` / `Bad passphrase, try again…` (`cle-ssh/audits/releves/releve-complet.txt`, lignes 63-64). Koffi y a tapé le mot de passe de son compte GitHub. Bonne réponse : il faut la passphrase de la clé. Distracteurs : refus de GitHub, clé abîmée, mot de passe à retaper. Les faits viennent de la leçon 9.2 : passphrase choisie avec `ssh-keygen`, qui chiffre la clé ; la clé et la passphrase restent sur le PC ; une nouvelle clé seulement si la passphrase est perdue. Niveau 3, place b gardée. |
| Majeur 1 | q134 | Sortie retouchée retirée. Sortie neuve : `q134-supprimer-branche-locale/transcription.txt`, lignes 157-158 (`62d052c`, `3857f7d`, alignement d'origine). |
| Majeur 2 | q134 a | Question réécrite sur l'ordre de suppression proposé par l'expert. Bonne réponse : `git switch main`, `git pull`, puis `git branch -d page-produits` (relevé, ligne 183 : `Deleted branch page-produits (was 3857f7d).`). Distracteurs, avec la réponse relevée de Git : `-d` tout de suite (ligne 161, `cannot delete branch 'page-produits' used by worktree`), `switch` sans `pull` (ligne 172, `not fully merged`), `git push origin --delete` (ligne 164, `remote ref does not exist`). Les deux refus de `-d` sont enseignés au chapitre 7. Place a et niveau 3 gardés. |
| Majeur 3 | q129 | Sortie du pull gardée, mais tirée du relevé neuf (`q129-git-status-diverge/transcription.txt`, lignes 127-141 : `247e387..eab5386`). Les rôles sont ceux de la leçon : Koffi tire. Nouvelle question : la deuxième ligne de `git status`. Bonne réponse relevée, ligne 145 : `Your branch and 'origin/main' have diverged,` (ligne 146 : `1 and 1`). Distracteurs : lignes `up to date`, `behind … can be fast-forwarded` et `ahead … by 1 commit`, toutes des sorties relevées des leçons 9.3 et 9.4. Place c et niveau 3 gardés. |
| Majeur 3 | q134 | Voir majeur 2 : la question ne demande plus le sens de `gone`, que la leçon donne sous l'exemple. |
| Majeur 4 | q131 b | Explication : « `.gitignore` n'agit jamais sur un fichier déjà suivi, comme ce `.env`. Et la clé reste lisible dans l'historique. » (règle du chapitre 6, `cours/06-git-sur-ton-pc.mdx`, l. 1440). |
| Mineur longueur | q124, q125, q138, q141 et d'autres | q124 c : « Le troisième seulement, celui fait après le réglage ». q125 a : « …nouveaux codes de récupération sur GitHub ». q138 a : « Il n'a jamais cliqué sur « Submit review » pour finir ». q141 a : « `origin/main`, le `main` de son fork ». J'ai aussi rééquilibré q126 c, q130 a et q131 d. Recompté par script : la bonne réponse n'est jamais la plus longue, ni à égalité avec elle (0/20). Elle n'est la plus courte que dans q129, q134, q141 et q142, avec un écart de 0 ou 1 signe. |
| Mineur | q127 | Énoncé : « elle vient de taper `eval "$(ssh-agent -s)"`. Puis `ssh-add -l` lui répond ». a : « Elle vient de le faire : l'agent tourne ». b : « après lui avoir demandé sa passphrase ». |
| Mineur | q126 b | Reformulé avec les seuls faits de la leçon : « En SSH, c'est la clé qui dit à GitHub qui tu es. Si le PC est volé, la leçon fait supprimer la clé sur GitHub. » Le QCM n'affirme plus rien sur l'effet d'un changement de mot de passe. |
| Mineur | q132 | Énoncé : « Quelle vérification fait-elle avant la suppression ? ». Chaque choix donne une commande et le résultat attendu. d : « `git log --oneline origin/main..origin/page-livraison` n'affiche rien ». |
| Mineur | q142 | Énoncé : « Dans la description, il écrit aussi « Fixes #21 ». Puis il le retire, pour défaire la liaison. » |
| Mineur | q138 d | « Il faut seulement finir par « Submit review ». » |
| Mineur | q125 d | « Il demande au gérant d'effacer le fichier, puis de vider la Corbeille ». |
| Mineur | q135 | Rien à faire (décision de l'intégrateur). |
| TODO q130 | journal | Le `TODO(vérifier)` de la section précédente est remplacé par un renvoi au rapport de l'expert (`fetch first`). Le cas « README coché » est confié au rédacteur de la leçon 9.3. |

Bilan après corrections : 20 questions, identifiants inchangés (`0.2-q124` à `0.2-q143`). Par notion : compte-github 2, cle-ssh 3, github 3, branches-distantes 3, fork-pr 2, revue-pr 3, upstream 2, issues 2. Difficulté : 6/10/4. Places : a 5, b 5, c 5, d 5, sans changement. Phrases de 20 mots au plus ; chaque explication commence par « Juste. » ou « Faux. » (recompté par script).

Validation :

```text
$ ~/.venvs/ai-engineer/bin/python outils/qcm.py 00-fondations/02-outils/qcm/09-github.yaml --valider
== QCM 0.2
  → RÉUSSI : 0 bloquant(s), 0 alerte(s)

$ ~/.venvs/ai-engineer/bin/python outils/qcm.py 00-fondations/02-outils --valider --rediges
== QCM 0.2
  ! alerte brouillon : 9/10 chapitres rédigés. Validation partielle.
  → RÉUSSI : 0 bloquant(s), 1 alerte(s)
```

Hors QCM, à signaler au mainteneur (point de l'expert, non modifié ici) : `cours/09-github.mdx`, l. 929, propose `git pull --no-rebase` après un push refusé, ce qui ne marche pas quand le README a été coché (`refusing to merge unrelated histories`).

Reste ouvert : les relevés sont faits sur macOS avec Git 2.54. Ubuntu 26.04 fournit Git 2.53, et les lignes `hint:` peuvent y manquer ou changer (règle 6). Aucune ligne `hint:` n'est une bonne réponse.

## Exercices et QCM : contrôles de l'intégrateur — 2026-12-26

**Exercices.** Chaque exercice a été écrit par un agent qui partait du `consignes-exercices.md` du chapitre. Le contrôle `check.py --production --details` a été lancé ensuite, un exercice à la fois, avec une charge de 2 à 4.

| Exercice | Tests | Durée | Mutants détectés | Suite donnée |
| --- | --- | --- | --- | --- |
| ex35 `publier-son-depot` | 28 | 8,9 s | 29/30 (97 %) | Survivant équivalent |
| ex36 `branches-distantes` | 8 | 13,6 s | 10/14 (71 %), alerte | 4 survivants équivalents ou presque ; alerte gardée comme pour ex33 |
| ex37 `contribuer-par-fork` | 7 | 16,0 s | 15/17 (88 %) | Test ajouté où Git refuse le push : avant ce test, 13/17 |
| ex38 `garder-son-fork-a-jour` | 6 | 14,6 s | 16/18 (89 %) | Survivants équivalents |
| ex39 `issues-et-pull-requests` | 55 | 0,6 s | 36/39 (92 %) | Faux survivants : défaut de `check.py` sur `return None` |

Le détail de chaque exercice est dans `journal-ex35.md` à `journal-ex39.md`.

**QCM.**
- `qcm/09-github.yaml` compte 20 questions, de q124 à q143.
- Relecture expert : 1 bloquant (q128), 4 majeurs et 8 mineurs. Tout a été appliqué.
- q128 a été remplacée. q129 et q134 ont été reposées sur des relevés neufs (`audits/releves-qcm/`).
- `qcm.py --valider` : 0 bloquant, 0 alerte. Pour le module avec `--rediges` : 0 bloquant, 1 alerte attendue (9 chapitres sur 10).

**Retour de l'expert du QCM sur la leçon 9.3.** Avec un README coché à la création du dépôt, le premier push est refusé. `git pull --no-rebase` ne suffit pas alors : `refusing to merge unrelated histories`. Le rédacteur a ajouté un `<Erreur>` relevé, avec `git pull --no-rebase --allow-unrelated-histories origin main` (fait f75, page `git-pull/2.53.0`). La puce du Résumé du cadre est nuancée. Chapitre réassemblé : `contenu.py` 0/0, 1 Vocabulaire, 19 `<Erreur>`.
