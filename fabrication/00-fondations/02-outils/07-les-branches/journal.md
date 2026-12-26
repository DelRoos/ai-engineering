# Journal du chapitre 7 « Les branches » (0.2)

## Chapitre — 2026-12-25

Intégrateur : Claude Code. Consigne suivie : `outils/production/consignes/chapitre.md`. Modèle de forme et de ton : `../06-git-sur-ton-pc/cadre.mdx`. Règles : `regles-communes.md`.

### Ce que contient `cadre.mdx`

- Front matter : id "0.2", chapitre 7, titre « Les branches », objectifs [O5], prérequis ["0.1"], brouillon, version 1, 2026-12-25.
- Objectifs : O5, libellé de la fiche (« Travailler sur une branche, fusionner et résoudre un conflit. »), puis deux phrases courtes qui détaillent les 8 leçons (la forme longue entre parenthèses du chapitre 6 dépassait 35 mots : bloquant `phrase-tres-longue`).
- Prérequis : chapitre 6 « Git sur ton PC », chapitres 1 à 5 (terminal, `nano` au chapitre 3, VS Code au chapitre 5), aucun compte ni dépense, tout en local.
- Pourquoi (225 mots avec la liste, mesure `contenu.nb_mots`) : Koffi et Aïcha font leurs commits sur `main`, la page de commandes inachevée d'Aïcha apparaît avec la correction urgente du savon. Puis la liste des 8 leçons, comme au chapitre 6.
- Une seule `<Note>` juste avant `{/* NOTIONS */}` (règle commune 6) : relevés avec Git 2.54 le 25 décembre 2026 ; Ubuntu 26.04 installé par la formation, où `git --version` affichait `git version 2.53.0` au module 0.0 (leçon `installer-git`, relevé du module 0.0) ; lignes `hint:` qui peuvent manquer ou changer ; messages en français si Ubuntu est en français (vérifié par le relecteur expert de `messages-commit` avec `LANG=fr_FR.UTF-8`) ; noms, adresses, dates et hash propres à chacun.
- 5 erreurs fréquentes, puis un résumé de 10 points et le Vocabulaire (19 termes, recopiés du glossaire, sans HEAD).
- 5 sources en bas du cadre, au texte identique à celui des leçons (aucune alerte `source-deux-definitions` à l'assemblage).

### D'où viennent les erreurs citées

| Erreur du cadre | Leçon d'origine | Message | Renvoi |
| --- | --- | --- | --- |
| Your local changes would be overwritten by checkout | `branches` (encadré), `stash` (exemple 1) | relevé du 25 décembre 2026, Git 2.54 | `git-switch-doc` (cause) |
| Already up to date, mais main n'a pas le travail de la branche | `fusionner` (encadré) | relevé du 25 décembre 2026 | `git-merge-doc` (cause) |
| error: the branch 'page-horaires' is not fully merged | `fusionner` (encadré), `branches` (exemple 3) | relevé du 25 décembre 2026 | `git-branch-doc` (cause), `git-log-doc` (notation `main..branche`) |
| Committing is not possible because you have unmerged files | `conflits` (encadré) ; `needs merge` : `rebase` (exemple 3) | relevés du 25 décembre 2026 | `git-mergeconflicts` |
| error: cannot rebase: You have unstaged changes. | `rebase` (encadré) | relevé du 25 décembre 2026 | aucun (relevé seul, comme dans la leçon) |

Aucune sortie nouvelle : chaque message est recopié d'une leçon, où il a été relevé dans un pseudo-terminal (règle commune 1). Les corrections ne reprennent que des commandes montrées dans les leçons.

### Termes ajoutés ou modifiés dans `docs/glossaire.md`

- Ajoutés (section « Outils du développeur », ordre alphabétique) : cherry-pick (A), Conventional Commits (A, la convention), fast-forward (A), feature branch (A, la), marqueur de conflit (B ; forme plurielle « marqueurs de conflit (les) » ajoutée dans la colonne Terme, sinon `tableau_faits.py` signalait le gras pluriel de `conflits`), merge commit (A, « au moins deux parents »), merge conflict (A), message de commit (B), rebase (A, « ri-béïss »), stash (A), trunk (A, le), trunk-based development (A, le).
- Modifiés : branche (B, définition v2 du journal de `branches` : « pointeur léger et déplaçable… ») ; untracked (définition corrigée d'après Pro Git, « Enregistrer des modifications dans le dépôt » : « tout fichier de votre copie de travail qui n'appartenait pas à votre dernier instantané et n'a pas été indexé », et git-status : « ?? is used for untracked paths ») ; workflow (module 4.6 → 0.2, et « pour les branches, la règle commune d'une équipe » ajouté à la définition, comme dans la leçon `workflows-branches`).
- Définition de trunk-based development : « deux jours environ », comme la leçon corrigée (le journal proposait encore « au plus »).

### Harmonisation des leçons

- Éditeur des notes de git-scm.com/docs : « Git / Software Freedom Conservancy » dans les 8 leçons (24 notes). La note `git-relnotes-2-23` (raw.githubusercontent.com) garde « Git Project ».
- `git-init-doc` : titre « Git - git-init Documentation » dans `workflows-branches`, comme dans `fusionner` et comme le titre de la page lue.
- HEAD : absent de tous les `<Vocabulaire>` des leçons (déjà le cas).
- `contenu.py --lecon … --executer` : 0 bloquant, 0 alerte sur les 8 leçons après modification. `tableau_faits.py` : 0 terme hors glossaire sur les 8 leçons.

### Points ouverts pour le pilote

- Chaque leçon garde son propre `<Vocabulaire>` : à retirer à l'assemblage (le chapitre 6 assemblé n'en a qu'un, celui du cadre). `assembler()` de `produire.py` ne le fait pas.
- Longueur : assemblage d'essai (scratchpad, leçons sans leur Vocabulaire) à environ 19 400 mots hors code, au-dessus des 16 000 mots du guide (§ 2). Aucun contrôle automatique ne le signale (contenu.py : 0 bloquant, 0 alerte). 8 notions de près de 2 000 mots chacune dépassent mécaniquement la limite : décision du mainteneur.
- Deux identifiants différents pour une même page (sans contradiction) : `pro-git-fusions` / `pro-git-branches-bases`, `git-switch-doc` / `doc-git-switch`.

## Relecture élève du chapitre (étape 7) — 2026-12-25

Rapport : `relecture-eleve-chapitre-7.md` (0 bloquant, 3 gênants, 12 mineurs ; 14/14 mini-exercices).
- Points 1 à 14 : envoyés aux rédacteurs des leçons concernées (cherry-pick 1, 4, 9, 10, 13 ; messages-commit 2, 6, 11 ; workflows-branches 3, 12 ; conflits 5 ; rebase 7, 8 ; fusionner 14, sens des flèches aligné sur la leçon branches).
- Point 15 (« Erreurs fréquentes » répète les leçons) : en partie refusé. La consigne `consignes/chapitre.md` impose 3 à 6 encadrés `<Erreur>` avec le message exact, et la section sert de mémo à qui cherche un message sans relire la leçon (même forme qu'au chapitre 6). Ajout d'une ligne « À relire : leçon 7.x » à chaque encadré.
- Mini-exercices `branches-1` et `branches-2` « non comptés » : leurs solutions sont bien dans `<Solution>` comme les autres ; la relectrice lisait le fichier MDX brut. Pas de défaut.

## QCM chapitre 7 — 2026-12-26

Rédacteur : Claude Code (sous-agent). Consigne suivie : `outils/production/consignes/qcm.md`, `docs/guide-pedagogique.md` § 7. Matière : les 8 leçons et le cadre, lus dans le chapitre assemblé `00-fondations/02-outils/cours/07-les-branches.mdx` (identique aux `lecon.mdx`, hors front matter et Vocabulaire).

Fichier : `00-fondations/02-outils/qcm/07-les-branches.yaml` (module "0.2", chapitre 7, tirage 5, seuil 0.8, brouillon, 2026-12-26).

- **Questions** : 20, de `0.2-q086` à `0.2-q105`, toutes `unique`, 4 choix, objectif O5.
- **Par notion** : branches 3, fusionner 3, conflits 2, rebase 3, cherry-pick 2, stash 3, messages-commit 2, workflows-branches 2.
- **Difficulté** : niveau 1 : 6 ; niveau 2 : 10 ; niveau 3 : 4 (lecture de graphe `--graph`, hash après rebase, `main..catalogue` après cherry-pick, conflit au `stash pop`).
- **Position de la bonne réponse** : a 5, b 5, c 5, d 5.
- **Longueur** : la bonne réponse n'est le choix le plus long dans aucune question (0/20, compté par script).
- **Distracteurs** tirés des erreurs des leçons : `git branch` sans bascule, `merge main` depuis la branche (`Already up to date`), fast-forward contre merge commit, `-m` ignoré sans `--no-ff`, marqueur `HEAD` mal lu, `git add` oublié après résolution, rebase lancé dans le sens inversé, rebase d'une branche déjà partagée, `main..catalogue` qui liste encore le commit repris, `git stash` sans `-u` sur un fichier non suivi, `apply` contre `pop`, entrée gardée après un conflit de `pop`, ligne vide oubliée dans le message, `--amend` qui remplace le commit, branche longue, trajet d'un `hotfix-*`.
- Phrases des explications : 20 mots au plus (compté par script). Aucune occurrence de « commiter ».

Validation :

```text
$ python outils/qcm.py 00-fondations/02-outils/qcm/07-les-branches.yaml --valider
== QCM 0.2
  → RÉUSSI : 0 bloquant(s), 0 alerte(s)

$ python outils/qcm.py 00-fondations/02-outils --valider --rediges
== QCM 0.2
  ! alerte brouillon : 7/10 chapitres rédigés. Validation partielle.
  → RÉUSSI : 0 bloquant(s), 1 alerte(s)
```

Sans `--rediges`, la validation du module garde un bloquant `objectif-peu-evalue : O6 : 0 question(s)`, déjà présent : les chapitres 8 à 10 (O6) n'ont pas encore de QCM. Aucun identifiant en double dans `qcm/` (105 questions dans 7 fichiers).

## QCM chapitre 7 — corrections après relecture expert — 2026-12-26

Rapport : `audits/relecture-qcm-expert.md` (0 bloquant, 3 importants, 7 mineurs). Tous les points sont appliqués, aucun n'est refusé.

| Point | Question | Décision |
| --- | --- | --- |
| I1 | q090 c | Appliqué : « sur les mêmes lignes, ou des lignes voisines. Ici, les fichiers sont différents. » |
| I2 | q101 d | Appliqué : « Il manque `git add`, et ce second `pop` est de trop : il viserait une autre entrée, ou aucune. » |
| I3 | q091 c | Appliqué : « jamais » retiré ; « Ici, le rebase amène seulement `main` au bout de `page-galerie`. Il ne crée aucun merge commit. » |
| M1 | q087 d | Appliqué : « `main` et `page-commandes` partent de `f846a1e` » (nomme les branches, n'est pas le choix le plus long). |
| M2 | q097 d | Appliqué : « Ce rebase mettrait `main` au bout de `catalogue`. `main` recevrait donc le catalogue inachevé. » |
| M3 | q092 c | Appliqué : plus de prix de l'ancêtre ; « Les marqueurs montrent seulement les deux côtés : `HEAD` en haut, l'autre branche en bas. » |
| M4 | q104 d | Appliqué : « peut arriver sur `main`. Même à deux, il faut une règle. » |
| M5 | q103 c | Appliqué : texte « rien n'attend dans la staging area », explication « sans rien dans la staging area, seul le message change ». |
| M6 | q105 a, c, d | Appliqué : « hotfix » n'est plus un nom commun ; « une branche `hotfix-*` » partout (y compris l'explication juste de c, même défaut). Glossaire inchangé. |
| M7 | scénarios recopiés | Appliqué sur 4 questions (q086, q095, q099, q100), détails ci-dessous. q089, q096, q101 et q103 gardent leur scénario. |

Nouveaux scénarios (M7) :

- **q086** : Koffi est sur `page-contact` (et non sur `main`), crée `essai-logo` sans basculer, puis fait un commit sur `contact.md`. Bonne réponse : `page-contact`. Nouveau distracteur d : « `main`, la branche principale ».
- **q095** : nouveau graphe, relevé le 26 décembre 2026 avec Git 2.54.0 dans un dépôt jetable (scratchpad) : `main` (`bedd54e`, page équipe) et `traduction-ewe` (`c5e7613`, `2b7b31f`) partis de `6a3047b`. Après `git rebase main`, seuls les deux commits de `traduction-ewe` ont changé de hash (devenus `d5e29db` et `728c31a`). Les décorations `(HEAD -> main)` et `(traduction-ewe)` sont ajoutées à la main : la sortie, redirigée, n'en avait pas.
- **q099** : la question ne reprend plus l'encadré « No local changes to save ». Koffi a un fichier suivi modifié (`catalogue.md`) et un fichier non suivi (`temoignages.md`). Après `git stash push -m …` sans `-u`, que montre `git status -s` ? Bonne réponse : `?? temoignages.md` seul.
- **q100** : trois entrées et `git stash apply stash@{1}` (au lieu de deux entrées et `apply` sans nom). Bonne réponse : trois lignes, numérotées comme avant. Nouveau distracteur b : les numéros qui glissent.

Contrôles après corrections :

- `python outils/qcm.py 00-fondations/02-outils/qcm/07-les-branches.yaml --valider` : RÉUSSI, 0 bloquant, 0 alerte.
- `jsonschema` 4.26.0 est installé dans `~/.venvs/ai-engineer` : le schéma est bien contrôlé (et `jsonschema.validate` direct contre `templates/qcm.schema.json` : OK).
- Recompte par script : bonne réponse 5 fois en a, b, c, d ; jamais le choix le plus long (0/20) ; toutes les explications commencent par « Juste. » ou « Faux. » ; aucune phrase de plus de 20 mots ; aucune occurrence de « commiter ».
