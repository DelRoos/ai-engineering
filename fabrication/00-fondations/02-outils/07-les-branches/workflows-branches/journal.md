# Journal de fabrication — `0.2/workflows-branches`

Auteur : Claude Code (agent `redacteur-lecon`), 25 décembre 2026.

## Recherche — 2026-12-25

### Décisions
- Recherches (WebSearch) : « GitHub flow docs.github.com », « Pro Git branching workflows … fr », « trunkbaseddevelopment.com short-lived feature branches », « trunkbaseddevelopment.com One line summary », « nvie A successful Git branching model note of reflection », « atlassian fr gitflow hérité ».
- Pages lues avec `lire_page.py` le 2026-12-25 (texte dans `fabrication/pages/`) :
  - GitHub Docs « GitHub flow » (source officielle de GitHub flow) ;
  - Pro Git (fr) « Travailler avec les branches » (branches au long cours, branches thématiques) ;
  - trunkbaseddevelopment.com, accueil et « Short-Lived Feature Branches » (site de référence du modèle, tenu par Paul Hammant) ;
  - DORA (Google Cloud) « Trunk-based development » (vue indépendante du site militant, données 2016-2017) ;
  - Vincent Driessen, « A successful Git branching model » (article d'origine de Git flow, avec sa note de 2020) ;
  - Atlassian (fr) « Workflow Gitflow » (limites de Gitflow, préfixes de l'outil git-flow, hotfix fusionnée dans main et develop) ;
  - Git, `git-check-ref-format` (règles des noms de branches) ;
  - Git, `git-branch` (refus de `-d` sur une branche non fusionnée ; la page était déjà en cache du jour, lue par un autre agent).
- Licences : GitHub Docs CC BY 4.0 (comme les autres `sources.yaml` du dépôt ; la licence n'est pas écrite sur la page lue elle-même) ; Pro Git CC BY-NC-SA 3.0 (paraphrase seulement) ; nvie « Licensed under Creative Commons BY-SA » (version non précisée) ; DORA CC BY 4.0 (écrit sur la page) ; trunkbaseddevelopment.com « © 2017-2026 Paul Hammant » et Atlassian « Copyright © 2026 Atlassian » : tous droits réservés, donc citation courte et paraphrase seulement ; doc Git GPL-2.0-only.

### Écarté
- Page anglaise d'Atlassian sur Gitflow : lue, mais la page française dit la même chose (intro « workflow hérité ») ; gardée hors de `sources.yaml` pour ne pas doubler.
- `gitworkflows(7)` (manpages) : workflow du projet Git lui-même (branches maint, next, seen), trop avancé pour l'étape 0.
- Blogs (Toptal, freeCodeCamp, Splunk, Harness, PostHog…) : secondaires, DORA et le site de référence suffisent.
- Version chinoise de trunkbaseddevelopment.com : miroir de la page anglaise lue.

### Doutes
- (Corrigé après relecture 1.) Ce doute supposait Git 2.43 / Ubuntu 24.04 ; la formation installe Ubuntu 26.04 (Git 2.53, d'après le relecteur expert). Sans objet : l'exemple 2 qui contenait cette sortie a été retiré (décision de l'intégrateur).

## Extraction — 2026-12-25

### Décisions
- 55 faits, chacun avec sa citation mot pour mot ; `sources.py` les retrouve tous.
- Les faits sur l'avis de trunkbaseddevelopment.com (f21 : « You should do Trunk-Based Development instead of GitFlow… ») sont présentés comme la position du site, pas comme une vérité neutre.

### Écarté
- Passages du site trunk-based sur les agents de code IA et la taille des équipes (« up to 15 people ») : hors étape 0 (pas d'assistant de code IA à l'étape 0) et inutiles pour un projet de deux personnes.

### Doutes
- **Contradiction dans la page Atlassian (fr)** : l'introduction dit Gitflow « hérité » et « difficile à utiliser avec … (CI/CD) » (f42, f43), mais un paragraphe plus bas dit « Gitflow est parfaitement adapté aux projets avec un cycle de livraison planifié et pour les bonnes pratiques DevOps de livraison continue ». La leçon suit l'introduction, plus récente en apparence et cohérente avec la note de Driessen (f37). À signaler au relecteur expert.
- **Durée d'une branche courte** : Pro Git dit qu'on peut garder ses branches thématiques « des minutes, des jours ou des mois » (f15) ; trunk-based dit deux jours au plus (f23) ; DORA dit « quelques heures » (f26). La leçon reste sur « de courte durée » pour la base commune et donne les chiffres seulement pour trunk-based. La règle « un ou deux jours » de Koffi et Aïcha est un choix de la leçon, pas un fait sourcé.

## Plan — 2026-12-25

### Décisions
- Une seule notion, en sept temps : le problème (branche `koffi` de trois semaines, commits directs d'Aïcha) ; pourquoi des règles (les branches longues s'écartent) ; GitHub flow ; trunk-based development ; Git flow ; choisir pour Kara ; noms de branches.
- Analogie : le cahier de caisse de la coopérative (cahier = `main`, feuilles volantes = branches). Limite : Git fusionne seul ce qui ne se touche pas.
- Schéma en deux parties (haut : une branche longue + branche courte ; bas : Git flow), 7 éléments.
- Exemple 1 : GitHub flow en local (la pull request est au chapitre 9). Exemple 2 : vérifier un nom avec `git check-ref-format --branch`.
- Erreurs : fusion d'une vieille branche (conflits partout) ; `cannot lock ref` quand une branche s'appelle déjà comme le préfixe.

### Écarté
- Un exemple qui fait tourner Git flow en vrai (develop, release, hotfix, fusions `--no-ff`) : trop long, et il enseignerait des fusions qui relèvent de la leçon `fusionner`. Remplacé par le schéma et un tableau.
- Les feature flags et le branch by abstraction (trunk-based) : hors niveau.
- `git flow init` (extension git-flow) : outil à installer, inutile pour comprendre le modèle.

### Doutes
- La notion couvre trois modèles, le choix et le nommage : elle est au maximum de la longueur (voir Rédaction). Si les relectures ajoutent du texte, il faudra couper la notion en deux (par exemple « Les modèles de branches » et « Nommer ses branches »), décision du mainteneur.

## Rédaction — 2026-12-25

### Décisions
- Sorties relevées le 25 décembre 2026 avec **git version 2.54.0** (macOS), dans un dépôt d'exemple créé dans le dossier temporaire de l'agent (`…/releves/workflows-branches/kara`), avec `user.name` « Aïcha Agbodjan », `user.email` `aicha@example.com` en local et `init.defaultBranch=main`. Aucune sortie ne montre de chemin, de nom de machine ni de nom réel : rien à remplacer par `/home/awa/…`.
- Commandes relevées : exemple 1 (switch -c, add, commit, switch, merge, branch -d, branch, log --oneline) ; exemple 2 (`check-ref-format --branch` sur « prix 2027 » et `feature/prix-2027`, `echo $?`, `switch -c "prix 2027"`) ; erreur `cannot lock ref` (branche `feature` puis `feature/prix-2027`) et sa correction (`git branch -d feature` puis `git switch -c feature/prix-2027`, qui réussissent) ; mini-exercice 2 (`test 2`, `fix..prix`, `aicha`, `fix/prix-beurre`, `ajout-galerie-photos`).
- Messages de Git en anglais : c'est la langue par défaut d'Ubuntu sous WSL si aucune langue française n'est installée (non vérifié, pas affirmé dans la leçon).
- La pull request est nommée en une phrase avec renvoi au chapitre 9 ; la CI/CD est définie en une phrase (définition du glossaire), sans être enseignée.
- Les commandes `git switch`, `git merge`, `git branch -d` sont présentées comme vues dans les leçons précédentes du chapitre (`branches`, `fusionner`) ; `echo $?` vient de la leçon `script-shell`.
- Convention « minuscules, sans accents, tirets » : présentée comme un conseil de la leçon (« Nous te conseillons »), pas comme un fait sourcé ni une règle de la formation.
- Mini-exercice 1, cas 2 : précisé « branche ouverte une semaine » pour fermer l'ambiguïté avec trunk-based development (qui accepte aussi les pull requests, mais avec des branches de deux jours au plus).
- Longueur ramenée de 2 157 à 1 995 mots (mesure du contrôle) en retirant des répétitions (renvois groupés, phrase sur Pro Git « plusieurs fois par jour », phrase DORA « quelques heures », un nom du mini-exercice 2), sans style télégraphique.

### Écarté
- Dire que « beaucoup d'équipes » utilisent les préfixes `feature/` : pas de source ; la leçon dit seulement que l'outil git-flow les propose par défaut (f45).
- Affirmer que Driessen trouve Git flow « lourd » : il conseille « un workflow beaucoup plus simple » (f37) ; « plus lourd » est écrit comme une déduction de la leçon (chaque version ou correction revient dans deux branches longues, f34, f54).

### Doutes
- `TODO(vérifier)` dans l'exemple 2 : sortie exacte de `git switch -c "prix 2027"` avec la version de Git d'Ubuntu sous WSL (les lignes `hint:` peuvent manquer ou changer).
- Licence de GitHub Docs : CC BY 4.0 repris des autres leçons, non lue sur la page elle-même.
- Le mot *feature* a un autre sens dans le glossaire (variable explicative, module 1.4) : la leçon précise « ici, *feature* veut dire fonctionnalité ».

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le programme DORA de Google Cloud l'observe : les branches de longue durée demandent des fusions plus grosses… » | f27 |
| « Selon Atlassian, elles risquent aussi de dévier de la branche principale… » | f44 |
| « D'abord, `main` ne reçoit que du code stable et testé : beaucoup de développeurs travaillent ainsi. » | f10 (renvoi `pro-git-workflows` en fin de paragraphe) |
| « Pro Git juge ces branches utiles quelle que soit la taille du projet » | f12 |
| « Tant que tu ne la fusionnes pas, ton travail n'arrive pas sur la branche par défaut » | f5 |
| « GitHub décrit GitHub flow comme un workflow léger… Voici ses étapes, résumées en cinq » | f1, f4, f6, f7, f8, f9 (le regroupement en cinq étapes est celui de la leçon ; la page a six sections) |
| « Sa partie en ligne demande un compte GitHub et un dépôt » | f2 |
| « Créer et fusionner des branches ne parle à aucun serveur » | f16 |
| « Toute l'équipe travaille sur une seule branche longue… Elle évite toute autre branche de développement de longue durée. Dans Git, ce tronc s'appelle `main` depuis 2020 » | f17, f18 |
| « Une très petite équipe peut faire ses commits directement sur le tronc… poste d'un seul développeur » | f19 |
| « Une branche ne devrait durer que deux ou trois jours. Au-delà de deux jours… » | f23 |
| « D'après les données DORA de 2016 et 2017, deux pratiques… trois branches actives… au moins une fois par jour » | f28 |
| « il faut savoir découper son travail en petits morceaux. C'est un vrai changement d'habitude » | f29 |
| « Au-delà de deux ou trois développeurs, il faut aussi un serveur… » | f20 |
| « Enfin, trunkbaseddevelopment.com défend ce modèle contre tous les autres. » | f21 (« Lis-le comme un avis d'expert » : conseil de la leçon) |
| « Git flow vient d'un article de Vincent Driessen publié le 5 janvier 2010 » | f41 |
| « Ce modèle garde deux branches qui ne s'arrêtent jamais… `master`… prêt pour la production. `develop`… prochaine version » | f30, f31 |
| « Le tutoriel d'Atlassian appelle la première `main` » | f55 |
| « une feature branch part de `develop`… » | f33 |
| « une branche `release-*` prépare une version… fusionnée dans `master`, ce commit reçoit un tag, puis… `develop` » | f34, f36 |
| « une branche `hotfix-*`… part de la version en production, pour un bug grave… » | f35 |
| « Elle part donc de `main`, et revient dans `main` et dans `develop` » | f46, f54 |
| « C'est plus lourd : chaque version ou correction urgente doit revenir dans deux branches longues. » | déduction de la leçon à partir de f34 et f54, sans renvoi |
| « Dans une note de 2020, l'auteur conseille aux équipes qui livrent en continu un workflow plus simple… » | f37 |
| « Atlassian qualifie Gitflow de workflow hérité, en perte de popularité. Il peut aussi être difficile à utiliser avec la CI/CD » | f42, f43 |
| « La CI/CD automatise les tests et la mise en ligne à chaque modification. » | définition du glossaire (`CI/CD`), sans renvoi |
| « Selon son auteur, il peut encore convenir à un logiciel aux versions numérotées… plusieurs versions » | f38 |
| Tableau comparatif | f17, f19, f23, f30, f32, f37, f38, f39 (synthèse de la leçon) |
| « Une application web est en général livrée en continu, sans plusieurs versions à maintenir » | f39 |
| « il n'existe pas de solution miracle, regarde ton propre contexte » | f40 |
| « Koffi et Aïcha adoptent donc GitHub flow, avec trois règles… » | choix du fil rouge (pas un fait) |
| « Un nom de branche court et descriptif montre à tes collègues le travail en cours d'un coup d'œil » | f4 |
| « Nous te conseillons des minuscules sans accents… » | conseil de la leçon (pas un fait) |
| « Un nom ne peut contenir ni espace, ni `~`, ni `^`, ni `:` » | f48 |
| « Il ne peut contenir ni deux points de suite `..`, ni `?`, `*` ou `[` » | f49, f50 |
| « La barre oblique `/` est permise pour grouper les noms, comme des dossiers » | f47 |
| « l'outil git-flow propose par défaut `feature/`, `release/` et `hotfix/` » | f45 (la citation montre `feature/` ; `release/` et `hotfix/` sont sur les lignes suivantes de la même page) |
| « La commande `git check-ref-format --branch` vérifie si un nom peut servir de nom de branche » | f51 |
| Erreur `cannot lock ref` : « Git range chaque branche dans `refs/heads`, et la barre oblique y crée un groupe, comme un dossier » | f52, f47 ; « `feature` ne peut donc pas être à la fois une branche et un groupe » : déduction appuyée par la sortie relevée |
| « Si Git refuse de supprimer `feature` parce qu'elle n'est pas fusionnée, elle contient des commits absents de ta branche actuelle » | f53 |
| Sorties des exemples, de l'erreur et du mini-exercice 2 | relevées le 25 décembre 2026, Git 2.54.0 |

Table complétée après la relecture 1 (phrases nouvelles ou réécrites ; les lignes sur les noms de branches et sur l'erreur `cannot lock ref` ci-dessus sont caduques, sauf « Git refuse les espaces ») :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Tu y fais tes commits, puis tu les envoies sur GitHub (un push, vu au chapitre 9). » | f59 |
| « Le vrai GitHub flow demande donc un compte GitHub et un dépôt. » | f2 |
| « Tu peux pourtant t'entraîner aux étapes 1, 2, 4 et 5 sur ton PC… Créer et fusionner des branches ne parle à aucun serveur » | f16 |
| « GitHub flow ne fixe aucune durée pour une branche » | constat sur la page `github-flow` lue (aucune durée), sans renvoi |
| « Dans la communauté Git, ce tronc s'appelle en général `main` depuis 2020 ; avant, on disait `master` » | f18 |
| « Git lui-même nomme encore la première branche `master` si tu ne lui donnes pas d'autre nom » | f56 |
| « Une branche ne devrait durer que deux jours environ. Au-delà… » | f23 |
| « DORA associe de meilleures performances de livraison à plusieurs pratiques, dont deux concernent les branches » | f58, f28 |
| « il faut aussi un serveur de vérification. Il contrôle que les commits ne cassent pas la construction du projet » | f20 |
| « trunkbaseddevelopment.com défend ce modèle à la place de Git flow et des autres modèles à plusieurs branches longues » | f21 |
| « La section qui le dit s'appelle « Claims » (affirmations) : c'est un plaidoyer… » | lu sur la page `tbd-accueil` (titre de section « Claims ») ; jugement de la leçon, sans renvoi |
| « `master`, l'ancien nom courant de `main` » | f18 (même usage de la communauté) |
| « Atlassian dit même présenter Gitflow « à des fins historiques » » | f57 |
| « Nous te conseillons des minuscules, avec des tirets… sans espace : Git refuse les espaces » | conseil de la leçon ; « Git refuse les espaces » : f48 |
| Exemple 2 : « la fusion s'arrête sur deux conflits » | sortie relevée (audits/releves/ex2.txt) |
| Erreur : « Tes modifications non enregistrées dans un commit la suivent » ; « Le fichier reste là après `git switch -c` » | sortie relevée (audits/releves/err1.txt) |
| Mini-exercice 2 : « Git l'avance simplement (`Fast-forward`), sans conflit » | sortie relevée (audits/releves/mini2.txt) |

## Corrections (relecture 1) — 2026-12-25

Rapport : `audits/relecture-1-expert.md`. Version d'avant : `brouillons/v1.mdx`. Règles communes du chapitre appliquées (`../regles-communes.md`).

### Décision de l'intégrateur sur la longueur
- Majeur « deux sujets » : on ne coupe pas la notion (la fiche validée ne change pas). La leçon reste sur les modèles d'équipe et le choix. Le nommage tient en un court paragraphe (nom court et descriptif, f4 ; minuscules, tirets, pas d'espace, f48), sans exemple sur `git check-ref-format`.
- Retirés : l'ancien exemple 2 (`git check-ref-format --branch`, et son `TODO(vérifier)` sur les lignes `hint:`), l'erreur `cannot lock ref … 'refs/heads/feature' exists`, le mini-exercice 2 sur la syntaxe des noms, la source `git-branch-doc` et le fait f53 (qui ne servaient qu'à cette erreur). Les faits f45 à f52 restent dans `sources.yaml` sans être cités, sauf f48.
- Remplacés par : un exemple 2 « la branche qui a vécu trop longtemps » (deux conflits relevés en vrai, puis `git merge --abort`), une erreur « tu travailles sur main sans t'en rendre compte » (relevée : `git switch -c` emmène le fichier non enregistré dans un commit) et un mini-exercice 2 qui fait appliquer GitHub flow en local (corriger le prix du savon).
- L'ancienne erreur « la fusion d'une vieille branche affiche des conflits partout » doublait le nouvel exemple 2 : retirée, sa correction (petites branches, fusionner souvent `main` dans sa branche) est passée dans le commentaire de l'exemple 2.

### Règles communes appliquées
- Dépôt d'essai neuf `~/kara-workflows-branches` (`cd ~`, `git init -q -b main`, un commit), avec la conduite à tenir si le dossier existe déjà.
- Tous les relevés refaits le 25 décembre 2026 avec `script -q /dev/null bash <script>` (pseudo-terminal), `LC_ALL=C`, un `HOME` de test (fichier `.gitconfig` : `init.defaultBranch=main`, `color.ui=never`, `core.pager=cat`), `\r` et `^D` retirés. Git 2.54.0 (macOS). Transcriptions (commandes + sortie) : `audits/releves/ex0.txt`, `ex1.txt`, `ex2.txt`, `err1.txt`, `mini2.txt`. La décoration `(HEAD -> main)` apparaît maintenant dans `git log --oneline`.
- Identité Aïcha Diallo <aicha@example.com> en configuration locale ; l'exemple 2 dit que tu joues les deux rôles. Accents dans les messages de commit (« Coopérative », « Présente », « Met à jour »).
- « modifications non enregistrées dans un commit » dans l'erreur.

### Corrections appliquées (une ligne par point du rapport)
- [bloquant] « Dans Git, ce tronc s'appelle main depuis 2020 » → « Dans la communauté Git, ce tronc s'appelle en général `main` depuis 2020 ; avant, on disait `master` » (f18), plus « Git lui-même nomme encore la première branche `master` si tu ne lui donnes pas d'autre nom » (nouvelle source `git-init-doc`, f56 : « currently master, but this will change to main when Git 3.0 is released ») et le rappel du réglage `init.defaultBranch` (leçon config-git).
- [bloquant] GitHub flow : push ajouté à l'étape 2 (« tu les envoies sur GitHub (un push, vu au chapitre 9) ») ; « Les étapes 1, 2, 4 et 5 se font pourtant sur ton PC » → « Le vrai GitHub flow demande donc un compte GitHub et un dépôt. Tu peux pourtant t'entraîner aux étapes 1, 2, 4 et 5 sur ton PC, sans pull request ni push. »
- [majeur] « Les modèles connus partagent donc deux idées » → « D'où deux idées que GitHub flow et trunk-based development partagent » (déduction, sans renvoi sur le « d'où »), et « Git flow, plus bas, ajoute en plus une deuxième branche longue ».
- [majeur] Titre « GitHub flow : une branche par tâche » ; ajout « GitHub flow ne fixe aucune durée pour une branche. Trunk-based development, lui, en fixe une » ; tableau « une par tâche, sans durée fixée » ; solution du mini-exercice 1, cas 2, réécrite en conséquence.
- [majeur] « deux ou trois jours… au-delà de deux jours » → « deux jours environ. Au-delà, elle risque… » ; tableau, puce À retenir et vocabulaire alignés (« deux jours environ »).
- [majeur] « défend ce modèle contre tous les autres » → « défend ce modèle à la place de Git flow et des autres modèles à plusieurs branches longues[^tbd-accueil] », puis sans renvoi : « La section qui le dit s'appelle « Claims » (affirmations) : c'est un plaidoyer, pas une comparaison neutre. »
- [majeur] `master` expliqué : « `master`, l'ancien nom courant de `main` ».
- [majeur] TODO de l'exemple 2 : disparu avec l'exemple (décision de l'intégrateur) ; doute du journal corrigé.
- [majeur] Deux sujets : voir la décision de l'intégrateur ci-dessus.
- [majeur] Licence GitHub Docs : page `https://github.com/github/docs/blob/main/LICENSE` lue avec `lire_page.py` le 25 décembre 2026 (« Attribution 4.0 International ») ; `sources.yaml` le dit.
- [mineur] Atlassian : ajout « Atlassian dit même présenter Gitflow « à des fins historiques » » (f57).
- [mineur] DORA : « DORA associe de meilleures performances de livraison à plusieurs pratiques, dont deux concernent les branches » (f58, f28).
- [mineur] « vérifie que chaque commit ne casse rien » → « un serveur de vérification. Il contrôle que les commits ne cassent pas la construction du projet ».
- [mineur] « Le programme DORA l'observe » → « Selon le programme DORA… ».
- [mineur] « la branche par défaut, `main` ».
- [mineur] « prêt pour la production. C'est la version que les utilisateurs ont devant eux. »
- [mineur] « Git flow (écrit aussi Gitflow) ». La mention de l'outil git-flow a disparu avec le paragraphe sur les préfixes, donc la parenthèse sur l'outil n'est plus utile.
- [mineur] Mini-exercice 1, cas 3 : « Selon son auteur, c'est un cas où il peut encore convenir. »
- [mineur] « Même quand tu travailles sans équipe ».
- [mineur] « une espace » : phrases retirées avec l'exemple 2.
- [mineur] État de départ : l'exemple 1 commence par le dépôt d'essai neuf et `git status` (« working tree clean »).
- [mineur] Vocabulaire `trunk-based development` : « avec des commits directs ou des branches de deux jours environ ».
- [mineur] Schéma : texte et flèches en #5b6573 (contraste ≈ 6:1 sur fond blanc) ; la branche hotfix passe maintenant entre main et develop et ne croise plus main ; noms harmonisés sur l'article de Driessen (`ajout-galerie (feature)`, `release-1.0`, `hotfix-1.0.1`) ; point de commit ajouté sous le départ de `ajout-page-contact`. Vérifié en image à 720 px sur fond blanc.
- [mineur] Glossaire : ligne « trunk (le) » ajoutée.

### Refusé ou partiel
- Contraste du schéma sur fond sombre : une même couleur ne peut pas dépasser 4,5:1 à la fois sur blanc et sur #1e1e1e (il faudrait une luminance relative ≤ 0,18 pour le blanc et ≥ 0,23 pour le sombre). La plateforme affiche les images « sur fond clair » (`docs/format-contenu.md` § 3) : le texte est réglé pour le fond clair (≈ 6:1) ; sur fond sombre il reste lisible mais sous 4,5:1.

### Longueur
- 1 975 mots après corrections (mesure locale avec les fonctions de contenu.py ; contenu.py --lecon : 0 bloquant, 0 alerte). Peu de marge : toute nouvelle correction devra être compensée par une coupe.

## Corrections (relecture élève) — 2026-12-25

Rapport : `../relecture-eleve-chapitre-7.md` (points 3 et 12). Version d'avant : `brouillons/v2.mdx`.

- [gênant 3] Schéma : le trait de `hotfix-1.0.1` vers `develop` part maintenant de la **fin** de la branche (x = 560), comme son retour vers `main`. Pointes de flèche ajoutées à chaque retour (branche courte du haut, feature, release, hotfix). Étiquette `hotfix-1.0.1` déplacée pour ne pas toucher les traits. Rendu vérifié à 360 px sur fond blanc. Texte alternatif et `desc` du SVG : « part de main, puis sa fin revient dans main et dans develop. Des flèches donnent le sens de chaque retour. »
- [mineur 12] CI/CD développé à sa première apparition (« intégration et déploiement continus », définition du glossaire), suivi d'une phrase concrète ; « serveur de vérification » : « un ordinateur qui reprend les commits et contrôle que le projet se construit encore sans erreur » (f20), plus un exemple du fil rouge sans renvoi (« pour Kara, il vérifierait par exemple que le site s'affiche encore ») ; « production » : « la version que les utilisateurs ont devant eux : pour Kara, le site que voient les acheteurs ». Aucun fait nouveau.
- Règle commune 11 : la phrase sur le dossier déjà présent ne parlait plus de suppression (déjà corrigée par l'intégrateur), mais évoquait `mkdir`, que la leçon n'utilise pas (`git init` dans un dossier existant ne signale rien avec `-q`). Remplacée par : vérifier avec `ls ~`, choisir `kara-workflows-branches-2` et le garder ensuite.
- Schéma (demande de l'intégrateur) : « release-1.0 » placée juste au-dessus du segment horizontal violet, en #7a55ad (contraste ≈ 5,6:1 sur blanc) ; « hotfix-1.0.1 » placée juste au-dessous du segment horizontal rouge, en #c0504d (≈ 4,7:1). Aucun chevauchement de trait ; rendu vérifié à 720 et 360 px.
- Compensation de longueur : « Les commandes n'étaient pas en cause. », « C'est ce qui est arrivé à Koffi. », intro de l'exemple 2 raccourcie, deux phrases condensées (durée des branches, réflexe sans équipe). Total : 1 977 mots.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| feature branch (la) | A | branche de fonctionnalité, *topic branch* | Branche de courte durée créée pour une seule tâche (une page, une correction), puis fusionnée et supprimée. Ici, *feature* veut dire fonctionnalité (voir aussi « feature » en ML) | « fi-tcheur brannch » | 0.2 |
| trunk (le) | A | tronc, branche principale | Branche longue unique sur laquelle toute l'équipe travaille en trunk-based development ; `main` dans Git | « treunk » | 0.2 |
| trunk-based development (le) | A | développement sur le tronc | Workflow où toute l'équipe travaille sur une seule branche longue (le *trunk*, `main` dans Git), avec des branches de deux jours au plus ou des commits directs | « treunk-béïst di-vè-lop-meunt » | 0.2 |

Remarque pour l'intégrateur : `workflow` (le) est déjà au glossaire (module 4.6) ; il est maintenant défini pour la première fois au module 0.2. Il faudrait sans doute passer sa colonne « Module » à 0.2.


## Correction de l'intégrateur — 2026-12-25

Dossier déjà présent : la suppression (`rm -r`) est remplacée par « choisis un autre nom », comme dans les autres leçons du chapitre (pas de suppression proposée à une débutante).
