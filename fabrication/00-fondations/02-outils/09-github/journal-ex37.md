# Exercice 0.2-ex37 — Préparer une contribution dans le clone d'un fork

Dossier : `00-fondations/02-outils/exercices/37-contribuer-par-fork/` ; objectif O6 ; difficulté 3.
Leçon entraînée : `fork-pr/lecon.mdx` (chapitre 9), exemple 2 surtout. Rédigé le 26 décembre 2026.

## Fonction

`prepare_contribution(repo_dir, branch, file_name, content, message, head_fork) -> dict[str, str]`,
dans cet ordre (8 appels à Git quand tout va bien) :

1. `branch == "main"` : `ValueError`, sans Git.
2. `git status --porcelain` non vide (fichiers non suivis compris) : `ValueError`.
3. `git branch --list <branch>` non vide : `ValueError`.
4. `git switch main`, `git pull`, `git switch -c <branch>` (gestes de l'exemple 2 de la leçon).
5. `(repo_path / file_name).write_text(content, encoding="utf-8")`, `git add <file_name>`,
   `git commit -m <message>`.
6. `git push -u origin <branch>`.
7. Renvoie `{"base": "main", "head_fork": head_fork, "compare": branch}`.

Le starter garde `_run_git` déjà écrit (comme ex29, ex33), décrit dans l'énoncé.

## Choix

- **Retour : un dictionnaire à trois clés**, calqué sur les trois menus du formulaire « compare across
  forks » de la leçon (« base branch », « head fork », « compare branch ») et sur la solution du
  mini-exercice `fork-pr-1`. La notation `<compte>:<branche>` n'est pas enseignée par la leçon : je
  ne l'ai pas prise. `head_fork` vient d'un argument, car l'URL de `origin` est un chemin local dans
  les tests et ne donne pas le nom du compte.
- **Working tree propre = `git status --porcelain` vide**, fichier non suivi compris, comme ex33 (la
  leçon montre `nothing to commit, working tree clean`). Ici, un test l'impose (`?? brouillon.txt`).
- **« La branche existe »** : seulement dans le clone (`git branch --list`). Une branche qui existe
  seulement sur le fork n'est pas testée (le push serait refusé, mais après le commit local).
- **`git pull` simple**, comme la leçon, pas `--ff-only` (réservé à ex38). Dans la scène, `main` n'a
  jamais de commit à lui : le pull avance toujours `main` sans commit de fusion.
- `file_name` est un fichier à la racine du dépôt (l'énoncé le dit) : pas de sous-dossier à créer.

## La scène des tests

Trois dépôts dans un même dossier, construits **une fois par session**, puis copiés ensemble
(`shutil.copytree`) pour chaque test :

- `koffi.git` : `git init --bare`, puis `git fast-import` (2 commits de Koffi, dates fixes) ;
- `fork.git` : `git clone --bare koffi.git fork.git` ; `fast-import` y ajoute la branche
  `page-prix-du-marche` (commit d'Aïcha) ;
- `aicha` : `git clone -c user.name=… -c user.email=… -c remote.upstream.url=../koffi.git fork.git
  aicha`, puis `remote.origin.url` mis à `../fork.git`, puis `git switch page-prix-du-marche`
  (branche locale créée avec son suivi, comme dans la leçon `branches-distantes`). HEAD reste dessus ;
- enfin `fast-import` ajoute au `main` du fork « Corrige l'adresse de la boutique » : le clone ne l'a
  pas encore (`origin/main` en retard), ce qui oblige à faire `git pull`.

**URL relatives** (`../fork.git`, `../koffi.git`) : chaque copie pousse dans sa propre copie du fork,
jamais dans le modèle de session (vérifié sur un prototype : la copie du fork reçoit la branche, le
fork d'origine non). La fonction lance toujours Git avec `cwd=` le clone, donc les chemins relatifs se
résolvent bien. `fast-import` remplace 3 `push` et 6 `add`/`commit` : un `push` local lance environ
6 processus (`receive-pack` par `sh`, `pack-objects`, `unpack-objects`, `rev-list`, `for-each-ref`).

Isolation : variables du chapitre 8, plus `GIT_TERMINAL_PROMPT=0` et `GIT_SSH_COMMAND=false`. Aucun
réseau, aucun `push --force`, aucun `rm -rf`, aucun `git clean`. Les seuls `push` vont vers le
`fork.git` ou le `koffi.git` de `tmp_path`.

L'état lu après chaque appel (`_state`, 4 appels à Git) : `git for-each-ref` avec
`%(upstream:short)` dans le clone, le fork et le dépôt de Koffi, `git status --porcelain`, et le
contenu de `.git/HEAD` (lu comme fichier). L'état de départ est calculé une fois, dans la fixture de
session. Une réussite ajoute un seul `git show --format=%P%x00%B%x00 --name-only <bout>` : parent,
message et liste des fichiers en une commande.

## Ce que chaque test attrape

| Test | Erreurs attrapées |
| --- | --- |
| `test_nouvelle_page_poussee_vers_le_fork` (départ sur `page-prix-du-marche`, `horaires.md` nouveau) | `git switch main` oublié (parent = bout de `page-prix-du-marche`, le « commit de trop » de la leçon) ; `git pull` oublié ou remplacé par `fetch` (parent = ancien `main`) ; commit fait sur `main` (le `main` du clone bouge) ; push vers `upstream` (le dépôt de Koffi change, la branche manque sur le fork) ; `-u` oublié (branche amont vide) ; mauvais message ; fichier absent du commit ou autre fichier dedans ; working tree sale à la fin ; retour faux |
| `test_modifier_un_fichier_depuis_main` (départ sur `main`, `prix.md` modifié, message sur 3 lignes, `head_fork` différent) | message coupé ou découpé en mots (comparaison de `%B` entier) ; `head_fork` codé en dur ; test d'existence par sous-chaîne (`page-prix` est le début de `page-prix-du-marche`) ; autre branche modifiée |
| `test_refuse_main` | `main` accepté. **Mutant équivalent**, voir plus bas |
| `test_refuse_une_branche_qui_existe` (`page-prix-du-marche`) | vérification absente : `switch main` et `pull` passent avant le refus de `switch -c` (HEAD et `origin/main` bougent) |
| `test_refuse_un_fichier_modifie` (`M marche.md`) | vérification absente ou faite après `git switch` / `git pull` ; modification perdue |
| `test_refuse_un_fichier_non_suivi` (`?? brouillon.txt`) | `git status --porcelain --untracked-files=no` ou `git diff --quiet` à la place de `status` |

Chaque refus vérifie : HEAD inchangé, toutes les branches du clone inchangées (`origin/main`
compris), fork et dépôt de Koffi inchangés, `git status --porcelain` identique, fichier non écrit.

## Mutants essayés à la main (26 décembre 2026)

Tués (13) : `switch main` retiré ; `pull` retiré ; `fetch` au lieu de `pull` ; `-u` retiré ; push vers
`upstream` ; `switch -c` retiré (commit sur `main`) ; `--untracked-files=no` ; vérification
d'existence retirée ; existence testée par sous-chaîne de `git branch` ; message remplacé ;
`"base": branch` ; `head_fork` codé en dur ; `pull` avant les vérifications.

Survivants, **équivalents** (notés plutôt que testés par le texte des messages) :
- **refus de `main` retiré** : `main` existe toujours dans le clone, donc `git branch --list main`
  lève la même `ValueError`, avant tout changement. Seul le texte du message diffère.
- **`main` poussé en plus de la branche** (`git push -u origin <branche> main`) : après `git pull`,
  le `main` local est déjà égal au `main` du fork ; le push de `main` ne change rien.

## Appels à Git et durée

- Une réussite de la fonction : 8 appels à Git (dont 1 `push`, environ 6 processus). Un refus : 0 à 2.
- Toute la session de tests (solution) : **61 appels à Git** de premier niveau (comptés avec un
  `git` intermédiaire dans le `PATH`), dont 2 `push` ; 12 pour la scène, 4 par lecture d'état.
- Durée de la solution : **28,4 s pour 6 tests**, sous une charge de 9,5 (`git version` seul :
  0,29 s, environ 3 fois la machine de contrôle au repos). Sous une charge de 14 : 30,7 s ; de 80 à
  120 : plus d'une minute. Estimation au repos (0,1 s par appel) : environ 10 s. À remesurer machine
  au repos avec `check.py --production`.
- Première version : un `push` et 4 `add`/`commit`/`push` de plus dans la scène, et un test de deux
  contributions à la suite (2 `push`) : 21 s sous une charge plus faible. Ce test faisait doublon avec
  le premier (départ sur une autre branche que `main`) : retiré.
- Starter : 6 échecs propres (`NotImplementedError("À toi de jouer : …")`), 11,7 s sous charge.
- `ruff check` sur `solution/`, `starter/` et `tests/` : aucun problème. Contrôles statiques de
  `check.py` lancés seuls (`assertions_sans_message`, `fuite_solution`, `documentation`, `secrets`) :
  rien à signaler.

## Doutes

- **Durée** : la marge sous 30 s dépend de la charge. Si `check.py --production` la trouve trop
  longue au repos, la piste est de lire l'état du dépôt de Koffi une seule fois par test (pas dans
  les refus), ou de fusionner les deux tests de réussite.
- **« dépôt nu »** : l'énoncé le définit en une phrase, conforme à l'entrée `dépôt nu (le)` de
  `docs/glossaire.md` (*bare repository*). La leçon `fork-pr` n'en parle pas : il ne sert qu'à
  expliquer la scène des tests, Awa n'en crée pas.
- L'énoncé renvoie au chapitre 13 du module 0.1 (« Les fichiers ») pour `.write_text()`.

## Correction après le contrôle de production (26 décembre 2026)

Le contrôle de l'intégrateur a passé, avec une alerte `tests-faibles` : 13 mutants sur 17 étaient
détectés. Deux survivants n'étaient pas équivalents : `check=False → True` dans `_run_git`, et le
`raise` de `_run_git` supprimé. Aucun test ne faisait vraiment échouer Git : une solution qui avalait
ses erreurs passait tout. Les deux autres survivants sont équivalents (`text=True → False`, car
`encoding` met déjà le mode texte ; refus de `main`, voir plus haut).

- **Test ajouté** : `test_push_refuse_par_le_fork`. Dans la copie de la scène, `fast-import` met sur
  `fork.git` une branche `page-galerie`, avec un commit d'Aïcha que le clone n'a pas. Le clone ne la
  voit donc pas (`git branch --list` est vide). `git pull` crée `origin/page-galerie`, `git switch -c`
  crée la branche locale depuis `main`, puis le fork refuse le push (pas une avance rapide). Le test
  attend une `ValueError` (sans regarder son texte), puis vérifie que la branche du fork n'a pas bougé.
  Au lieu de `pytest.raises`, il prend un `try` / `except ValueError` / `else: pytest.fail(…)`, qui
  fait la même chose : sans exception, Awa lit un message en français et non `DID NOT RAISE`
  (règle 5). Les autres refus du fichier font pareil.
- **ENONCE.md**, section « La contribution » : « Si Git refuse une commande (par exemple le push), la
  fonction lève `ValueError`. `_run_git` le fait déjà : laisse cette erreur remonter, sans `except`. »
- **indices.md**, indice 3 : une ligne pour dire de ne pas entourer `_run_git` d'un `try` / `except`.
- **Mutants revérifiés à la main** : `check=True` et `raise` de `_run_git` supprimé sont tués, par ce
  seul test. Les 6 autres tests passent sur ces mutants.
- **Durée** : 7 tests en 18,5 à 20,4 s sur ce poste (charge 3,7) ; le nouveau test prend environ 3,8 s
  (1 `fast-import`, 8 appels de la fonction, 2 `for-each-ref`). Au contrôle, la version à 6 tests
  prenait 12,5 s : il faut compter environ 15 s.
- Starter : 7 échecs propres. `ruff check` : aucun problème.

## Contrôle de production par l'intégrateur — 2026-12-26

**Premier passage** (charge ≈ 2,5) : 0 bloquant, 1 alerte `tests-faibles`, 13/17 (76 %). Deux survivants n'étaient pas équivalents :
- `check=False → True` (l. 20) ;
- `raise` de `_run_git` supprimé (l. 23).

Aucun test ne faisait vraiment échouer Git. Le rédacteur a ajouté `test_push_refuse_par_le_fork` (voir plus haut).

**Second passage** (charge ≈ 3,0) : 0 bloquant, 0 alerte. Solution au vert en 16,0 s, 39 Mo au plus. Mutants détectés : 15/17 (88 %). Les deux survivants sont équivalents :
- `text=True → False` ;
- `raise` du refus de `main` supprimé : `git branch --list main` trouve `main`, et la fonction lève la même `ValueError`.
