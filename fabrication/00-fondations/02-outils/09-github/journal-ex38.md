# Exercice 0.2-ex38 — Garder son fork à jour avec le dépôt d'origine

Dossier : `00-fondations/02-outils/exercices/38-garder-son-fork-a-jour/` ; objectif O6 ; difficulté 3.
Leçon entraînée : `upstream/lecon.mdx` (chapitre 9), exemples 1 et 2, erreur « git merge --ff-only
refuse », mini-exercice `upstream-2`. Rédigé le 26 décembre 2026.

## Fonction

`sync_fork(repo_dir, upstream_url) -> int`, dans cet ordre (10 appels directs à Git quand tout va
bien, plus les processus de transport de `fetch` et `push`) :

1. `git remote` ; si `upstream` manque : `git remote add upstream <url>` ; sinon
   `git remote get-url upstream`, et `ValueError` si l'URL diffère (on ne la change pas).
2. `git fetch upstream`, à chaque appel.
3. `git branch --show-current` (branche de départ), puis `git switch main`.
4. `try` : `received = git rev-list --count main..upstream/main` (avant la fusion) ;
   `git merge --ff-only upstream/main` (Git refuse si `main` a divergé : `ValueError` de `_run_git`) ;
   `git rev-list --count upstream/main..main` > 0 : `ValueError` (cas « main seul en avance », que Git
   accepte sans erreur avec « Already up to date ») ; `git push origin main`.
5. `finally` : `git switch <branche de départ>`. La fonction **revient toujours** sur la branche de
   départ, succès ou erreur ; l'énoncé le dit.
6. Renvoie `received` (`0` si tout était à jour, sans erreur).

Retour choisi : le **nombre de commits reçus par `main`**, pas le hash. Il colle à la leçon
(`git log --oneline main..upstream/main`), vaut 0 dans le cas « déjà à jour », et tue les mutants
« comptage après la fusion » et « comptage inversé ».

Le starter garde `_run_git` déjà écrit (comme ex29, ex33), décrit dans l'énoncé.

### Pourquoi la vérification « main a ses commits » vient après la fusion

La consigne demande de faire vraiment échouer Git quand `main` a divergé. Si la fonction vérifiait
`upstream/main..main` **avant** la fusion, ce cas ne passerait plus jamais par le refus de Git, et le
mutant « `merge` sans `--ff-only` » serait équivalent. Dans l'ordre choisi :

- `main` a divergé : `merge --ff-only` refuse (vrai échec de Git). Sans `--ff-only`, Git crée un merge
  commit (identité locale configurée dans le clone, `GIT_EDITOR=true`), la vérification lève ensuite,
  mais `main` a bougé : le test le voit.
- `main` seul en avance (Koffi n'a rien de neuf) : Git ne refuse pas ; la vérification lève avant le
  push. Sans elle, le commit d'Aïcha part sur le fork : le test le voit.

Une apprenante qui vérifie avant la fusion réussit aussi tous les tests : c'est un comportement
correct, et l'énoncé donne l'ordre de la solution sans l'imposer par un test.

## La scène des tests

Construite **une fois par session** (`scope="session"`, isolation par `pytest.MonkeyPatch.context()`),
puis copiée pour chaque test (`shutil.copytree` des dossiers `github/` et `pc/`) :

- `github/koffi.git` : dépôt nu (`git init --bare -b main`), commits 1 « Site de la coopérative de
  Kara » et 2 « Quartiers livrés » par `git fast-import` ;
- `github/aicha.git` : le fork, `git clone --bare` de Koffi à ce moment ;
- `pc/site-karite` : `git clone` du fork, identité locale Aïcha Diallo, branches `page-contact`
  (« Brouillon de la page contact ») et `tarifs-2027` (« Tarifs 2027 »), chacune un commit au-dessus
  de 2, créées par `fast-import` (`from refs/heads/main^0`) ; HEAD laissé sur `page-contact` ;
- puis Koffi avance de 3 commits (5 « Horaires du marché du samedi », 6 « Huile de karité au
  catalogue », 7 « Page de l'équipe »), par un second `fast-import`.

Dates fixes (k décembre 2026) : mêmes hash à chaque session. L'URL de `origin` dans la copie du
clone désigne le fork du modèle : la fixture la réécrit en Python dans `.git/config` (remplacement
du chemin du modèle par celui de la copie), sans appel à Git.

Les tests ne touchent pas au réseau : `upstream_url` est le chemin du dépôt nu de Koffi.
`git push` ne vise que les dépôts nus de `tmp_path`. Isolation : `GIT_CONFIG_GLOBAL`,
`GIT_CONFIG_NOSYSTEM=1`, `GIT_PAGER=cat`, `GIT_EDITOR=true`, `GIT_TERMINAL_PROMPT=0`,
`GIT_SSH_COMMAND=false`, `LANG=C`, `LC_ALL=C`.

**Écart à la règle 3** : le fichier de `GIT_CONFIG_GLOBAL` n'est pas vide. Il contient
`maintenance.auto = false`, pour que `fetch`, `merge` et `push` ne lancent pas
`git maintenance run --auto` (12 processus de moins par session, rien d'autre ne change). C'est
toujours une configuration propre aux tests, sans rien de la machine. À valider par l'intégrateur.

## Ce que chaque test attrape

| Test | Scène | Erreur attrapée |
| --- | --- | --- |
| `test_met_le_fork_a_jour_depuis_une_branche` | pas d'`upstream`, Koffi +3, depuis `page-contact` | push oublié ; push vers `upstream` ; fetch oublié (pas d'`upstream/main`) ; `fetch origin` ; `merge origin/main` ; pas de `switch main` (c'est `page-contact` qui avance) ; retour sur la branche de départ oublié ; remote nommé autrement (`get-url upstream`) ; comptage après la fusion ou inversé (3 attendu) ; merge commit (`rev-list --min-parents=2 --count main` = 0) |
| `test_upstream_deja_ajoute_mais_pas_recupere` | `upstream` déjà là, bonne URL, `upstream/main` resté sur le commit 2 ; depuis `main` | `remote add` sans vérifier qu'il existe (Git refuse, code 3) ; fetch sauté quand le remote existe (0 au lieu de 3) ; URL comparée à l'envers |
| `test_deja_a_jour_sans_erreur` | Koffi ramené au commit 2 (`update-ref` dans sa copie) | « déjà à jour » traité comme une erreur ; renvoie 0 |
| `test_main_a_diverge` | `main` = « Tarifs 2027 », Koffi +3 ; depuis `main` | `merge` sans `--ff-only` (merge commit, `main` bouge) ; push avant la vérification ; `.git/MERGE_HEAD` laissé ; dépôt de Koffi modifié |
| `test_main_en_avance_sans_nouveaute_de_koffi` | Koffi au commit 2, `main` = « Tarifs 2027 » ; depuis `page-contact` | vérification `upstream/main..main` absente (le fork reçoit « Tarifs 2027 ») ; retour hors `finally` (HEAD resté sur `main` après l'erreur) |
| `test_upstream_avec_une_autre_url` | `upstream` pointe vers le fork d'Aïcha | URL non vérifiée (fetch du fork, 0 renvoyé sans erreur) ; `set-url` au lieu de lever ; refus après le fetch (`refs/remotes/upstream/*` présentes) |

Après chaque refus, `_assert_untouched` vérifie `main`, `origin/main`, le `main` du fork et la
branche courante. Les erreurs passent par `_expect_value_error`, qui donne un message en français au
lieu de « DID NOT RAISE ». Aucun test ne lit le texte des messages de Git.

## Mutants essayés à la main (26 décembre 2026)

14 sur 14 tués : `merge` sans `--ff-only` ; push oublié ; push vers `upstream` ; fetch oublié ;
`fetch origin` ; vérification `upstream/main..main` retirée ; retour dans `finally` retiré ; remote
nommé `koffi` ; URL non vérifiée ; `set-url` au lieu de `raise` ; `remote add` toujours ; comptage
inversé ; `merge --ff-only origin/main` ; `switch main` retiré.

Survivants probables de `check.py --production` (non lancé), **équivalents** :

- `text=True → False` : `encoding="utf-8"` met déjà le mode texte (comme ex33).
- `raise` de `_run_git` supprimé : dans le cas « main a divergé », `merge --ff-only` échoue sans
  lever, puis la vérification `upstream/main..main` lève la même `ValueError`, `main` intact. Les
  deux refus se couvrent l'un l'autre ; le tuer demanderait de tester le texte du message.

## Appels à Git et durée

- Un appel réussi de la fonction : 10 commandes directes ; avec le transport local, environ
  18 processus (`fetch` : `sh`, `upload-pack`, `pack-objects`, `unpack-objects`, `rev-list` ;
  `push` : `sh`, `receive-pack`, `pack-objects`, `unpack-objects`, `rev-list`, `for-each-ref`).
  Mesure `GIT_TRACE_PERFORMANCE` (charge ≈ 10) : `fetch` 1,6 s, `push` 1,9 s, le reste < 0,1 s.
- Toute la session (solution) : 116 processus Git (`GIT_TRACE`, sans compter les `sh`), dont 11 pour
  la scène. Avant les allègements (maintenance automatique, test « déjà à jour » qui appelait la
  fonction deux fois, `rev-parse` du dépôt de Koffi dans chaque état) : 151.
- Durée de la solution : **12,5 s** pour 6 tests (charge ≈ 4, scène 1,5 s, test le plus long 2,5 s).
  Sous une charge de 5 à 14 (autres rédacteurs au travail) : 26 à 46 s.
- Starter (`outils/check.py`) : 6 échecs propres en 3,6 s, message « La fonction n'est pas encore
  écrite ».

## Choix

- `git remote get-url`, `git remote` (sans `-v`), `git branch --show-current`, `git rev-list --count`
  et `git clone --bare` ne sont pas tous dans la leçon `upstream` : l'énoncé les donne dans un
  tableau (comme ex29, ex33). `git -C <dossier>` est expliqué dans la phrase qui l'emploie.
- Les gestes viennent de la leçon : `git fetch upstream`, `git switch main`,
  `git merge --ff-only upstream/main`, `git push origin main`, retour sur la branche (mini-exercice
  `upstream-2`). L'exercice n'utilise pas `git pull --ff-only` (raccourci « Sync fork »), mais une
  apprenante qui l'emploierait (`git pull --ff-only upstream main`) réussirait aussi.
- Pas de vérification du working tree : l'énoncé dit que les tests partent toujours d'un working tree
  propre, et depuis une branche (pas de detached HEAD). Ajouter ces refus aurait fait deux `raise`
  sans test qui les tue.
- `upstream_url` est comparée telle quelle, en texte (`str()`) : l'énoncé dit de donner toujours la
  même adresse, écrite de la même façon.
- L'exemple de l'énoncé (`~/essai-fork`, Koffi +2 commits, résultats `2`, `0`, puis `ValueError`) a
  été rejoué le 26 décembre 2026 avec Git 2.54, dans le scratchpad, avec la solution ; le commit
  « Savon au catalogue » est bien au bout de `main` et du fork, et la branche reste `page-contact`.

## Doutes

- **Durée.** Les `fetch` et `push` locaux coûtent cher (5 à 7 processus chacun) : 12,5 s à charge 4,
  mais plus de 26 s dès que la machine est chargée. À confirmer par
  `check.py --production`, machine au repos. Si c'est trop long, la piste est de fusionner
  `test_deja_a_jour_sans_erreur` dans un autre test, pas d'alléger les vérifications d'état.
- Le fichier global de configuration des tests n'est pas vide (`maintenance.auto = false`), voir
  plus haut.
- L'exemple d'erreur de l'énoncé montre seulement `ValueError: …` : le texte du message est celui de
  l'apprenante (en français), et aucun test ne le lit.

## Contrôles (26 décembre 2026)

- Solution : 6 tests réussis (`CHECK_TARGET=solution pytest tests`), 12,5 s.
- Starter (`outils/check.py`) : échec propre.
- `ruff check` sur solution, starter et tests : aucune erreur.
- Contrôles statiques de `check.py` lancés seuls (`assertions_sans_message`, `fuite_solution`,
  `documentation`, `ruff`, `secrets`) : aucun constat.
- `check.py --production` : non lancé (réservé à l'intégrateur).

## Contrôle de production par l'intégrateur — 2026-12-26

`check.py --production --details`, lancé seul, charge ≈ 3,6 : 0 bloquant, 0 alerte. Solution au vert en 14,6 s, 41 Mo au plus. Mutants détectés : 16/18 (89 %). Les deux survivants, prévus par le rédacteur, sont équivalents :
- `text=True → False` ;
- `raise` de `_run_git` supprimé : `merge --ff-only` échoue sans lever, puis la vérification `upstream/main..main` lève `ValueError` avant le push.

Écart accepté à la règle 3 : `GIT_CONFIG_GLOBAL` contient `maintenance.auto = false`. C'est un réglage propre aux tests, qui ne lit rien de la machine.
