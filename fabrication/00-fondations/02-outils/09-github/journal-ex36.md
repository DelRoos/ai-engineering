# Exercice 0.2-ex36 — Avance, retard et branche d'un collègue

- **Dossier** : `00-fondations/02-outils/exercices/36-branches-distantes/`
- **Leçon entraînée** : `branches-distantes` (chapitre 9 « GitHub »), lue dans
  `fabrication/00-fondations/02-outils/09-github/branches-distantes/lecon.mdx`.
- **Date** : 26 décembre 2026. Git 2.54.0 (machine de contrôle), Python du venv `~/.venvs/ai-engineer`.
- **Consignes suivies** : `09-github/consignes-exercices.md`, `08-enqueter-avec-git/consignes-exercices.md`,
  `outils/production/consignes/exercice.md`. Modèles de forme : ex33 (`fast-import`, scène de session) et ex29.

## Fonctions

| Fonction | Rôle | Erreurs |
| --- | --- | --- |
| `count_ahead_behind(repo_dir) -> tuple[int, int]` | vérifie la branche amont (`git rev-parse --abbrev-ref @{upstream}`), lance `git fetch` sans argument, puis compte `@{upstream}..HEAD` (avance) et `HEAD..@{upstream}` (retard) avec `git rev-list --count` | `ValueError` sans branche amont ou en detached HEAD |
| `track_colleague_branch(repo_dir, branch) -> str` | refuse si `git branch --list <branch>` n'est pas vide, lance `git fetch origin`, vérifie `refs/remotes/origin/<branch>` (`rev-parse --verify --quiet`), crée la branche et passe dessus avec `git switch --track origin/<branch>`, renvoie le hash de `HEAD` | `ValueError` si la branche existe en local, ou si elle n'est pas sur `origin` |

`_run_git` est la fonction d'aide d'ex33, donnée telle quelle dans le starter.

## Choix

- **Deux `rev-list --count A..B` plutôt que `--left-right --count A...B`.** La leçon enseigne
  `git log --oneline main..origin/main` ; compter les lignes de cette liste est le pas le plus court.
  La table de l'énoncé explique `git rev-list --count` en une ligne, par ce lien avec `git log`.
  Un appel de plus par compte (0,1 s), accepté.
- **`@{upstream}`** n'est pas dans la leçon : expliqué dans la table (« la branche amont de »),
  avec la forme `<branche>@{upstream}`.
- **`git switch --track origin/<branche>`** plutôt que le `git switch <branche>` de la leçon.
  La leçon dit que la forme courte marche quand **un seul** remote a ce nom. La scène donne à Koffi
  un deuxième remote, `cle-usb` (copie sur clé USB), pour tester « depuis origin » : avec deux
  remotes qui ont `page-horaires`, la forme courte échoue (`matched multiple (2) remote tracking
  branches`, vu le 26 décembre 2026). C'est d'ailleurs la forme que l'indice de Git propose.
  L'énoncé explique ce choix dans un paragraphe.
- **La fonction 2 change de branche** (comme `git switch`), dit dans l'énoncé et vérifié
  (branche courante, présence de `tarifs.md`).
- **Ordre de la fonction 1** : la vérification de la branche amont passe avant le `fetch`, pour un
  message clair et pour ne pas contacter le remote en vain. L'énoncé dit « fetch d'abord » au sens
  « avant de compter ».
- **Retour de la fonction 2** : le hash complet du nouveau commit de tête, comparé au commit poussé
  par Aïcha.

## La scène (construite une fois par session, puis copiée)

- `github.git` (dépôt nu, joue GitHub) : `main` m1-m2, `page-recettes` r1, `page-contact` p1, par
  `git fast-import`.
- `cle-usb.git` : `git clone --bare` de `github.git`, plus `page-horaires` h0 (vieille version) et
  `page-archives` z1, par `fast-import`.
- `koffi` : `git clone` (identité locale par `clone -c`), `recettes` qui suit
  `origin/page-recettes` (nom local différent), `page-contact` qui suit `origin/page-contact`,
  `brouillon` sans branche amont, remote `cle-usb` récupéré. Puis ses commits locaux par
  `fast-import` : k1 sur `main`, c1-c2 sur `page-contact`, b1 sur `brouillon`, et
  `git checkout -f main` pour remplir le working tree (dépôt temporaire du test).
- `aicha` : `git clone`, puis `fast-import` de a1-a3 (`main`), r2-r3 (`page-recettes`), g1
  (`page-tarifs`) et h1 (`page-horaires`), puis un **vrai `git push`** vers `github.git`.
  Koffi n'a pas fait de fetch depuis : sa photo est vieille.
- Chaque test copie `github.git`, `cle-usb.git` et `koffi` (pas `aicha`), puis réécrit les chemins
  des remotes dans `koffi/.git/config` : aucun test ne peut écrire dans le modèle partagé, même
  avec un `git push` par erreur.
- Isolation : variables du chapitre 8, plus `GIT_TERMINAL_PROMPT=0` et `GIT_SSH_COMMAND=false`.
  Les URL des remotes sont des chemins de `tmp_path` : aucun réseau.
- Allègements sans effet sur ce que voit la fonction : `--template=` (pas de hooks d'exemple à
  copier) et `maintenance.auto=false` dans la config de `koffi` (pas de `git maintenance` lancé
  après chaque fetch).

## Ce que chaque test attrape

| Test | Mutants ou erreurs attrapés |
| --- | --- |
| `test_avance_et_retard_sur_main` → `(1, 3)` | avance et retard inversés (`(3, 1)`, message dédié) ; `fetch` oublié (`(1, 0)`, message dédié) ; `pull` à la place de `fetch` (`main` bouge, ou Git refuse la divergence) ; liste au lieu de tuple ; `origin/main` non mis à jour |
| `test_seulement_en_retard_sur_une_autre_branche` → `(0, 2)` | comparaison à `origin/main` en dur ; comparaison à `origin/<nom de la branche courante>` (`recettes` suit `origin/page-recettes`) ; `fetch origin main` seulement ; `pull` (fast-forward : `recettes` bougerait) |
| `test_branche_sans_branche_amont` | `(0, 0)` ou autre valeur renvoyée au lieu de `ValueError` ; branche ou `HEAD` déplacés |
| `test_detached_head` | même chose en detached HEAD ; `HEAD` déplacé |
| `test_recupere_la_branche_d_aicha` (`page-tarifs`) | `fetch` oublié ; branche créée depuis `HEAD` (`switch -c` sans point de départ) ; pas de branche amont (`--no-track`), vérifiée par `git rev-parse --abbrev-ref page-tarifs@{upstream}` ; pas de changement de branche (`git branch --track`) ; mauvais hash renvoyé ; `pull` qui fusionne dans `main` |
| `test_un_autre_remote_a_une_branche_du_meme_nom` | `git switch <branche>` (forme courte, ambiguë avec `cle-usb`) ; branche créée depuis `cle-usb/…` |
| `test_branche_absente_d_origin` | branche prise sur un autre remote (`page-archives` n'est que sur `cle-usb`) ; vérification « dans n'importe quel remote » |
| `test_branche_deja_locale` | `git switch -C` ou `git branch -f` qui écrase `page-contact` et ses 2 commits non poussés ; changement de branche |

Chaque test vérifie aussi que les autres branches locales n'ont pas bougé (`_assert_local_unchanged`,
une seule commande `git for-each-ref`). Valeurs différentes de l'énoncé (`(1, 2)`, `page-galerie`
dans le terrain `kara-avance-retard`) : `(1, 3)`, `(0, 2)`, `page-tarifs`, `page-horaires`, `page-archives`.

## Mutants essayés à la main (26 décembre 2026)

18 versions fausses de la solution, chacune lancée contre les tests (`pytest -x`, copie de
l'exercice dans le scratchpad). 15 tuées, 3 survivantes, toutes équivalentes.

| Mutant | Résultat |
| --- | --- |
| avance et retard inversés | tué |
| `fetch` oublié (fonction 1) | tué |
| `git pull --no-rebase` à la place de `fetch` (fonction 1) | tué |
| `origin/main` en dur | tué |
| `origin/<branche courante>` au lieu de `@{upstream}` | tué |
| liste au lieu de tuple | tué |
| `git switch <branche>` (forme courte de la leçon) | tué (ambiguïté avec `cle-usb`) |
| forme courte, sans vérifier `origin` | tué |
| `fetch` oublié (fonction 2) | tué |
| `git branch --track` sans changer de branche | tué |
| `git switch -c <branche>` depuis `HEAD` | tué |
| `git switch -C` sans vérifier la branche locale | tué |
| `--no-track` | tué |
| `git pull origin <branche>` avant le switch | tué |
| branche prise sur `cle-usb/…` | tué |
| vérification de la branche amont retirée (fonction 1) | **survit, équivalent** : `git rev-list` sur `@{upstream}` échoue, et `_run_git` lève la même `ValueError` |
| vérification « déjà en local » retirée (fonction 2) | **survit, équivalent** : `git switch --track` refuse (`a branch named … already exists`), même `ValueError`, rien n'est écrasé |
| vérification « sur origin » retirée (fonction 2) | **survit, équivalent** : `git switch --track origin/<absente>` refuse (`invalid reference`), même `ValueError` |

Les trois survivants ne se tuent qu'en testant le texte du message (règle « Mutants équivalents »
du chapitre 8) : non testé. L'énoncé dit d'ailleurs, pour la fonction 1, que `_run_git` lève déjà
l'erreur. `check.py --production` (non lancé ici, consigne) devrait signaler les mêmes.

## Appels à Git et durée

- **Solution** (par test, en plus de la copie) : `count_ahead_behind` = 4 appels (`rev-parse`,
  `fetch`, 2 × `rev-list`), 1 seul sans branche amont ; `track_colleague_branch` = 5 appels
  (`branch --list`, `fetch origin`, `rev-parse --verify`, `switch`, `rev-parse HEAD`), 1 seul si
  la branche existe déjà. Vérifications des tests : 1 `for-each-ref` (+ 1 `rev-parse` pour la
  branche amont, + 1 `switch` pour se placer).
- **Scène** : 16 appels une fois par session (3 `clone`, 4 `fast-import`, 3 `branch`, 1 `init`,
  1 `remote add`, 1 `fetch`, 1 `checkout`, 1 `push`).
- **Total** : 52 appels à Git pour les 8 tests, dont 6 `fetch` et 1 `push`. Sur cette machine, un
  `fetch` local coûte environ 6 fois une commande simple (il lance `sh`, `git-upload-pack` et une
  vérification de connectivité) : c'est la moitié du temps.
- **Durée de la solution** : 17,2 s pour 8 tests (charge 8,9 ; `git rev-parse` ≈ 0,14 s à ce
  moment). Sous une charge de 40 à 120 (autres sessions) : 32 à 104 s. À 0,1 s par commande, on
  attend environ 12 à 13 s, comme ex33 (12,8 s). Le test « seulement en avance » `(2, 0)` a été
  retiré pour gagner un `fetch` : aucun mutant ne lui était propre.
- **Starter** : `check.py` → 8 échecs propres en 7,6 s, sur `NotImplementedError("À toi de jouer : …")`.
- **ruff check** (solution, starter, tests) : aucun problème.
- Contrôles statiques de `check.py` lancés un par un (pas `--production`) :
  `assertions_sans_message`, `fuite_solution`, `documentation`, `secrets` → 0 constat.
  `contenu.redaction` sur `ENONCE.md` et `indices.md` : seules restent les « phrases » du front
  matter (faux positif).

## Exemple de l'énoncé

Rejoué le 26 décembre 2026 dans un dossier personnel simulé (scratchpad, Git 2.54, identité
d'essai) : bloc « Prépare ton terrain d'essai » de la leçon avec `kara-avance-retard`, puis les
blocs d'Aïcha et de Koffi de l'énoncé. Résultats : `(1, 2)`, hash `2c0006b…`, les deux
`ValueError`, puis `git branch -vv` → `[origin/main: ahead 1, behind 2]` et
`[origin/page-galerie]`. Le hash dépend de l'heure et de l'identité : l'énoncé le dit.

## Doutes

- **Durée** proche de la cible de 15 s si la machine de contrôle est plus lente que prévu pour les
  `fetch`. Pistes si besoin : remplacer le `git push` d'Aïcha et le `fetch cle-usb` du modèle par
  des `fast-import` directs (moins fidèle à la scène « l'un pousse »), ou fusionner deux tests de
  la fonction 2.
- **`--track origin/<branche>`** n'est pas dans la leçon, qui enseigne `git switch <branche>`. Le
  test `test_un_autre_remote_a_une_branche_du_meme_nom` refuse la forme courte. L'énoncé l'explique
  (paragraphe « Pourquoi `--track origin/…` »), mais une apprenante qui ne lit que la leçon tombera
  sur ce test : son message donne la piste.
- **`@{upstream}`** et `git rev-list --count` ne sont que dans l'énoncé (table). Une phrase dans la
  leçon `branches-distantes` aiderait, mais je n'y touche pas (fichier partagé).
- La fonction 1 vérifie la branche amont **avant** le `fetch` ; la table des consignes dit « fait
  d'abord `git fetch` ». L'ordre ne change rien à ce que les tests voient (le fetch ne règle aucune
  branche amont) ; à trancher par l'intégrateur.

## Contrôle de production par l'intégrateur — 2026-12-26

`check.py --production --details`, lancé seul, charge ≈ 2,2 : 0 bloquant, 1 alerte `tests-faibles`. Solution au vert en 13,6 s, 39 Mo au plus. Mutants détectés : 10/14 (71 %).

Survivants :
- `text=True → False` (l. 18) : équivalent (`encoding=` met déjà le mode texte).
- `raise` « pas de branche amont » supprimé (l. 44) : un `git fetch` sans effet visible s'ajoute, puis `rev-list @{upstream}` échoue, et `_run_git` lève la même `ValueError`.
- `raise` « branche déjà en local » supprimé (l. 70) : même cas. Un `git fetch origin` s'ajoute, puis `git switch --track` refuse et `_run_git` lève `ValueError`.
- `raise` « branche absente d'origin » supprimé (l. 81) : `git switch --track origin/<branche>` échoue, et `_run_git` lève `ValueError`.

Alerte gardée, comme pour ex33. La tuer demanderait de tester le texte des messages, ce que les consignes interdisent, ou d'exiger qu'aucun `fetch` n'ait lieu avant un refus. Cette exigence ne viendrait ni de la leçon ni de l'énoncé.
