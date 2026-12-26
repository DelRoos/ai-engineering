# Relecture expert (étape 8) : QCM du chapitre 7 « Les branches » (0.2-q086 à 0.2-q105)

Fichier relu : `00-fondations/02-outils/qcm/07-les-branches.yaml`.
Relecture faite le 26 décembre 2026, avec Git 2.54.0 (macOS). Matière comparée : les huit `lecon.mdx` de `fabrication/00-fondations/02-outils/07-les-branches/`.

## Contrôles automatiques et vérifications

- `python outils/qcm.py 00-fondations/02-outils/qcm/07-les-branches.yaml --valider` : RÉUSSI, 0 bloquant. Une alerte : `jsonschema` n'est pas installé, donc le schéma n'a pas été vérifié.
- `python outils/qcm.py 00-fondations/02-outils --valider` : 1 bloquant, `O6 : 0 question(s)`. Ce bloquant vient du chapitre 9 (GitHub), qui n'est pas encore produit. Il ne concerne pas ce QCM.
- Bonne réponse : 5 fois en a, 5 en b, 5 en c, 5 en d. Elle n'est jamais le choix le plus long.
- Difficulté : 6 questions de niveau 1, 10 de niveau 2, 4 de niveau 3. Cela fait 30 / 50 / 20 %, comme le demande le guide (§ 7.1).
- Les explications et les énoncés ne dépassent jamais 20 mots par phrase (contrôle par script). Le mot « commiter » n'apparaît nulle part.
- Objectif et notion : les 20 questions déclarent O5 et une notion du chapitre 7 qui figure dans la fiche, avec au moins 2 questions par notion.
- Comportements rejoués avec Git 2.54.0 dans des dépôts jetables :
  - `git branch -d` sur la branche courante : `error: cannot delete branch … used by worktree` (q088 c) ;
  - `git merge main` depuis une branche qui contient déjà `main` : `Already up to date.` (q089) ;
  - `git merge -m "Fusion"` en fast-forward : `Fast-forward (no commit created; -m option ignored)` (q091 b) ;
  - `git rebase <branche>` depuis `main`, dans deux cas (q091 c, q097 d), détaillés plus bas ;
  - `git stash` sur un fichier non suivi seulement : `No local changes to save` (q099) ;
  - `git stash pop` avec conflit, puis `drop`, puis un nouveau `pop` (q101 d), détaillé plus bas ;
  - trois lignes sans ligne vide : un seul titre dans `git log --oneline` (q102).

## Les trois points signalés par le rédacteur

### q091 choix c (`git rebase page-galerie` depuis `main`, alors que personne n'a touché `main`)

Test : `main` est un ancêtre de `page-galerie`. Git répond `Successfully rebased and updated refs/heads/main.` Il amène simplement `main` au bout de `page-galerie`, comme un fast-forward. L'historique reste une seule ligne, sans merge commit.

**Verdict :** le choix est bien faux, et la conclusion de l'explication est juste. Mais le mot « jamais » est faux dans Git réel. `git rebase --rebase-merges` recrée des merge commits. La leçon dit plus prudemment : « Un rebase, lui, n'ajoute aucun commit de fusion ». Voir la correction I3.

### q097 choix d (`git switch main`, puis `git rebase catalogue`)

Test, deux cas :

- `main` n'a pas bougé (cas du dépôt de la leçon) : `main` est amené au bout de `catalogue`.
- `main` a un commit propre : Git rejoue ce commit au bout de `catalogue` (`Rebasing (1/1)`), et `main` contient alors toute la branche.

**Verdict :** « main recevrait toute la branche `catalogue` » est juste dans les deux cas, et le choix est bien faux. La première phrase, « Un rebase rejoue une série de commits », ne décrit pas ce qui se passe ici. Git ne rejoue pas les commits de `catalogue` : il place `main` au bout de `catalogue`, en rejouant seulement les commits propres à `main` s'il y en a. C'est une imprécision mineure (M2).

### q101 choix d (`git stash drop`, puis un nouveau `git stash pop`, après un pop en conflit)

Test, deux cas :

- Une seule entrée : `drop` la supprime (`Dropped refs/stash@{0} …`). Le `pop` suivant répond `No stash entries found.` Le fichier reste `UU`.
- Deux entrées : le `pop` suivant vise l'autre entrée (`autre`). Il échoue avec `catalogue.md: needs merge`, car le fichier n'a pas été marqué avec `git add`. L'entrée est gardée.

**Verdict :** « Le `pop` suivant viserait une autre entrée, ou aucune » est exact. Le choix est bien faux. En revanche, la première phrase de l'explication, « `drop` supprime l'entrée sans l'appliquer », met en cause le mauvais geste. Le `drop` fait aussi partie de la bonne réponse b, et l'entrée a déjà été appliquée dans le fichier. Ce qui manque, c'est le `git add`, et le second `pop` est de trop. Voir la correction I2.

## Corrections

### Bloquant

Aucun. Toutes les bonnes réponses sont justes dans Git 2.54 et cohérentes avec les leçons. Aucun distracteur n'est « aussi juste ».

### Important

- **I1. q090, choix c, explication.**
  Texte actuel : « Faux. Un conflit exige des changements sur les mêmes lignes. Ici, les deux commits touchent des fichiers différents. »
  Problème : la leçon « Résoudre un conflit » insiste sur le fait que des lignes qui se touchent suffisent pour un conflit (essai du 25 décembre 2026, et « À retenir »). Dire qu'il « exige » les mêmes lignes contredit cette nuance.
  Correction proposée : « Faux. Un conflit exige des changements sur les mêmes lignes, ou des lignes voisines. Ici, les fichiers sont différents. »

- **I2. q101, choix d, explication.**
  Texte actuel : « Faux. `drop` supprime l'entrée sans l'appliquer. Le `pop` suivant viserait une autre entrée, ou aucune. »
  Problème : l'explication fait du `drop` la faute, alors que la bonne réponse b finit justement par `git stash drop`. L'entrée est déjà appliquée dans le fichier. La vraie faute : il manque `git add`, et le second `pop` est de trop (vérifié : `needs merge` ou `No stash entries found`).
  Correction proposée : « Faux. Il manque `git add`, et ce second `pop` est de trop : il viserait une autre entrée, ou aucune. »

- **I3. q091, choix c, explication.**
  Texte actuel : « Faux. Un rebase ne crée jamais de merge commit. L'historique reste une seule ligne. »
  Problème : « jamais » est faux dans Git réel (`--rebase-merges`). La leçon dit « n'ajoute aucun commit de fusion », et l'explication peut décrire ce qui se passe ici (vérifié).
  Correction proposée : « Faux. Ici, le rebase amène seulement `main` au bout de `page-galerie`. Il ne crée aucun merge commit. »

### Mineur

- **M1. q087, choix d, texte.**
  Texte actuel : « Elles partent de `f846a1e` et ont chacune avancé ».
  Problème : « Elles » ne renvoie à rien dans l'énoncé (« Quelle phrase est juste ? »). La bonne réponse est aussi le seul choix sans nom de branche, ce qui la signale.
  Correction proposée : « `main` et `page-commandes` partent de `f846a1e` et ont avancé » (à raccourcir si besoin pour garder une longueur comparable).

- **M2. q097, choix d, explication.**
  Texte actuel : « Faux. Un rebase rejoue une série de commits. Ici, `main` recevrait toute la branche `catalogue`. »
  Problème : ici, Git ne rejoue pas les commits de `catalogue`. Il met `main` au bout de `catalogue` (vérifié).
  Correction proposée : « Faux. Ce rebase mettrait `main` au bout de `catalogue`. `main` recevrait donc le catalogue inachevé. »

- **M3. q092, choix c, explication.**
  Texte actuel : « … Dans l'ancêtre commun, le prix était encore 2 500 FCFA le kilo. »
  Problème : l'énoncé ne donne pas l'ancêtre commun. L'apprenante ne peut le vérifier que si elle se souvient du scénario de la leçon.
  Correction proposée : « Faux. Les marqueurs montrent seulement les deux côtés : `HEAD` en haut, l'autre branche en bas. »

- **M4. q104, choix d, explication.**
  Texte actuel : « Faux. Sans règle commune, une page inachevée arrive sur `main`. Garde ce réflexe même seul. »
  Problèmes : « arrive » est trop affirmatif, et « ce réflexe » ne renvoie à rien dans la question.
  Correction proposée : « Faux. Sans règle commune, une page inachevée peut arriver sur `main`. Même à deux, il faut une règle. »

- **M5. q103, choix c, texte et explication.**
  Texte actuel : « Git refuse, car la staging area est vide » / « Avec une staging area vide, Git accepte : seul le message change. »
  Problème : la staging area n'est pas « vide » : elle contient la version du dernier commit. La leçon dit « Si rien n'y attend » (même si son mini-exercice emploie aussi « vide »).
  Correction proposée : « Git refuse, car rien n'attend dans la staging area » / « Faux. Git accepte : sans rien dans la staging area, seul le message change. »

- **M6. q105, explications des choix a et d.**
  Texte actuel : « Un hotfix corrige la version en production. » / « Le hotfix part de la version en production, `main`. »
  Problème : « hotfix » est employé comme nom commun. Ce terme n'est pas dans `docs/glossaire.md`, et la leçon ne l'emploie que dans le nom de branche `hotfix-*` (« correction urgente »).
  Correction proposée : écrire « Une branche `hotfix-*` corrige… », ou ajouter « hotfix (le) » au glossaire.

- **M7. Plusieurs questions, scénarios repris presque mot pour mot des leçons.**
  - q086 reprend le mini-exercice branches-1 ;
  - q100 reprend le mini-exercice stash-1 (seule Aïcha devient Koffi) ;
  - q096 reprend rebase-2, question 3 ;
  - q103 reprend messages-commit-2 ;
  - q089, q099 et q101 reprennent les encadrés Erreur ;
  - q095 reprend le graphe de l'exemple 2 de la leçon rebase.
  Problème : `outils/production/consignes/qcm.md` demande de tester la compréhension, pas la mémoire. L'apprenante peut répondre par souvenir du scénario. Ce n'est pas faux, mais c'est moins solide.
  Correction proposée : changer les données dans 2 ou 3 de ces questions (autre nombre d'entrées dans q100, par exemple trois ; autre fichier ou branche dans q099 et q086).

## Faits non vérifiés

- Le schéma JSON du QCM n'a pas été contrôlé, car `jsonschema` n'est pas installé.
- Le texte exact de `error: Committing is not possible because you have unmerged files.` (q093) n'a pas été rejoué. Il vient de la sortie relevée dans la leçon « Résoudre un conflit » (25 décembre 2026).
- Les hash et sorties des énoncés (q087, q090, q095, q097, q098, q102) n'ont pas été recalculés. Ils correspondent aux sorties relevées dans les leçons ; seuls les comportements ont été rejoués.
