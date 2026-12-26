# Exercice 0.2-ex30 — Mettre son travail de côté avec git stash

Dossier : `00-fondations/02-outils/exercices/30-mettre-de-cote-avec-stash/` ; objectif O5 ; difficulté 2.
Leçon entraînée : `stash/lecon.mdx`. Rédigé les 25 et 26 décembre 2026.

## Fonctions

- `save_work(repo_dir, message, include_untracked=False)` : refuse un message vide ou fait
  d'espaces, **avant** de toucher au dépôt ; refuse s'il n'y a rien à mettre de côté (lignes de
  `git status --porcelain`, sans les `??` quand `include_untracked` vaut `False`) ;
  `git stash push [-u] -m <message>` ; renvoie le nombre d'entrées.
- `list_saved(repo_dir)` : lignes de `git stash list`, message gardé après le deuxième `": "`
  (`split(": ", 2)[2]`), dans l'ordre de Git (plus récente d'abord).
- `restore_work(repo_dir, index=0, keep=False)` : `ValueError` contenant « n'existe pas » si
  `index < 0` ou `index >= nombre d'entrées` ; `git stash apply` (keep) ou `pop` sur
  `stash@{index}` ; si Git échoue, `ValueError` contenant « gardée » (avec la liste des fichiers
  `--diff-filter=U`), sans rien supprimer ; renvoie le nombre d'entrées restantes.
- Le starter garde `_run_git` déjà écrit. Il renvoie le `CompletedProcess` sans lever d'erreur
  (différent de ex26), pour que l'apprenante lise elle-même `returncode` après `pop`/`apply`.

## Ce que chaque test attrape

| Test | Erreur attrapée |
| --- | --- |
| `test_save_work_met_de_cote_avec_le_message` | message ignoré (entrée `WIP on …`) ; push non lancé ; nombre renvoyé faux ou `None` ; travail resté dans `catalogue.md` |
| `test_save_work_compte_toutes_les_entrees` | nombre constant (1) ou compté avant le push |
| `test_save_work_sans_u_laisse_le_fichier_non_suivi` | `-u` toujours ajouté (défaut inversé) |
| `test_save_work_avec_u_range_le_fichier_non_suivi` | `-u` ignoré (fichier non suivi resté dans le dossier, `??` dans `status`) |
| `test_save_work_seulement_un_fichier_non_suivi` | `??` compté sans `-u` (pas d'erreur, aucune entrée) ; `??` jamais compté (refus à tort avec `-u`) |
| `test_save_work_rien_a_mettre_de_cote` | contrôle « rien à mettre de côté » absent (Git répond 0 sans créer d'entrée) |
| `test_save_work_message_vide` (`""`, `"   "`) | message non contrôlé, ou contrôlé après le push (travail rangé quand même) ; `strip()` oublié |
| `test_list_saved_pile_vide` | erreur ou liste non vide sur un stash vide |
| `test_list_saved_ordre_et_messages` (3 entrées, un message avec `" : "`) | ordre inversé ; préfixe `stash@{n}: On <branche>:` gardé ; message coupé au mauvais `": "` |
| `test_restore_work_par_defaut_pop_la_plus_recente` | `apply` au lieu de `pop` par défaut ; mauvaise entrée (index 1) ; nombre renvoyé faux |
| `test_restore_work_keep_garde_l_entree` | `pop` au lieu de `apply` quand `keep=True` |
| `test_restore_work_index_1` | index ignoré (toujours `stash@{0}`) ; décalage `index + 1` ; mauvaise entrée retirée |
| `test_restore_work_index_1_keep` | index ignoré avec `apply` ; `pop` au lieu d'`apply` |
| `test_restore_work_rend_le_fichier_non_suivi` | retour faux quand la pile devient vide |
| `test_restore_work_entree_inexistante` (`2`, `-1`) | borne `>` au lieu de `>=` ; négatif accepté ; contrôle absent (Git échoue, mais le message dit « gardée », pas « n'existe pas ») ; entrée appliquée quand même |
| `test_restore_work_pile_vide` | contrôle absent sur une pile vide |
| `test_restore_work_conflit_garde_l_entree` (`keep` False et True) | `ValueError` non levée après l'échec de Git ; `git stash drop` lancé après l'échec (entrée perdue) ; conflit effacé |

Les tests vérifient l'état du dépôt (`git stash list --format=%gs`, `--diff-filter=U`, contenu des
fichiers, présence du fichier non suivi), jamais le texte des messages de Git. Les deux mots
imposés (« n'existe pas », « gardée ») sont ceux des messages de la fonction, écrits dans l'énoncé.

## Choix faits

- **Vitesse.** Sur la machine de contrôle, chaque commande Git prend environ 0,18 s (Git x86_64).
  La première version des tests (un dépôt construit par test) lançait environ 200 commandes : 42 s.
  Les trois dépôts de départ (propre, deux entrées, conflit) sont maintenant construits une fois par
  session, puis copiés avec `shutil.copytree` (le stash est dans `refs/stash` et son reflog, copiés
  avec `.git/`). 78 commandes Git en tout.
- **Isolation.** Fixture de session `autouse` avec `pytest.MonkeyPatch.context()` :
  `GIT_CONFIG_GLOBAL` (fichier vide dans un dossier temporaire), `GIT_CONFIG_NOSYSTEM=1`,
  `GIT_PAGER=cat`, `GIT_EDITOR=true`, `LANG=C`, `LC_ALL=C`. Identité locale
  `Koffi Mensah <koffi@example.com>`. `conftest.py` est la copie exacte du modèle.
- **Conflit.** Reproduit le cas de la leçon (pommade : entrée à 1 650 FCFA, commit à 1 550 FCFA sur la
  même ligne). Avec `pop` comme avec `apply`, Git 2.54 échoue, garde l'entrée et laisse
  `catalogue.md` en conflit (`--diff-filter=U`) : vérifié par les tests sur la solution.
- **`list_saved`** renvoie le message seul, pas la ligne entière : c'est ce que l'apprenante a passé
  à `save_work`, et la leçon montre la forme `stash@{0}: On page-produits: <message>`.
- **`git status --porcelain`** n'est pas dans la leçon `stash`, mais il est déjà utilisé dans les
  exercices 22 à 25 ; l'énoncé rappelle que les non suivis commencent par `??`.

## Contrôles

- Starter : `python outils/check.py …/30-mettre-de-cote-avec-stash` : 20 tests en échec, chacun sur `NotImplementedError` avec son message « À toi de jouer » ; aucune erreur d'import.
- Solution : `CHECK_TARGET=solution pytest tests` : 20 passés (58,7 s sous une charge moyenne de 50 sur la machine de contrôle, voir les doutes).
- ruff : `ruff check solution starter tests` : aucun problème.
- Mutants faits à la main (sans `--production`) : 18 versions fausses écrites à la main et lancées avec `-x`, toutes attrapées : `-u` ignoré, `-u` toujours ajouté (`??` toujours filtré), message ignoré, message contrôlé après le push, contrôle « rien à mettre de côté » absent, `apply`/`pop` inversés, toujours `pop`, toujours `apply`, `stash@{index + 1}`, toujours `stash@{0}`, `drop` après l'échec, liste inversée, découpe au dernier `": "`, contrôle d'index absent, `>` au lieu de `>=`, négatifs acceptés, pas d'erreur quand Git échoue, nombre renvoyé décalé de 1.

## Doutes

- Durée : la machine de contrôle était très chargée (charge moyenne de 50 à 185, autres agents en parallèle) : 20 passés en 58,7 s, 42 s pour la première version à 200 commandes Git. Le temps sans charge n'a pas pu être mesuré. À relancer par l'intégrateur avec `--production` : si la limite de 30 s n'est pas tenue, il faudra réunir des tests (moins de copies de dépôts) ou retirer des cas paramétrés. Sous Linux natif (Awa, WSL), une commande Git prend en général bien moins de temps qu'ici (Git x86_64).
- `restore_work` traite **tout** échec de Git comme « entrée gardée ». C'est vrai pour un conflit et
  pour un refus (fichier local qui serait écrasé) : dans les deux cas, Git ne retire pas l'entrée
  (le refus a été vérifié à la main avec Git 2.54 le 26 décembre 2026 : code 1, entrée gardée). Le
  second cas n'est pas dans les tests.
