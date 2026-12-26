# Exercice 0.2-ex28 — Résoudre un conflit de fusion

Rédacteur : Claude Code (sous-agent), 25-26 décembre 2026. Consignes suivies : `consignes-exercices.md`, `outils/production/consignes/exercice.md`. Leçons entraînées : `conflits` (contexte : `fusionner`).

Dossier : `00-fondations/02-outils/exercices/28-resoudre-un-conflit/` ; objectif O5 ; difficulté 3.

## Fonctions

| Fonction | Ce qu'elle fait | Commandes (toutes vues dans le cours, sauf mention) |
| --- | --- | --- |
| `merge_and_list_conflicts(repo_dir, branch)` | Fusionne dans la branche courante, renvoie la liste triée des fichiers `UU` (`[]` si la fusion passe). `ValueError` si `git merge` échoue sans laisser de conflit (branche inexistante, par exemple). | `git merge --no-edit` (`--no-edit` vu pour `git revert` au chapitre 6, donné dans l'énoncé), `git status -s` (codes `UU` : leçon `conflits`) |
| `resolve_file(repo_dir, path, final_text)` | Refuse un fichier hors conflit et un texte dont une ligne commence par un marqueur ; écrit le texte puis `git add`. | `git add` |
| `finish_merge(repo_dir, message)` | Refuse sans fusion en cours ou s'il reste un conflit ; `git commit -m` ; renvoie le hash complet. | `git commit -m`, `git log -1 --format=%H` (`--format` vu au chapitre 6) |
| `abort_merge(repo_dir)` | Refuse sans fusion en cours ; `git merge --abort`. | `git merge --abort` |

Le starter donne deux fonctions d'aide déjà écrites (règle 8) : `_run_git` (renvoie le `CompletedProcess` sans lever d'erreur, car un conflit fait échouer `git merge`) et `_merge_in_progress` (présence de `.git/MERGE_HEAD`). Le cours nomme le repère `MERGE_HEAD` mais pas son fichier : l'énoncé le dit et l'aide le code, pour ne rien exiger qui ne soit enseigné.

## Ce que chaque test attrape

Les tests construisent **une seule fois** un dépôt modèle (fixture de session) : un commit de départ, trois branches de Koffi parties de ce commit (`marche-mercredi` sans conflit, `huile-bouteille` avec un conflit sur `catalogue.md`, `grand-changement` avec deux conflits), puis le commit d'Aïcha sur `main`. Chaque test en copie une version neuve (`shutil.copytree`). Valeurs différentes de l'énoncé (huile à 3 000 / 3 200 FCFA, savon noir, jour de marché).

| Test | Attrape |
| --- | --- |
| `test_fusion_sans_conflit_renvoie_une_liste_vide_et_fusionne` | retour non vide ; « liste vide » sans fusion réelle ; fusion dans le mauvais sens (parents de `main` = ancien `main` puis branche, dans cet ordre) ; contenu fusionné absent |
| `test_conflit_renvoie_le_fichier_en_conflit` | fichier fusionné sans problème mis dans la liste ; fusion abandonnée ou commit fait dans la fonction (`MERGE_HEAD` absent, `HEAD` qui bouge) ; branche de Koffi modifiée ; fusion pas vraiment lancée (marqueurs absents) |
| `test_deux_conflits_sont_tous_listes_et_tries` | un seul conflit gardé ; codes `UU` mal lus |
| `test_branche_inexistante_leve_value_error` | absence de `ValueError` ; effet de bord sur `main` |
| `test_resolve_file_ecrit_le_texte_et_fait_git_add` | `git add` oublié (fichier encore `UU`) ; `git add` **avant** l'écriture (la staging area, lue avec `git show :catalogue.md`, garde les marqueurs) ; texte écrit différent |
| `test_resolve_file_refuse_un_marqueur_oublie` | marqueurs laissés, pour chacun des trois marqueurs, placés au milieu du texte (attrape la vérification de la seule première ligne ou du seul début du texte) ; fichier marqué résolu malgré le refus |
| `test_resolve_file_refuse_un_fichier_hors_conflit` | fichier fusionné sans conflit écrasé ; fichier inexistant créé |
| `test_finish_merge_cree_un_commit_de_fusion_a_deux_parents` | merge commit sans deux parents (`%P` = ancien `main` puis branche) ; hash court ou faux ; message ignoré ; fusion non terminée |
| `test_finish_merge_refuse_s_il_reste_un_conflit` | commit fait alors qu'un autre fichier reste en conflit, y compris avec un `git add -A` caché ; fusion sortie de sa pause |
| `test_finish_merge_refuse_sans_fusion_en_cours` | commit ordinaire créé alors qu'aucune fusion n'est en cours (un changement est prêt dans la staging area, donc `git commit` réussirait) |
| `test_abort_merge_remet_main_dans_l_etat_d_avant` | abandon qui ne remet pas `main` sur son ancien commit (abandon par commit, par exemple) ; `MERGE_HEAD` resté ; dépôt sale ; fichiers (y compris celui déjà passé à `resolve_file` et celui fusionné sans conflit) pas remis à leur version d'avant |
| `test_abort_merge_refuse_sans_fusion_en_cours` | absence de `ValueError` |

Isolation : fixture `autouse` (et `MonkeyPatch.context()` pour la fixture de session) qui pose `GIT_CONFIG_GLOBAL` (fichier vide), `GIT_CONFIG_NOSYSTEM=1`, `GIT_PAGER=cat`, `GIT_EDITOR=true`, `LANG=C`, `LC_ALL=C`. Identité locale `Aïcha Diallo <aicha@example.com>`, écrite dans `.git/config` pour économiser deux appels à Git. `conftest.py` est la copie exacte du modèle.

Aucun test ne lit le texte des messages de Git : seulement `rev-parse`, `log --format=%H%n%P%n%s`, `status -s`, `show :fichier`, la présence de `.git/MERGE_HEAD` et le contenu des fichiers.

## Choix

- Fusion dans la **branche courante** (les tests sont toujours sur `main`), comme le cours l'enseigne (« place-toi sur la branche qui reçoit »), plutôt qu'un `git switch main` caché dans la fonction.
- `UNMERGED_CODES` de la solution couvre tous les codes de conflit de `git status -s` ; l'énoncé ne parle que de `UU`, le seul que le cours montre et le seul que les tests produisent.
- `final_text` : seuls les marqueurs **en début de ligne** sont refusés, comme dans la consigne de l'intégrateur. L'énoncé le dit.
- Le hash renvoyé est complet (`%H`), pour que le test compare à `git rev-parse HEAD`.
- Temps : la machine de contrôle était très chargée pendant la rédaction (charge moyenne 137 à 167, un `git --version` à 0,4 s). Pour cette raison, le dépôt modèle est construit une fois et copié, et les trois marqueurs sont testés dans un seul test.

## Contrôles

Lancés le 26 décembre 2026, Git 2.54.0, machine de contrôle (macOS) très chargée par d'autres agents (charge moyenne 100 à 480).

- Starter : `python outils/check.py …/28-resoudre-un-conflit` → 12 tests en échec, chacun sur le `NotImplementedError` « À toi de jouer : … ». Échec propre.
- Solution : `CHECK_TARGET=solution python -m pytest tests -q` → 12 passés.
- `ruff check` sur `solution/`, `starter/`, `tests/` → aucun problème (`ruff format` appliqué à `tests/test_exercice.py`).
- Durée : 71 appels à Git pour tout le fichier de tests (compté avec un faux `git` qui note chaque appel). Durée mesurée : 25 à 212 s, mais un simple `git --version` prenait de 0,13 à 1,2 s selon la charge. À la machine au repos (13 ms par appel environ), il faut s'attendre à quelques secondes. **À remesurer par l'intégrateur** avec `--production`.
- Mutants écrits à la main (script dans le scratchpad, non gardé), lancés avec `-x` : 15 mutants, 14 tués : `git add` oublié, marqueurs non vérifiés, seule la première ligne vérifiée, `git add` avant l'écriture, commit malgré un conflit (`git add -A` caché), merge commit à un seul parent (`MERGE_HEAD` effacé), `finish_merge` sans vérifier la fusion, abandon par commit, `abort_merge` sans refus, fusion dans le sens inverse, liste toujours vide, erreur levée sur un conflit, fichier hors conflit accepté, hash court. Le survivant, « branche non vérifiée avec `git branch --list` », était équivalent : sans cette vérification, `git merge` échoue sans conflit et la `ValueError` part quand même. J'ai donc retiré la vérification de la solution et de l'énoncé : une commande de moins à apprendre, même comportement.

## Doutes

- **Durée** : non mesurée sur une machine au repos (voir plus haut).
- **`_merge_in_progress` est donné** : le cours nomme `MERGE_HEAD` mais ne dit pas qu'il s'agit du fichier `.git/MERGE_HEAD`. L'énoncé le dit. Il reste à voir si l'intégrateur préfère faire écrire ce test à l'apprenante.
- **Noms de fichiers avec accents ou espaces** : `git status -s` les met entre guillemets (`core.quotePath`), et `line[3:]` garderait les guillemets. Les tests n'utilisent que des noms ASCII, et l'énoncé n'en parle pas, pour ne pas alourdir. Dans un vrai dépôt, `resolve_file("é.md", …)` serait refusé.
- **`=======` en début de ligne** : un titre Markdown souligné par `=======` serait refusé à tort. C'est la règle de la consigne ; les fichiers du fil rouge utilisent des titres `#`.
- **Indice 3** : il donne le squelette de `resolve_file`, avec des trous. `fuite_solution` relevait une ligne commune (`write_text`) ; je l'ai remplacée par un commentaire. Il faut relancer `--production` pour confirmer qu'il ne reste aucune alerte.

## Renforcement par l'intégrateur — 2026-12-26

- `check.py --production` : 36/40 mutants détectés. Survivants : suppression des `raise` aux lignes 85, 89, 96 et 99 de `solution/exercice.py`.
- Ligne 89 (échec de `git commit`) : vrai trou. Ajout de la règle « Si `git commit` échoue, lève une `ValueError` » dans `ENONCE.md`, et du test `test_finish_merge_refuse_un_message_vide` (`git commit -m ""` échoue : « Aborting commit due to empty commit message », Git 2.54, relevé le 2026-12-26).
- Lignes 85, 96 et 99 : mutants équivalents. Sans ces `raise`, Git échoue lui-même juste après (commit refusé s'il reste un conflit, `merge --abort` refusé sans fusion), et le `raise` suivant lève la même `ValueError`. L'état du dépôt est identique. Les tuer obligerait à tester le texte du message, ce que l'énoncé laisse libre.
