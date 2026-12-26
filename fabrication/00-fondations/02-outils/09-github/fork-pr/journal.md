# Journal de fabrication — `0.2/fork-pr`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées (WebSearch) : « docs.github.com creating a pull request from a fork », « docs.github.com fork a repo "Fork" button create a new fork », « Pro Git livre français GitHub "Contribution à un projet" fork pull request », « docs.github.com pull-requests reference draft pull requests "ready for review" cannot be merged », « docs.github.com pull requests reference status checks "checks" GitHub Actions pull request », « docs.github.com "Create a pull request for" "on GitHub by visiting" remote ».
- Règle commune 18 : seules les pages `docs.github.com/en/…` sont lues et citées. Licence CC-BY-4.0, vérifiée dans le fichier `LICENSE` du dépôt `github/docs` (page en cache, lue le 2026-12-25 : « Attribution 4.0 International »). La doc de GitHub a une nouvelle arborescence (`/pull-requests/how-tos/…`, `/get-started/…`, `/reference/…`) : j'ai pris les URL exactes des résultats.
- Pages lues avec `lire_page.py` le 2026-12-26 : `fork-a-repo`, `about-forks`, `reference/forks`, `creating-a-pull-request-from-a-fork`, `creating-a-pull-request`, `about-pull-requests`, `reference/pull-requests`, `reference/branches`, `reference/status-checks`, `pull-request-quickstart` ; Pro Git fr « Contribution à un projet » (CC BY-NC-SA 3.0 : paraphrase seulement) ; `git-push/2.53.0` ; `git-clone/2.53.0` redirige (balise `meta refresh`, page gardée dans le cache) vers `git-clone/2.52.0`, lue et citée (règle 17).

### Écarté
- Pages `docs.github.com/fr/…` (traduction automatique, règle 18) et versions Enterprise Server.
- OpenClassrooms, Godot docs : la doc officielle et Pro Git suffisent.
- `gh repo fork`, `gh pr create` : règle 19 (pas de `gh`), et hors niveau.
- Aucune page de la doc ne donne les lignes `remote:` que GitHub ajoute après un push (lien « Create a pull request… ») : elles ne sont pas montrées, une phrase dit que GitHub peut ajouter des lignes `remote:` (règle 20).

### Doutes
- Deux pages de la doc ne s'accordent pas sur la casse du bouton : « Create Pull Request » (pages « Creating a pull request » et « from a fork ») et « Create pull request » (quickstart). La leçon suit la page « from a fork ». Une phrase le signalait ; elle a été retirée pour la longueur. À dire dans le cadre si besoin.
- « Anyone with read access to a repository can create a pull request » (creating-a-pull-request) contre « You must have write access to a repository to create a branch, open a pull request… » (reference/branches) : formulations contradictoires. La leçon ne dit pas qui peut ouvrir une PR en général ; elle dit seulement qu'Aïcha pousse dans son fork, où elle a le droit d'écriture (f20).

## Extraction — 2026-12-26

### Décisions
- 61 faits, citations vérifiées mot pour mot (après la normalisation de `sources.py`) par un petit script avant l'écriture de `sources.yaml` ; `sources.py` : 0 bloquant.
- Faits gardés mais non utilisés : f14, f18, f25, f39, f51, f57 (notification couverte par le même renvoi que f56), f58, f60.

### Écarté
- « Allow edits and access to secrets » détaillé, protections de branche, merge queue, stacked PRs : hors périmètre ou hors niveau.

### Doutes
- aucun sur les faits retenus.

## Plan — 2026-12-26

### Décisions
- Ordre : problème, fork (définition, trois copies, analogie du registre photocopié et ses deux limites), pull request (base, compare, notification, onglets, commits ajoutés, vérifications en une phrase), schéma, puis les étapes numérotées comme le schéma (1 Fork, 2 clone, 3-4 branche, commit, push, 5 PR), PR sans fork, sécurité, 2 erreurs, 2 mini-exercices, astuce de pratique réelle.
- Fil rouge aligné sur 9.3 (note de l'intégrateur) : dans 9.3, Aïcha est collaboratrice. Ici, la présidente décide que seul Koffi écrit dans le dépôt ; Aïcha n'est plus collaboratrice. C'est un élément du récit, sans décrire comment on retire un collaborateur (pas de source lue).
- Noms alignés sur 9.6 (note de l'intégrateur) : branche `page-points-de-vente`, fichier `points-de-vente.md` (mêmes lignes que le diff montré en 9.6), clone du fork dans `~/site-karite`. Comme `~/site-karite` est le clone du dépôt de Koffi en 9.3, Aïcha le renomme d'abord `site-karite-koffi` avec `mv` (leçon `gerer-fichiers`), ce qui sert aussi le mini-exercice 1.
- Termes en gras (3, catégorie A) : **fork** et **pull request** (déjà au glossaire), **draft pull request** (proposé). La fiche prévoyait aussi « GitHub Actions » et « CI » pour cette notion ; le périmètre 9.5 ne veut qu'une phrase sur les vérifications avec renvoi au chapitre 10 : GitHub Actions est nommé sans gras, CI n'est pas employé. Ils reviennent à la notion `github-actions`.
- Libellés de l'interface en anglais, entre « » et sans gras (règle 21 corrigée par l'intégrateur), datés une fois : « interface décrite d'après la documentation de GitHub, décembre 2026 ».

### Écarté
- Montrer `git log --oneline` après le clone : la sortie n'apporte rien à l'objectif (raccourci pour la longueur).
- Erreur « push refusé dans le dépôt de Koffi » : le message vient de GitHub, impossible à relever (règle 20) ; le cas est traité en mini-exercice, sans citer de message.
- Erreur « la PR vise le mauvais dépôt » : aucune source sur la valeur par défaut des menus.
- Fusion de la PR, relecture, `upstream`, « Sync fork » : leçons 9.6 et 9.7.

### Doutes
- Le bandeau « Compare & pull request » : la doc le place sur la page du dépôt d'origine (page « from a fork »), Pro Git sur la page du fork. La leçon suit la doc de GitHub et donne l'autre chemin (« Pull requests », puis « New pull request »).

## Rédaction — 2026-12-26

### Décisions
- Relevés du 26 décembre 2026 (vers 12 h 30 UTC, heure de Lomé), **Git 2.54.0** (`git --version`), sous macOS, dans un pseudo-terminal (`script -q /dev/null bash scripts/tout.sh < /dev/null`), `LANG=C LC_ALL=C TZ=Africa/Lome`, couleurs et pager coupés dans un `GIT_CONFIG_GLOBAL` propre au relevé, `HOME` du relevé pour `cd ~`. `user.name` et `user.email` réglés en local dans chaque dépôt (Koffi Mensah <koffi@example.com>, Aïcha Diallo <aicha@example.com>), aucun nom dans les sorties montrées. Les `\r` des barres de progression sont traités comme le ferait le terminal (seul l'état final de chaque ligne est gardé, `scripts/nettoie.py`).
- « GitHub » local (règle 20) : dépôts nus `github/koffi-kara-exemple/site-karite.git` et `github/aicha-kara-exemple/site-karite.git` (le fork = `git clone --bare` du premier) dans le dossier temporaire. Astuce de 9.3 reprise : un faux `ssh` (`GIT_SSH_COMMAND` vers `scripts/fakessh`, `GIT_SSH_VARIANT=simple`) lance `git-upload-pack` / `git-receive-pack` dans ce dossier. Git affiche donc lui-même `To github.com:aicha-kara-exemple/site-karite.git` et les URL `git@github.com:…` dans `git remote -v` : aucun chemin n'a été remplacé dans les sorties montrées, sauf `/home/awa` pour le dossier personnel. Aucune connexion réseau (règle 19).
- Un seul lancement pour tous les hash de la leçon. Transcription : `audits/releves/releve-complet.txt` ; scripts : `audits/releves/scripts/` (chemin du dossier temporaire remplacé par `<dossier-temporaire>`). Historique de Koffi résumé d'après 9.3 (quatre commits, sans le merge) ; il n'est pas montré.
- Sortie du clone montrée en extrait (`…`), comme en 9.3 : les lignes `remote:` viennent de `git-upload-pack` local, celles de GitHub peuvent différer.
- Mini-exercice 2 : les commandes de la solution ont été relevées (`MINI2`) ; la vérification affiche une seule ligne.
- Phrases « Sortie relevée le … » : alertes `fait-sans-renvoi` de `sources.py` (8), toutes sur la date de mes relevés ou sur la date de l'interface ; pas de source externe possible.
- Transparence (règle 11 de `commun.md`) : j'ai importé `sans_code`, `nb_mots` et `phrases` de `outils/contenu.py` dans un petit script pour compter les mots par partie, après un bloquant de longueur (2 340 mots, puis 2 005). J'ai raccourci des phrases et retiré des redites (pas de style télégraphique) ; `contenu.py` ne signale plus de longueur ni de phrase longue. Longueur finale, calculée comme `contenu.py` : 1 965 mots de prose (près du maximum de 2 000).
- Schéma `assets/fork-pr-schema.svg` : 7 éléments (trois cadres, quatre flèches avec numéros), texte à 28 px dans un `viewBox` de 720 (14 px à 360 px), rendu vérifié avec `rsvg-convert -w 360`. La PR est en pointillés et orange, et porte un libellé : le sens ne tient pas à la couleur seule. Numéros identiques aux titres de la leçon.

### Écarté
- Une phrase sur la casse des boutons dans la doc (voir Recherche, Doutes) et une phrase de Pro Git sur la description argumentée (f55) : retirées pour la longueur ; le conseil reste porté par le quickstart (f50).

### Doutes
- Version de Git d'Awa (2.53) : messages `Already on`, `branch '…' set up to track '…'` non relevés sur 2.53 ; le cadre du chapitre en parle (règle 6).
- Le libellé exact des menus de la page de comparaison (« base repository », « base », « head repository », « compare ») n'est pas dans la doc lue : la leçon emploie les noms de la doc (« base branch », « head fork », « compare branch »).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Tu peux en revanche le copier dans ton propre compte, puis pousser sur cette copie » | f52, f53 |
| « C'est un dépôt à part, qui t'appartient, relié au dépôt d'origine et qui partage son historique » | f1, f4, f5 |
| « Tu peux y pousser sans demander la permission à personne » | f20 |
| « Juste après le fork, tu n'as encore aucun fichier chez toi » | f11 |
| « le fork d'un dépôt public est public » | f16 |
| « Une pull request… demande de fusionner les changements d'une branche dans une autre… espace où l'on discute » | f40 |
| « La branche `base` reçoit… La branche `compare` les contient » | f26 |
| « Une PR ne s'ouvre qu'entre deux branches différentes » | f36 |
| « À la création de la PR, Koffi reçoit une notification. La page liste les commits en avance… » | f57, f56 |
| « Elle a plusieurs onglets… Files changed montre les lignes changées » | f24 |
| « Si Aïcha pousse d'autres commits sur sa branche, ils s'ajoutent tout seuls à la PR » | f48 |
| « Une PR peut aussi lancer des vérifications automatiques, comme des tests » | f42 |
| « GitHub Actions, un service de GitHub, en produit » | f43 |
| « Les boutons de GitHub sont en anglais (interface décrite… décembre 2026) » | règle de la formation (règle 21) |
| Liste de l'étape 1 (Fork, Owner, Repository name, Copy the DEFAULT branch only, Create fork) | f6, f7, f8, f9, f10 |
| « Sur la page du fork, GitHub indique le dépôt d'origine sous le nom du fork » | f15 |
| « Aïcha clique sur « Code », puis sur l'onglet « SSH » » | f12, f13 |
| « `git clone` donne le nom `origin` au dépôt cloné » | f59, f60 |
| « Pro Git décrit ce déroulé : fork, branche, commits, push sur le fork, puis PR » | f54 |
| « GitHub conseille une première PR courte et ciblée, car elle se relit plus vite » | f49 |
| « Grâce à `-u`, elle suit maintenant `origin/page-points-de-vente` » | f61 + relevé |
| Liste de l'étape 5 (bandeau jaune, compare across forks, base branch, head fork, compare branch, titre, Create Pull Request) | f27, f28, f29, f30, f31, f32, f35 |
| « Sans bandeau, l'onglet « Pull requests », puis « New pull request »… » | f47 |
| « La description dit ce qui change et pourquoi » | f50 |
| « La case « Allow edits from maintainers »… accès à des secrets » | f33, f34 |
| « Dans le doute, laisse-la décochée » | consigne de la formation (prudence), pas un fait |
| « Create Draft Pull Request, puis Draft Pull Request » | f35 |
| « Elle montre un travail en cours et ne peut pas être fusionnée… tu la marques comme prête » | f22, f23 |
| « Si tu l'as, une branche du même dépôt suffit » | f3 |
| « C'est le modèle du dépôt partagé… » | f21 |
| « Sa PR n'a pas besoin de « compare across forks » : `main` pour `base`… » | f38 |
| « La branche par défaut sert déjà de `base`, sauf autre choix » | f45 |
| Tableau « Ta situation » | déduction de f2, f3, f4 ; le dépôt de la formation : Awa n'y a pas le droit d'écriture (règle de la formation) |
| Attention : « ce que tu y as poussé peut rester lisible depuis les autres dépôts liés » | f17 |
| Attention : « Un fork partage en effet ses données Git… » | f19 |
| Erreur 2 : « la PR propose tous les commits de la branche en avance sur la branche principale » | f56 |
| Mini-exercice 1 : « son push serait refusé » | déduction de f2 et f37 (pas de droit d'écriture), écrite au conditionnel, sans message cité |
| Mini-exercice 2 : « Une draft pull request ne peut pas être fusionnée » | f22 |
| Astuce : « N'ouvre pas de PR d'essai vers le dépôt de la formation » | règle de la formation (règle 22, entraide polie) |
| Toutes les sorties `text` | relevé du 26 décembre 2026 (Git 2.54.0), `audits/releves/releve-complet.txt` |

### Contrôles
- `contenu.py --executer` : 0 bloquant, 0 alerte ; `sources.py` : 0 bloquant, 8 alertes `fait-sans-renvoi` (dates de relevé et de l'interface) ; `tableau_faits.py` : 33 renvois, 1 terme hors glossaire (`draft pull request`, proposé ci-dessous), 0 sortie sans date.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| draft pull request (la) | A | brouillon de PR, *draft PR* | Pull request marquée comme travail en cours : elle ne peut pas être fusionnée tant qu'on ne l'a pas marquée prête pour la relecture (*ready for review*) | « draft poul ri-kouest » | 0.2 |

Mises à jour des lignes existantes `fork` et `pull request` (acceptées par l'intégrateur après la relecture 1 ; formule de l'expert pour `fork`) :

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| fork (le) | A | — | Copie d'un dépôt dans ton propre compte GitHub, reliée au dépôt d'origine, où tu peux pousser sans demander la permission du dépôt d'origine | « fork » | 0.2 |
| pull request (la) | A | PR | Demande d'intégrer une branche (`compare`) dans une autre (`base`), avec discussion et relecture avant la fusion | « poul ri-kouest » | 0.2 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md` (0 bloquant, 6 importants, 12 mineurs). Décisions de l'intégrateur suivies pour les importants 5 et 6, le mineur de la ligne 174, le glossaire et la longueur.

### Importants
- **Dépôt public (l. 3)** : ajout de « Le dépôt est public : n'importe quel compte peut en faire un fork[^gh-ref-forks] » (f18), placé après le souhait d'Aïcha.
- **Déduction « donc » (l. 33)** : « Une PR relie toujours deux branches différentes[^gh-creating-pr]. Prends l'habitude d'une branche à part pour chaque changement : `main` reste propre, et chaque PR ne traite qu'un sujet[^gh-pr-quickstart]. » Nouveau fait f62 (quickstart : « A pull request proposes changes on a branch separate from the main code base… »), avec f49. La phrase de renvoi vers 9.7 proposée par l'expert a été coupée pour la longueur (9.7 est déjà cité dans l'exemple 2).
- **Page de création et notification (l. 35)** : ordre de Pro Git rétabli (la page de création montre commits et lignes, la notification part au clic). Même renvoi Pro Git ajouté à « Avant de valider, Aïcha relit la liste des commits… ».
- **« Copy the DEFAULT branch only » (l. 50)** : la leçon dit que la doc écrit DEFAULT à la place du nom de la branche par défaut et qu'à l'écran on s'attend plutôt à « Copy the main branch only ». C'est une déduction (convention de la page : `YOUR-USERNAME`), annoncée par « attends-toi plutôt à », couverte par la phrase générale sur les libellés. Action d'Aïcha ajoutée : « Aïcha la laisse cochée, ou la coche » (état par défaut non sourcé).
- **Case « Allow edits… » (l. 157)** : les deux noms d'après la doc (f33, f34), « peut alors révéler des secrets et donner accès à d'autres branches » (« can potentially reveal… and grant access to other branches »), « fichiers d'automatisation GitHub Actions (chapitre 10) » au lieu de « workflows », et « Décide en connaissance de cause ; dans le doute, décoche-la » (décision de l'intégrateur).
- **Libellés des menus (l. 140-141)** : une seule phrase, à l'étape 1 : « Ces libellés peuvent différer un peu à l'écran. »

### Mineurs
- l. 50 : action d'Aïcha (voir plus haut).
- l. 53 : « et copie l'adresse avec l'icône de copie » (f13).
- l. 84 : « part de `main`, à jour avec son fork ».
- l. 130 : « Avec tes comptes, le hash changera, et le nombre de threads (les fils de calcul du processeur) aussi. » l. 236 : la phrase sur le hash est supprimée (coupe de longueur ; la note du début dit de ne pas taper les exemples).
- l. 145 : « : reprends alors à l'étape 2 ».
- l. 159 : « Dans le menu déroulant du bouton, tu peux aussi choisir « Create Draft Pull Request », puis cliquer sur « Draft Pull Request » » (f35).
- l. 163 : « Le fork sert surtout quand… » (f4).
- l. 165 : `page-horaires` → `page-livraison` (trois occurrences).
- l. 174 : vérification avec `git log --stat`, formulée comme en 9.3 (« liste les fichiers de chaque commit »), avec renvoi à la leçon « push et pull », puis `.gitignore`.
- l. 258 : « une page de vidéos, sur une branche `page-videos` ».
- l. 303 : « (avec ton nom d'utilisateur) » (règle 22).
- Fiche (« GitHub Actions, CI ») : traité par l'intégrateur avec le mainteneur, rien dans la leçon.
- Preuve pour `git-clone/2.52.0` : l'historique de la page (cache `7dce2926c281ddb5`, ligne 309) indique « 2.52.1 → 2.53.1 no changes » ; la page vaut donc pour Git 2.53.

### Coupes de longueur (2 082 mots après corrections)
- Coupes proposées par l'expert : phrase Pro Git du déroulé (l. 84) ; trois phrases sur les onglets, seul « Checks » reste, relié à GitHub Actions (le renvoi `gh-about-prs` de la phrase « Une PR peut aussi lancer… » disparaît avec elle ; la source reste citée pour la définition) ; phrase sur l'invitation d'une collaboratrice (l. 163).
- Autres coupes : « Les lignes coupées (`…`) montrent le téléchargement », « Le dépôt de Koffi, lui, n'a pas changé », « Aïcha revient alors sur la page du dépôt de Koffi », la fin de l'analogie (« le registre ne change pas sans son accord »), « Elle proposerait donc les deux pages », la phrase sur le hash de l'erreur 2 ; intro de l'exemple 1 et phrase de motivation raccourcies.
- Quatre phrases de plus de 20 mots coupées en deux.

### Contrôles
- `contenu.py --lecon 0.2 fork-pr --executer` : 0 bloquant, 0 alerte ; 1 978 mots de prose (calcul de `contenu.py`).
- `sources.py` : 0 bloquant, 8 alertes `fait-sans-renvoi` (dates de relevé et de l'interface).
- `tableau_faits.py` : 34 renvois, 1 terme hors glossaire (`draft pull request`, proposé), 0 sortie sans date.
- Aucune sortie n'a changé : pas de nouveau relevé.

### Corrections refusées
- Aucune.

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx`. Rapport : `../relecture-eleve-chapitre-9.md`.

- **Mineur 16 (case de l'étape 1)** : la phrase sur « DEFAULT » et « Aïcha la laisse cochée, ou la coche » est remplacée par une consigne simple : « Coche « Copy the main branch only » (l'écran peut l'écrire un peu autrement). » Pour éviter une phrase de 21 mots, la phrase rassurante du mineur 17 est posée en question : « Ton fork n'a pas de fichiers d'automatisation GitHub Actions (chapitre 10), comme celui d'Aïcha ? Tu peux la cocher sans crainte. » Les faits f9 et f10 (copie de la seule branche par défaut ; suffisant pour contribuer) restent. Le nom `main` vient du dépôt de Koffi (branche par défaut des leçons précédentes) ; la doc écrit DEFAULT à la place.
- **Mineur 17 (case « Allow edits… »)** : on commence par ce qui rassure : sans fichiers GitHub Actions, « comme celui d'Aïcha, tu peux la cocher sans crainte » (f33 : sans workflows, la case permet seulement aux personnes qui ont le droit de pousser dans le dépôt d'origine de modifier la PR). Vient ensuite la prudence, avec la nuance sourcée gardée (f34 : « can potentially reveal values of secrets and grant access to other branches »). « Décide en connaissance de cause » est retiré ; « dans le doute, décoche-la » reste, limité au cas avec GitHub Actions. « Sans crainte » est une consigne de la formation tirée de f33/f34, pas une citation.

Corrections refusées : aucune.

Contrôles après ces corrections : `contenu.py --executer` 0 bloquant, 0 alerte, 1 971 mots de prose (calcul de `contenu.py`) ; `sources.py` 0 bloquant, 8 alertes `fait-sans-renvoi` (inchangées) ; `tableau_faits.py` 34 renvois, 0 terme hors glossaire, 0 sortie sans date.
