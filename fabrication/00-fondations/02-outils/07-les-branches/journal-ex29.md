# Exercice 0.2-ex29 — Remettre une branche à jour et reprendre un seul commit

Dossier : `00-fondations/02-outils/exercices/29-rebase-et-cherry-pick/` ; objectif O5 ; difficulté 3.
Leçons entraînées : `rebase/lecon.mdx`, `cherry-pick/lecon.mdx`. Rédigé les 25 et 26 décembre 2026.

## Fonctions

- `rebase_on_main(repo_dir, branch)` : refuse `branch == "main"`, une branche absente, un fichier suivi
  modifié ou ajouté sans commit (les `??` ne bloquent pas), **avant** tout `git switch` ; se place sur
  `branch`, note `HEAD`, lance `git rebase main` ; en cas d'échec, `git rebase --abort` puis
  `ValueError` ; renvoie `{"old_tip", "new_tip", "replayed"}` (`replayed` = `git rev-list --count
  main..<branche>` après le rebase).
- `pick_commit(repo_dir, commit, target_branch, trace=False)` : refuse une branche ou un commit
  absents et un dossier pas propre, avant tout `git switch` ; se place sur `target_branch`,
  `git cherry-pick [-x] <hash complet>` ; en cas d'échec, `git cherry-pick --abort` puis `ValueError` ;
  renvoie le hash complet de `HEAD`.
- Le starter garde `_run_git` déjà écrit (stdout ou `ValueError`), comme ex26 ; l'énoncé le décrit.

## Ce que chaque test attrape

| Test | Erreur attrapée |
| --- | --- |
| `test_rebase_rejoue_la_branche_au_bout_de_main` (départ sur `main`) | `main` rebasée sur la branche (main réécrite) ; rebase lancé sans `git switch` (branche inchangée) ; fusion de `main` à la place du rebase (commit de fusion, parent) ; messages perdus ou dans le désordre ; anciens hash gardés ; `old_tip` lu après le rebase ; `new_tip` faux ; `replayed` faux ; mauvaise branche active à la fin |
| `test_rebase_depuis_une_autre_branche` (départ sur `brouillon`) | rebase de la branche courante au lieu de `branch` ; `replayed` constant (1 ici, 3 ailleurs) |
| `test_rebase_branche_deja_a_jour` | erreur levée à tort ; `replayed` calculé avant/après de façon incohérente |
| `test_rebase_en_conflit_est_annule` | conflit laissé en cours (`rebase-merge`, fichiers `U`, detached HEAD, marqueurs) ; branche non revenue à son bout d'origine ; `main` touchée |
| `test_rebase_refuse_main` | sens inversé accepté |
| `test_rebase_refuse_une_branche_inconnue` | branche créée au lieu d'un refus (`switch -c`) |
| `test_rebase_refuse_une_modification_non_enregistree` | vérification absente ou faite après le `switch` ; modification perdue |
| `test_rebase_refuse_un_fichier_ajoute_sans_commit` | vérification limitée au non-indexé (`git diff` seul) |
| `test_rebase_accepte_un_fichier_non_suivi` | vérification trop stricte (les `??` bloquent) |
| `test_pick_reprend_un_seul_commit_sur_main` (départ sur `galerie`) | pas de `switch` (commit repris sur la mauvaise branche) ; hash d'origine renvoyé au lieu du nouveau ; plus d'un commit ajouté ; fusion de la branche (`galerie.md` sur `main`) ; message changé ; `-x` mis sans `trace` ; fichier non suivi bloquant |
| `test_pick_avec_trace_ajoute_l_origine` (hash court) | `-x` ignoré (ligne `(cherry picked from commit <hash complet>)` absente) ; mauvaise cible ; message d'origine perdu |
| `test_pick_en_conflit_est_annule` | conflit laissé en cours (`CHERRY_PICK_HEAD`, fichiers `U`) ; branche cible déplacée |
| `test_pick_d_un_changement_deja_present` | cherry-pick vide laissé en cours (piège de la leçon) |
| `test_pick_refuse_une_branche_ou_un_commit_inconnus` | branche créée ; hash inexistant accepté |
| `test_pick_refuse_une_modification_non_enregistree` | vérification absente ou faite après le `switch` |

Les tests vérifient l'état du dépôt (`rev-parse`, `%P`, `rev-list`, `--diff-filter=U`, `status
--porcelain`, fichiers de `.git/`), jamais le texte des messages de Git. Isolation de la configuration
par une fixture `autouse` dans `test_exercice.py` ; `conftest.py` est identique au modèle.

## Choix

- `replayed` est défini comme le nombre de commits au-dessus de `main` **après** le rebase : sans
  ambiguïté même quand la branche est déjà à jour (Git ne rejoue alors rien, mais le compte reste 2).
- `pick_commit` résout le commit avec `git rev-parse --verify <commit>^{commit}` avant de bouger :
  sans `^{commit}`, un hash complet inexistant passe la vérification (essai du 26 décembre 2026,
  Git 2.54). L'énoncé donne la commande dans son tableau. Le test du commit inconnu n'exige pas que la
  branche courante reste la même, pour ne pas imposer cette syntaxe.
- Vérification « dossier propre » aussi dans `pick_commit` : la leçon cherry-pick la demande
  (« ton dossier de travail doit être propre »).
- `try` / `except ValueError` : enseigné au chapitre 14 du module 0.1, rappelé dans l'énoncé.

## Doutes

- Les commandes `rev-parse --verify`, `rev-list --count` et `status --porcelain` ne sont pas toutes
  enseignées dans le chapitre 7 ; l'énoncé les présente dans un tableau. À confirmer par la relecture
  élève.
- Durée : non mesurée dans de bonnes conditions. Pendant les essais, la machine de contrôle était
  saturée (load average entre 140 et 320, autres agents en parallèle) : un simple `git rev-parse`
  prenait 0,5 s, et les 15 tests ont pris 319 s. Il y a environ 600 appels Git en tout. Sur une
  machine au repos, cela fait sans doute moins de 15 s, mais c'est à mesurer avec `check.py --production`.

## Contrôles (26 décembre 2026)

- Solution : 15 tests réussis (`CHECK_TARGET=solution pytest tests`).
- Starter : échec propre sur `NotImplementedError("À toi de jouer : …")`.
- `ruff check` sur solution, starter et tests : aucune erreur.
- `check.py` (starter et solution) : arrêté par sa limite de 120 s, à cause de la charge de la machine.
- Mutants essayés à la main, tous tués : rebase de main sur la branche, pas de `switch`, `-x` ignoré,
  `rebase --abort` ou `cherry-pick --abort` retiré, ancien hash renvoyé, vérification du dossier
  propre faite après le `switch`.

## Allègement et correction par l'intégrateur — 2026-12-26

- `check.py --production` : 87,6 s (charge 4,4), limite 30 s. Chaque appel à Git coûte environ 0,1 s sur le Mac de contrôle.
- Les scènes `_rebase_scene` et `_pick_scene` sont construites une seule fois par session (fixture `templates`), puis copiées avec `shutil.copytree` pour chaque test (fixtures `rebase_scene` et `pick_scene`). Les hash restent identiques d'une copie à l'autre. Résultat : 22 s, 15 tests au vert sur la solution.
- Alerte `fuite-solution` : l'indice 3 donnait la ligne `for line in status.splitlines():`. Remplacé par une phrase qui décrit la démarche sans le code.
