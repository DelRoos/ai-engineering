# Exercice 0.2-ex34 — Retrouver un commit perdu et chercher dans une version passée

Dossier : `00-fondations/02-outils/exercices/34-retrouver-et-chercher/` ; objectif O4 ; difficulté 3.
Leçons entraînées : `reflog/lecon.mdx`, `git-grep/lecon.mdx` (et `--format` de `git-log-avance`).
Rédigé le 26 décembre 2026, en suivant `consignes-exercices.md` et `outils/production/consignes/exercice.md`.

## Fonctions

- `_run_git(repo_dir, args)` : déjà écrite dans le starter, comme dans ex30. Elle renvoie le
  `CompletedProcess` sans lever d'erreur : il faut lire `returncode`, nécessaire pour le code 1 de
  `git grep`.
- `recover_commit(repo_dir, message, new_branch) -> str` : refuse une branche existante
  (`git branch --list`), lit `git reflog --format=%H %s`, garde la **première** ligne (la plus récente)
  dont le titre est **égal** à `message`, `ValueError` si aucune ; crée la branche avec
  `git branch <nom> <hash>` (`ValueError` si Git refuse) ; renvoie le hash complet. Elle n'efface et ne
  déplace rien : ni switch, ni reset, ni `-f`.
- `grep_in_version(repo_dir, pattern, commit) -> list[tuple[str, int, str]]` : vérifie le commit
  (`git rev-parse --verify <commit>^{commit}`), lance `git grep -n <motif> <commit>` ; code 1 → `[]` ;
  autre code non nul → `ValueError` ; sinon retire le préfixe `<commit>:`, coupe avec `split(":", 2)`,
  convertit le numéro en `int`.

## Scènes (construites une fois par session, puis copiées)

- `kara-reflog` (Koffi) : premier commit, catalogue, « Horaires du marché » (12 h), `reset --hard
  HEAD~1`, « Horaires du marché » (13 h), `reset --hard HEAD~1`, branche `brouillon`, « Tarifs de
  livraison », branche `page-galerie` avec « Galerie photos du marché », retour sur `main`,
  `branch -D page-galerie`. Le commit cherché est en `HEAD@{5}` (horaires, la version 12 h en `HEAD@{7}`) et en `HEAD@{1}` (galerie) ;
  `HEAD@{0}` est le checkout vers `main`.
- `kara-git-grep` (Aïcha) : `v1.0` avec l'huile à 1 200 FCFA dans `catalogue.md` et `pages/accueil.md`,
  puis un commit qui passe le catalogue à 1 350 FCFA ; `notes.md` non suivi contient 1 200.
- Valeurs différentes de l'énoncé (l'énoncé reprend la pommade et le savon à 800 FCFA de la leçon).
- Identité locale écrite directement dans `.git/config` (même effet que `git config --local`, deux
  appels à Git de moins par dépôt).

## Ce que chaque test attrape

| Test | Erreur attrapée |
| --- | --- |
| `test_recupere_le_commit_efface_par_reset` | `HEAD@{0}` pris au lieu de la bonne entrée ; `HEAD@{1}` codé en dur ; plus ancienne entrée gardée (pas de `break`) ; hash faux ; branche créée ailleurs ou deux branches touchées ; `git switch -c`, `reset` (branche active, travail en cours, `horaires.md` revenu sur le disque) |
| `test_recupere_une_branche_supprimee` | commit d'une branche supprimée avec `-D` non retrouvé ; changement de branche |
| `test_titre_absent_leve_valueerror` | `in` au lieu de `==` dans les deux sens (« Horaires », « Horaires du marché de Kara ») ; recherche dans la ligne brute de `git reflog` (« reset: moving to HEAD~1 ») ; branche créée malgré l'échec |
| `test_branche_existante_leve_valueerror` | `git branch -f` sans vérification (branche `brouillon` déplacée) ; `main` visée |
| `test_nom_de_branche_refuse_par_git` | `returncode` de `git branch` ignoré (hash renvoyé sans branche créée) |
| `test_cherche_dans_la_version_v1` | préfixe `v1.0:` gardé ; `split(":")` sans limite (texte coupé) ; numéro en `str` ; sous-dossier `pages/` |
| `test_version_actuelle_differente_et_disque_ignore` | commit ignoré (recherche dans le disque : la page d'accueil y est corrigée) ; `--untracked` ou `grep -r` (`notes.md`) ; mauvaise version (`catalogue.md`) ; dépôt modifié (`checkout` vers la version) |
| `test_hash_court_et_motif_regex` | préfixe codé en dur (`v1.0:`) au lieu du `commit` reçu ; motif traité en Python avec `in` (`^OIL`) ; hash complet |
| `test_rien_trouve_renvoie_une_liste_vide` | code 1 traité comme une erreur ; fichier non suivi lu |
| `test_commit_inexistant_leve_valueerror` | tag absent, hash complet inexistant, nom de fichier (`catalogue.md`) pris pour un chemin faute de vérification |
| `test_motif_invalide_leve_valueerror` | tout code non nul traité comme « rien trouvé » (`[` donne 128) |

Les tests vérifient l'état (`for-each-ref`, `status --porcelain -b`, fichiers du disque), jamais le
texte des messages de Git. Isolation de la configuration par une fixture `autouse` de session (modèle
ex30) ; `conftest.py` identique au modèle.

## Mutants essayés à la main (26 décembre 2026)

Tués (16) : `HEAD@{0}`, `HEAD@{1}` codé en dur, plus ancienne entrée, `message in subject`,
`subject in message`, recherche dans la ligne brute, `returncode` de `git branch` ignoré,
`git switch -c`, préfixe gardé, `split(":")` sans limite, numéro en `str`, code 1 → `ValueError`,
tout code non nul → `[]`, vérification du commit retirée, `git grep` sans commit, `git grep --untracked`.

Survivants, **équivalents** (noter, ne pas tester le texte des messages) :

- vérification « branche existe déjà » retirée : `git branch <nom> <hash>` refuse alors lui-même un nom
  pris, et la fonction lève la même `ValueError` ;
- `git branch -f` avec la vérification gardée : la vérification empêche `-f` de servir ;
- `rev-parse --verify <commit>` sans `^{commit}` : un hash complet inexistant passe la vérification,
  mais `git grep` sort ensuite avec 128, d'où la même `ValueError`.

## Temps et appels à Git

- 78 appels à Git en tout (31 pour construire les deux scènes, 47 dans les tests), compté avec un
  `git` intermédiaire dans le `PATH`.
- Solution : 11 tests au vert en 18,2 s (`CHECK_TARGET=solution pytest tests --durations=3`), machine
  chargée (load average 6,5 à 7,3 : d'autres agents tournaient). Construction des scènes : 6,7 s, soit
  environ 0,2 s par appel. À 0,1 s par appel, cela ferait une dizaine de secondes. À remesurer avec
  `check.py --production`, machine au repos.

## Contrôles (26 décembre 2026)

- `check.py` sur le starter : 11 échecs propres sur `NotImplementedError("À toi de jouer : …")`.
- Solution : 11 tests réussis.
- `ruff check` sur `solution/`, `starter/`, `tests/` : aucune erreur.
- `check.py --production` : non lancé (réservé à l'intégrateur).

## Choix

- Recherche sur le **titre du commit** (`%s`), pas sur le texte de l'action (`%gs`, « commit: … ») :
  plus simple à comparer, et une entrée `reset` ou `checkout` pointe de toute façon vers un commit dont
  le titre est connu. Égalité exacte, pour ne pas confondre « Horaires » et « Horaires du marché ».
- Plusieurs entrées du même titre : la plus récente gagne (cas réel d'un commit refait puis reperdu).
- `--format` et `%H` ne sont pas dans la leçon reflog : `--format` et `%s` viennent de la leçon
  `git-log-avance` du même chapitre, `%H` est expliqué dans le tableau de l'énoncé.
- `git grep` sans `--` final, comme dans la leçon ; la vérification `rev-parse` protège du cas où
  `commit` est un nom de fichier (Git le prendrait pour un chemin et chercherait dans le disque,
  constaté avec Git 2.54).
- Le code de sortie (0, 1, autre) est enseigné au chapitre 4 « Scripts shell » ; `split` avec
  `maxsplit`, `startswith` et les tranches au module 0.1 ; `removeprefix` (solution) n'est pas exigé,
  l'indice 3 décrit `startswith` et une tranche.

## Doutes

- Difficulté 3 : deux fonctions, dont un découpage de texte et trois cas de code de sortie. À confirmer
  par la relecture élève.
- Le motif invalide (`[`) n'est pas enseigné dans la leçon git-grep ; l'énoncé le décrit comme exemple
  de refus de Git.
- Un hash court de 7 caractères est utilisé dans un test : sans risque d'ambiguïté dans ce petit dépôt.

## Contrôle de production par l'intégrateur — 2026-12-26

`check.py --production --details`, lancé seul, charge ≈ 1,9 : 0 bloquant, 0 alerte. Solution au vert en
8,3 s, 40 Mo au plus. Mutants détectés : 28/30 (93 %). Survivants équivalents : `text=True → False`
(`encoding="utf-8"` met déjà le mode texte) et le `raise` de la branche existante (`git branch` refuse
lui-même un nom pris, noté plus haut).
