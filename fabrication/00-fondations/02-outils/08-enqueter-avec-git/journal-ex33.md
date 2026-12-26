# Exercice 0.2-ex33 — Trouver le commit fautif avec git bisect run

Dossier : `00-fondations/02-outils/exercices/33-trouver-le-commit-fautif/` ; objectif O4 ; difficulté 3.
Leçon entraînée : `bisect/lecon.mdx` (chapitre 8). Rédigé le 26 décembre 2026.

## Fonction

`find_first_bad_commit(repo_dir, good, bad, test_script) -> str`, dans cet ordre :

1. `Path(test_script).resolve()` ; `ValueError` si ce n'est pas un fichier (`.is_file()`).
2. `git rev-parse --verify <good>^{commit}`, puis la même chose pour `bad` (`ValueError` via `_run_git`).
3. `git status --porcelain` non vide : `ValueError` (règle de la leçon : `git status -s` n'affiche rien).
4. `try` : `git bisect start <bad> <good>`, puis `git bisect run <chemin complet>` ; `finally` : `git bisect reset`.
5. Hash complet = premier mot de la ligne qui finit par ` is the first bad commit` dans la sortie de
   `git bisect run` (ligne montrée par la leçon) ; aucune ligne : `ValueError`.

Le starter garde `_run_git` déjà écrit (comme ex26, ex29), décrit dans l'énoncé. Les erreurs de Git
remontent en `ValueError` sans `except` : le `finally` ferme la session.

## La scène des tests

Un seul dépôt `kara-livraison`, construit **une fois par session** en une seule commande
`git fast-import` (14 commits aux dates fixes, tag `v2.0`, branche `site-mobile`), puis copié pour
chaque test (`shutil.copytree`). Avant : 14 × (`add`, `commit`, `rev-parse`) = 63 processus Git ;
après : 5 (`init`, 2 `config`, `fast-import`, `checkout -f`). `checkout -f` remplit le working tree
vide après `fast-import`, dans le dépôt temporaire seulement.

`main` : c0 (`v2.0`, `frais_km = 150`) … c4 « Livraison à Bassar » casse (15) … c7 répare (150) … c9
« Livraison à Niamtougou » recasse (105) … c11. `site-mobile` part de c2 (2 commits, tarif bon) ; HEAD
est laissé sur `site-mobile`, pour vérifier le retour sur la branche de départ (pas sur `main`).
Les scripts sont écrits dans `tmp_path/scripts`, hors du dépôt, rendus exécutables par `os.chmod`.
Scripts shell (`#!/bin/sh`, `grep -qx "frais_km = 150" tarifs.py`) ; un script Python (shebang
`sys.executable`, repli `/usr/bin/env python3` si le chemin contient une espace) qui importe `tarifs`
du commit testé et vérifie 500 + 12 × 150 = 2 300 FCFA.

Après chaque appel, `_assert_out_of_bisect` vérifie : aucun `.git/BISECT_*`, aucun `refs/bisect/*`,
branche courante `site-mobile` (pas de detached HEAD), `HEAD` sur le bout d'origine (un seul
`git rev-parse HEAD --abbrev-ref HEAD`). Les erreurs passent par `_expect_value_error`, qui donne un
message en français au lieu de « DID NOT RAISE ».

## Ce que chaque test attrape

| Test | Erreur attrapée |
| --- | --- |
| `test_trouve_le_premier_mauvais_commit` (`v2.0`, c6) | bon et mauvais inversés dans `git bisect start` ; hash court ; hash du premier commit testé (ligne `[...]`) ; `bad` renvoyé ; `HEAD` pris comme mauvais (site-mobile est bon) ; `bisect reset` oublié ; working tree resté sur un ancien commit |
| `test_part_d_un_bon_commit_plus_recent` (c7 court, `main`, script Python) | `good` ignoré (racine ou `v2.0` donne c4, pas c9) ; hash court accepté en entrée ; script Python |
| `test_un_commit_saute_avec_le_code_125` (c3, c6) | code 125 mal compris ; le script vérifie aussi qu'il a bien sauté « Photos des livreurs » |
| `test_trop_de_commits_sautes` (c7, c10) | liste de candidats prise pour un résultat ; session laissée ouverte (rc 2 de `bisect run`) |
| `test_bon_et_mauvais_inverses` | inversion acceptée (le mutant qui inverse lui-même les arguments réussit ici et échoue au test 1) |
| `test_commit_inexistant` (`v9.9` ; 40 × `f`) | commit inconnu accepté ; session ouverte. Sans vérification, Git prend ces noms pour des chemins : la session s'ouvre, `bisect run` échoue, seul le `finally` la ferme |
| `test_script_non_executable` | `chmod` oublié : Git 2.36+ s'arrête sur 126 en laissant la session ouverte ; `reset` hors `finally` |
| `test_script_qui_arrete_la_recherche` (`exit 200`) | `reset` hors `finally` (session ouverte après un code de 128 à 255) |
| `test_script_introuvable` | script absent accepté |
| `test_dossier_de_travail_pas_propre` (README modifié) | vérification du working tree absente : README ne change pas entre c0 et c6, la modification suivrait chaque commit et la recherche réussirait |
| `test_chemin_relatif_du_script` (c3, c5) | `.resolve()` oublié : Git lance `verifier-tarif.sh` depuis le dépôt, code 127, arrêt |

## Mutants essayés à la main (26 décembre 2026)

Tués : `finally` retiré (reset seulement en cas de succès) ; `reset` retiré ; `start good bad` ;
`.resolve()` retiré ; vérification du working tree retirée ; hash coupé à 7 caractères ; `HEAD` à la
place de `bad` ; commit racine à la place de `good` ; premier hash entre crochets renvoyé ; `bad`
renvoyé.

Survivants, **équivalents** (notés plutôt que testés par le texte des messages) :
- `.is_file()` retiré : Git lance un chemin absent, obtient 127, et Git 2.36+ s'arrête : même `ValueError`, session fermée par le `finally`.
- `rev-parse --verify` retirés : Git prend le nom inconnu pour un chemin, puis `bisect run` échoue (pas de bon commit) : même `ValueError`, session fermée par le `finally`. Le test du commit inexistant garde sa valeur : il attrape un `finally` manquant.

## Appels à Git et durée

- Toute la session de tests (solution) : 98 processus Git (`GIT_TRACE`), dont 33 `rev-parse`,
  23 `bisect`, 22 `checkout`, 10 `status`, 5 pour la scène. Un appel de la fonction en lance environ 9.
- Durée de la solution : 12,8 s pour 11 tests (charge 5,7 ; `git rev-parse` ≈ 0,17 s à ce moment).
  Sous une charge de 9 à 10 : 27 à 29 s. Avant `fast-import` et l'allègement des vérifications d'état :
  65 s sous charge.
- Starter : 11 échecs propres en 2,4 s sur `NotImplementedError("À toi de jouer : …")`.

## Choix

- `git status --porcelain` doit être **vide**, fichiers non suivis compris : c'est la règle de la
  leçon (« `git status -s` n'affiche rien »). Aucun test n'impose le refus d'un fichier non suivi.
- Résultat lu dans la sortie de `git bisect run` (ligne montrée par la leçon), pas dans
  `refs/bisect/bad` (non enseigné). Si le mauvais commit suit directement le bon, `git bisect start`
  conclut déjà ; `git bisect run` lance quand même le script et redonne la même ligne (essai Git 2.54).
- `rev-parse --verify`, `status --porcelain` et la sortie de `bisect run` ne sont pas tous dans la
  leçon : l'énoncé les donne dans un tableau, comme ex29. `Path.resolve()` est donné et expliqué dans
  l'énoncé (Git lance le script depuis le dossier du dépôt).
- `finally` : chapitre 14 du module 0.1 (« Les erreurs »), rappelé dans l'énoncé.
- Test « mauvais commit juste après le bon » écrit puis retiré : il ne tuait aucun mutant de plus et
  coûtait un bisect de plus.

## Doutes

- Les tests ont besoin de `/bin/sh` et `grep` (présents sous WSL, Linux et macOS). Sous Windows sans
  WSL, ils ne tournent pas ; la formation suppose WSL.
- L'exemple d'erreur de l'énoncé cite le texte anglais de Git (`Some good revs are not ancestors…`),
  avec « peut varier selon ta version ».
- Durée à confirmer par `check.py --production`, machine au repos.

## Contrôles (26 décembre 2026)

- Solution : 11 tests réussis (`CHECK_TARGET=solution pytest tests`), 12,8 s.
- Starter (`outils/check.py`) : échec propre, message « La fonction n'est pas encore écrite ».
- `ruff check` sur solution, starter et tests : aucune erreur.
- Contrôles statiques de `check.py` lancés seuls (`assertions_sans_message`, `fuite_solution`,
  `documentation`, `secrets`, `ruff`) : aucun constat.
- `check.py --production` : non lancé (réservé à l'intégrateur).

## Contrôle de production par l'intégrateur — 2026-12-26

`check.py --production --details`, lancé seul, charge ≈ 3,4 : 0 bloquant, 1 alerte `tests-faibles`.
Solution au vert en 12,7 s, 39 Mo au plus. Mutants détectés : 13/17 (76 %). Les 4 survivants sont équivalents :

- `text=True → False` : `encoding="utf-8"` met déjà le mode texte.
- `raise` de `_run_git` supprimé : `bisect start` ou `bisect run` échoue sans lever, la sortie n'a pas de
  ligne « is the first bad commit », et le `raise` final lève `ValueError`.
- `raise` final supprimé : chaque cas sans résultat (trop de commits sautés) fait sortir `bisect run`
  avec un code non nul, donc `_run_git` lève `ValueError`. Les deux `raise` se couvrent l'un l'autre.
- `raise` du script absent supprimé : déjà noté plus haut (Git renvoie 127 et s'arrête).

Alerte gardée : la tuer demanderait de tester le texte des messages (interdit par les consignes) ou
d'enlever des vérifications utiles à l'apprenante.
