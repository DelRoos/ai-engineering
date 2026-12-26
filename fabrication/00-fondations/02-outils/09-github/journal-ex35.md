# Exercice 0.2-ex35 — Publier son dépôt : URL SSH et premier push

Dossier : `00-fondations/02-outils/exercices/35-publier-son-depot/` ; objectif O6 ; difficulté 2.
Leçons entraînées : `github/lecon.mdx` (push et pull) et `cle-ssh/lecon.mdx` (chapitre 9).
Rédigé le 26 décembre 2026, d'après `consignes-exercices.md` du chapitre 9 (et du chapitre 8).

## Fonctions

`https_to_ssh(url) -> str`, pur Python :

1. `url.startswith(HTTPS_PREFIX)` (`"https://github.com/"`, avec le `/`), sinon `ValueError`.
2. Suite de l'URL par découpage, puis `.removesuffix("/")` et ensuite `.removesuffix(".git")` (l'ordre
   accepte `….git/`).
3. `.split("/")` : exactement 2 morceaux, aucun vide, sinon `ValueError`.
4. Chaque caractère dans `ALLOWED` (lettres ASCII, chiffres, `-`, `_`, `.`), sinon `ValueError`.
5. `git@github.com:<compte>/<depot>.git`, casse gardée.

**Choix : une URL déjà en SSH est refusée** (`ValueError`), comme toute URL qui ne commence pas par
`https://github.com/`. Raison : une seule règle simple (« la fonction convertit, elle ne recopie
pas »), et le refus tue le mutant qui renvoie l'entrée telle quelle. L'énoncé le dit en gras.

`publish_repo(repo_dir, url) -> str` :

1. `git rev-parse --verify refs/heads/main` (sans commit : `ValueError`, avant toute modification).
2. `git remote` → liste ; si `origin` y est : `git remote get-url origin`, `ValueError` si l'URL
   diffère (rien n'est modifié) ; sinon `git remote add origin <url>`.
3. `git push -u origin main` ; le refus de Git remonte en `ValueError` par `_run_git`, sans `except`.
4. Renvoie `url` (l'URL d'`origin`).

Le starter garde `_run_git` et les trois constantes (`HTTPS_PREFIX`, `SSH_PREFIX`, `ALLOWED`),
décrits dans l'énoncé. `git remote`, `git remote get-url`, `git rev-parse --verify refs/heads/main` et
`main@{upstream}` ne sont pas tous dans la leçon : l'énoncé les donne dans un tableau.
`.removesuffix()` n'est pas dans le module 0.1 : l'énoncé l'explique (ruff, règle FURB188, refuse
la forme `endswith` + découpage dans la solution). `startswith`/`endswith` : chapitre 3 du
module 0.1 ; découpage : chapitre 6 (« slicing » sur listes et chaînes), vérifiés par `grep`.

## La scène des tests

Construite **une fois par session**, puis copiée (`shutil.copytree`) :
- `kara-boutique` : 3 commits sur `main` et `page-prix` (1 commit), en un seul `git fast-import`,
  identité locale Aïcha Diallo, dates fixes ; HEAD sur `main` (`checkout -f`, dépôt temporaire) ;
- `github-vide.git` : `git init --bare -b main`, vide (dépôt GitHub créé sans README) ;
- `github-readme.git` : dépôt nu avec son propre commit « Initial commit » (créé avec un README),
  historique sans lien avec `kara-boutique`.
- `receive.autogc = false` écrit dans la config des deux dépôts nus (pas de `git maintenance` après
  chaque push) ; `GIT_CONFIG_GLOBAL` reste un fichier vide.

Isolation : variables du chapitre 8, plus `GIT_TERMINAL_PROMPT=0` et `GIT_SSH_COMMAND=false`. Aucune
URL `github.com` n'est passée à Git ; les seuls push vont vers des dépôts nus de `tmp_path`.
État vérifié, jamais le texte de Git : `git config --get-regexp ^remote\..*\.url$` (noms et URL des
remotes), `git rev-parse --abbrev-ref main@{upstream}` (`origin/main` ou erreur),
`git for-each-ref refs/heads` du dépôt nu (branches et hash), `git branch --show-current`.

## Ce que chaque test attrape

| Test | Erreur attrapée |
| --- | --- |
| `test_https_devient_ssh` (7 cas) | `.git` doublé ; `/` final gardé ; `….git/` (ordre des retraits) ; `.replace(".git", "")` (`kara.github.io`) ; noms avec `-`, `_`, `.` ; minuscules forcées |
| `test_url_refusee` (14 cas) | `http://` ; autre hôte ; `github.com.example.org` (test de l'hôte par `in` ou préfixe sans `/`) ; SSH renvoyée telle quelle ; dépôt ou compte manquant ou vide ; `/.git` ; plus de deux parties (`tree/main`) ; espace, `?`, `é` (`isalnum` accepte `é`) ; texte vide |
| `test_premier_push_vers_un_depot_vide` | push sans `-u` ; remote mal nommé ; mauvais retour ; push de toutes les branches |
| `test_publie_main_meme_depuis_une_autre_branche` (HEAD sur `page-prix`) | `push origin HEAD` (le dépôt nu recevrait `page-prix`) ; `checkout main` avant le push |
| `test_un_autre_remote_ne_gene_pas` (`upstream` existe) | « un remote existe » au lieu de « `origin` existe » ; comparaison avec le premier remote ; push vers `upstream` |
| `test_origin_deja_la_avec_la_meme_url` | refus systématique quand `origin` existe ; `remote add` relancé (Git refuse) |
| `test_origin_avec_une_autre_url` | URL non vérifiée (push vers l'autre dépôt) ; `set-url` avant ou à la place du refus ; branche amont réglée |
| `test_push_refuse_par_git` (dépôt nu avec README) | erreur du push avalée (`except`) ; `--force` (le commit du dépôt nu disparaîtrait) ; `main` local déplacé |
| `test_depot_sans_commit` | vérification de `main` absente (`origin` serait ajouté avant l'échec du push) |

## Mutants essayés à la main (26 décembre 2026)

Script hors du dépôt (copie de l'exercice dans le dossier temporaire de la session), 28 mutants,
**tous tués** : push sans `-u` ; remote `github` (ajout seul, ou ajout et push) ; URL non vérifiée ;
`set-url` puis refus ; `set-url` sans refus ; `push origin HEAD` ; `push -u --all origin` ;
vérification de `main` retirée ; `checkout main` avant le push ; erreur du push avalée ; `origin`
toujours refusé ; premier remote au lieu d'`origin` ; `return None` ; hôte testé par `in` ;
préfixe sans `/` ; `.replace(".git", "")` ; `/` final non retiré ; `.git` retiré avant le `/` ;
`.git` non retiré ; caractères non vérifiés ; `isalnum()` ; SSH renvoyée telle quelle ; morceaux
vides acceptés ; morceaux en trop coupés ; minuscules ; `http://` converti ; `raise` du nombre de
morceaux supprimé.

Ce dernier était **équivalent** dans une première version (`account, repo = parts` lève déjà
`ValueError` au déballage quand il n'y a pas 2 morceaux) : la solution lit maintenant `parts[0]` et
`parts[1]`, et le mutant est tué (3 morceaux : `tree/main` serait ignoré).

Équivalents restants, attendus au contrôle de production (notés plutôt que testés par le texte) :
- `text=True → False` dans `_run_git` : `encoding="utf-8"` met déjà le mode texte (comme ex33).

## Appels à Git et durée

- Toute la session de tests (solution) : 85 processus Git (`GIT_TRACE`), dont 16 `rev-parse`,
  15 `remote`, 13 `for-each-ref`, 8 `config`, et pour les 5 push réussis ou refusés : 5 `push`,
  5 `receive-pack`, 4 `pack-objects`, 4 `rev-list`, 6 `unpack-objects`. Scène : 10 processus.
  Un appel réussi de `publish_repo` lance environ 8 processus (push compris) ; les tests en ajoutent
  3 par vérification (`config`, `for-each-ref`, `rev-parse`).
- Durée de la solution : 11,5 s pour 28 tests, charge 2,9 (avant d'enlever le second push d'un
  test et le ménage automatique : 109 processus). La machine était ensuite très chargée par
  d'autres travaux (charge 26 à 61 ; `git rev-parse` ≈ 0,28 s) : 21,8 s à charge 27, 28,7 s à
  charge 55 avec l'ancienne version. Version finale (85 processus) : 21,0 s à charge 11. Les 21 cas
  de `https_to_ssh` ne lancent pas Git.
- Starter : 28 échecs propres sur `NotImplementedError("À toi de jouer : …")` (6,3 s, charge 11).

## Choix

- Le dépôt GitHub de chaque test est un dépôt nu de `tmp_path` ; son URL est son chemin. Le dépôt nu
  n'est enseigné qu'à la leçon suivante (`branches-distantes`) : l'énoncé l'explique en 4 phrases et
  donne `git init --bare -b main github-essai.git` pour essayer sans connexion.
- Les exemples de l'énoncé ont été exécutés (26 décembre 2026, Git 2.54, `HOME` temporaire) : sorties
  conformes, et `git status` affiche `Your branch is up to date with 'origin/main'`. Le second appel
  (URL GitHub) refuse avant tout push : il ne se connecte pas.
- Le refus de `push` laisse `origin` en place (dit dans l'énoncé, non testé : une solution qui le
  retire serait aussi correcte). L'énoncé ne propose pas `git pull --no-rebase` pour ce cas : avec un
  dépôt créé avec README, les historiques n'ont aucun lien, et `git pull` répond
  `refusing to merge unrelated histories` (vérifié). Il renvoie au conseil de la leçon (ne rien cocher).
- Comparaison exacte des URL (`!=`) : une même adresse écrite autrement (`/` final) est refusée.
- `https_to_ssh` accepte `_` et `.` dans le nom du compte (une seule règle pour les deux parties),
  bien que GitHub ne les permette pas dans un nom d'utilisateur. Aucun test n'exige d'accepter `_`
  ou `.` dans le compte : une solution plus stricte passe aussi.
- `https://www.github.com/…` et les majuscules dans l'hôte sont refusés par la règle « commence
  exactement par » ; aucun test ne les vérifie.

## Doutes

- « Dépôt nu » n'est pas dans `docs/glossaire.md` (je n'y touche pas) ; la leçon `branches-distantes`
  l'emploie aussi.
- Durée à confirmer par `check.py --production`, machine au repos.
- Les exemples Python de l'énoncé montrent `/home/awa/…` : chemin d'exemple, pas une sortie relevée.

## Contrôles (26 décembre 2026)

- Solution : 28 tests réussis (`CHECK_TARGET=solution pytest tests`).
- Starter (`outils/check.py`) : échec propre, message « La fonction n'est pas encore écrite ».
- `ruff check` sur solution, starter et tests : aucune erreur.
- Contrôles statiques de `check.py` lancés seuls (`fuite_solution`, `assertions_sans_message`,
  `secrets`, `documentation`, `ruff`) : aucun constat.
- `check.py --production` : non lancé (réservé à l'intégrateur).

## Contrôle de production par l'intégrateur — 2026-12-26

`check.py --production --details`, lancé seul, charge ≈ 2,8 : 0 bloquant, 0 alerte. Solution au vert en 8,9 s, 41 Mo au plus. Mutants détectés : 29/30 (97 %). Seul survivant, `text=True → False` (ligne 25) : il est équivalent, car `encoding="utf-8"` met déjà le mode texte.
