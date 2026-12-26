# Exercice 0.2-ex27 — Une branche pour la page, puis retour dans main

Dossier : `00-fondations/02-outils/exercices/27-branches-et-fusion/` ; objectif O5 ; difficulté 2.
Leçons entraînées : `branches/lecon.mdx`, `fusionner/lecon.mdx`. Rédigé les 25 et 26 décembre 2026.

## Fonctions

- `start_feature(repo_dir, name)` : dépôt (dossier `.git`), nom non vide sans espace, nom déjà pris
  refusé **avant** toute commande ; `git switch -c <name>` ; renvoie `git branch --show-current`.
- `merge_into_main(repo_dir, branch, no_ff=False)` : refuse `main`, une branche absente et une branche
  sans commit absent de `main` (`git rev-list --count main..<branch>` = 0, sinon Git dirait
  « Already up to date » et le type serait indécidable) ; `git switch main`, puis
  `git merge [--no-ff] <branch> -m "Fusion de la branche <branch>"` ; lit `git log -1 --format="%H %P" main` ;
  renvoie `{"merge_type", "main_hash", "parent_count"}`, le type déduit du nombre de parents.
- `delete_merged_branch(repo_dir, branch)` : refuse `main`, une branche absente, la branche courante et
  une branche avec au moins un commit absent de `main` ; `git branch -d` (jamais `-D`) ; si Git refuse
  quand même, la `ValueError` de `_run_git` passe ; renvoie la liste triée des branches.
- Le starter garde `_run_git` déjà écrit, comme ex26 ; l'énoncé le décrit.

## Ce que chaque test attrape

| Test | Erreur attrapée |
| --- | --- |
| `test_start_feature_cree_la_branche_et_bascule_dessus` | `git branch` sans bascule ; valeur renvoyée fausse ; branche créée ailleurs que sur le commit courant ; `main` déplacée |
| `test_start_feature_part_du_commit_courant` | branche créée depuis `main` au lieu du commit courant |
| `test_start_feature_refuse_une_branche_qui_existe` | doublon accepté ou basculé dessus (`git switch` sur la branche existante) ; `main` acceptée comme nouveau nom |
| `test_start_feature_refuse_un_nom_invalide` (4 cas) | nom vide, blanc, avec espace, avec retour à la ligne |
| `test_start_feature_refuse_un_dossier_sans_depot` | vérification du dépôt absente |
| `test_merge_fast_forward_quand_main_na_pas_bouge` (appel depuis la branche) | fusion dans le mauvais sens (pas de `git switch main`) ; `--no-ff` toujours ajouté ; `merge_type`, `parent_count`, `main_hash` faux ; commit en trop |
| `test_merge_no_ff_cree_un_merge_commit` | `--no-ff` ignoré ; ordre des parents ; message `-m` absent ou différent ; branche ramenée modifiée |
| `test_merge_commit_quand_les_deux_branches_ont_avance` (appel depuis la branche) | sens inversé (merge commit sur la branche, `main` immobile) ; type déduit de `no_ff` au lieu des parents |
| `test_merge_refuse_les_cas_impossibles` | `main` fusionnée dans elle-même ; branche absente ; branche déjà intégrée (« Already up to date ») acceptée ; dossier sans dépôt |
| `test_delete_supprime_une_branche_fusionnee` | suppression absente ; liste non triée, ou qui garde la branche supprimée |
| `test_delete_refuse_une_branche_non_fusionnee` | `-D` sans vérification |
| `test_delete_refuse_une_branche_absente_de_main_meme_si_git_accepterait` | vérification `main..branch` absente (`-d` compare avec la branche courante, qui contient ici la branche) |
| `test_delete_laisse_git_refuser_avec_d` | `-D` avec vérification : la branche est dans `main` mais pas dans la branche courante, `-d` refuse et `-D` supprimerait |
| `test_delete_refuse_main_la_branche_courante_et_une_branche_absente` | `main` supprimée depuis une autre branche (là, `git branch -d main` réussirait) ; branche courante ; branche absente |

## Choix

- Isolation de Git : fixture de session `autouse` avec `pytest.MonkeyPatch.context()` (config globale
  vide, `GIT_CONFIG_NOSYSTEM`, `GIT_PAGER=cat`, `GIT_EDITOR=true`, `LANG=C`, `LC_ALL=C`). `conftest.py`
  est la copie exacte du modèle.
- Vitesse : chaque appel `git` coûte environ 0,1 s sur la machine de contrôle (Git Homebrew dans
  `/usr/local`). Le dépôt de départ (2 commits) est construit une fois par session puis copié avec
  `shutil.copytree` ; les vérifications des tests lisent `.git/HEAD` et `.git/refs/heads/` (fichiers
  montrés dans la leçon `branches`), avec repli sur Git si les refs sont empaquetées. 98 appels Git au
  total.
- Commandes non vues dans les leçons, données dans l'énoncé : `git rev-list --count main..x` (avec
  l'alternative vue `git log --oneline main..x`), `%H` et `%P` de `--format`, le format de sortie de
  `git branch`. `git branch --show-current` est vu au chapitre 6.
- Aucun test ne dépend du texte des messages de Git ; aucun conflit (exercice suivant).

## Contrôles (26 décembre 2026)

- `ruff check` sur `solution/`, `starter/`, `tests/` : vert.
- `check.py` (starter) : 17 échecs propres, tous par `NotImplementedError` « À toi de jouer ».
- `check.py --cible solution` : 17 tests au vert en 65,8 s **sous une charge machine de 260** (autres
  agents en parallèle) ; 28,5 s mesurées plus tôt avec une charge plus faible et plus d'appels Git.
  À remesurer au calme par l'intégrateur (`--production`).

## Mutants vérifiés à la main

15 mutants écrits à la main (script hors dépôt), lancés avec `pytest -x` sur la solution :

- **Tués (12)** : fusion dans le mauvais sens (pas de `git switch main`) ; `--no-ff` ignoré ; `--no-ff`
  toujours ajouté ; type déduit de `no_ff` ; `-D` avec la vérification `main..branch` ; `-D` sans elle ;
  `-d` sans elle ; fusion sans `-m` ; `git branch` sans bascule ; refus de `main` retiré dans
  `delete_merged_branch` ; refus « déjà intégrée » retiré dans `merge_into_main` ; liste non triée.
- **Survivants équivalents (3)** : `start_feature` qui renvoie `name` au lieu de relire Git (après un
  `git switch -c` réussi, c'est le même nom) ; refus de la branche courante retiré (Git refuse lui-même
  de supprimer la branche courante) ; refus du doublon retiré (`git switch -c` refuse lui-même un nom
  pris, sans changer de branche). Aucun test ne peut les distinguer par l'état du dépôt.

## Doutes

- Durée : voir ci-dessus ; si `--production` mesure plus de 30 s au calme, réduire encore les appels
  Git côté solution (`_list_branches` appelé deux fois dans `delete_merged_branch`).
- Les 3 mutants équivalents ci-dessus remonteront sans doute comme survivants dans `--production` :
  ils ne changent rien d'observable, car Git fait lui-même ces refus.

## Renforcement par l'intégrateur — 2026-12-26

- `check.py --production` à faible charge (1,8) : 10,3 s, 42 Mo, 32/40 mutants détectés. Le 40/40 du passage précédent, sous une charge de 116, venait de délais dépassés, pas des tests.
- Ligne 34 (`raise` si pas de dossier `.git`) : vrai trou. Dans un sous-dossier d'un dépôt, Git remonte au dépôt parent et y crée la branche. Ajout de `test_start_feature_refuse_un_sous_dossier_du_depot` (l'énoncé, l. 29, demande déjà un dossier `.git` dans `repo_dir`). Vérifié : le test échoue sur ce mutant et passe sur la solution.
- Mutants équivalents : ligne 25 (`or` → `and` : seul le texte du message change), lignes 41, 69 et 81 (sans ces `raise`, Git refuse lui-même juste après, ou le contrôle suivant lève la même `ValueError`, sans changer l'état du dépôt).
