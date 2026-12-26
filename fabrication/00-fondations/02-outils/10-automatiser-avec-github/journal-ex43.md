# Exercice 0.2-ex43 — Exercice clé : ton premier badge vert

Dossier : `00-fondations/02-outils/exercices/43-ton-premier-badge-vert/` ; objectif O6 ; difficulté 3 ;
`type: exercice-cle`. Rédigé le 26 décembre 2026. Leçons entraînées : `github-actions`,
`proteger-depot`, `workflow-tests` (chapitre 10) ; `fork-pr`, `upstream`, `github`, `cle-ssh` (chapitre 9).

## Fonctions

- `build_workflow(exercises) -> str` : texte de `mes-exercices.yml`. Push sur `mes-exercices` seulement,
  `contents: read`, un job, checkout, setup-python 3.14, `pip install -r outils/requirements.txt`, puis
  **un step par exercice** (le nom du step en échec dit quel exercice corriger). `ValueError` : liste
  vide, chemin vide ou absolu, caractère hors de `ALLOWED` (cela écarte aussi `&&`, `~`, espaces).
- `build_badge(account, repo) -> str` : image Markdown avec `?branch=mes-exercices`. `ValueError` si un
  nom est vide ou si le compte est `DelRoos` (casse ignorée).
- `find_missing(repo_dir, fork_url, original_url) -> list[str]` : `"origin"`, `"upstream"`,
  `"branche"`, `"workflow"`, `"push"`, sans rien changer. `ValueError` hors racine d'un dépôt, si les
  deux URL désignent le même dépôt, ou si Git échoue.

Fournis dans le starter : `_run_git` et `_simplify_url` (SSH et HTTPS, `.git`, `/` final, casse).

## Choix

- **Workflow « dans le dernier commit de la branche »**, et non « suivi par Git » (consigne) : un fichier
  ajouté à la staging area est suivi, mais GitHub ne le reçoit pas. La condition choisie contient l'autre.
- **Clé `on`** : les tests acceptent `True` (PyYAML, YAML 1.1) et `"on"`. L'énoncé l'explique.
- **`mon_badge.py`** (à la racine de l'exercice, comme `diagnostic.py` de 0.0-ex01) : relie les trois
  fonctions au vrai dépôt (`workflow`, `badge`, `verifier`). Hors de `solution/`, donc hors mutants.
- **Badge dans `MES-EXERCICES.md`**, pas dans le `README.md` du cours : aucun conflit aux mises à jour.
- **Travail d'abord dans un commit** sur `mes-exercices`, avant fork et remotes. `git switch -c` garde
  les modifications non enregistrées et les commits faits sur `main`.
- `git remote rename origin upstream` : absent des leçons, expliqué dans l'énoncé
  (source : `pages/0d99897e35a25eeb`, « Managing remote repositories »).
- Menu des branches « en haut de la liste des fichiers » : `pages/803899dd812b224b`.
  « Enable workflow » : `pages/952bdb5b2f38f3c1`.

## Tests (31)

- Workflow (14) : YAML lisible, `name`, seul event `push` et seule branche, runner, droits, ordre des trois
  premiers steps, `"3.14"` lu comme un texte, un step par exercice dans l'ordre (3 listes), pas de
  `continue-on-error` ni `if`, liste vide, 7 chemins refusés (placés après un bon chemin).
- Badge (6) : adresse découpée et comparée (2 comptes), 4 refus.
- Clone (11) : prêt mais sur `main` ; clone du module 0.0 ; remotes inversés ; `origin` absent ; SSH et
  HTTPS ; workflow seulement dans la staging area ; commit non poussé ; branche jamais poussée ; fork
  égal à l'original ; sous-dossier d'un dépôt ; `.git` vide (Git échoue vraiment). Chaque cas vérifie que
  la configuration, `HEAD` et les refs n'ont pas bougé.

Scène construite une fois (deux dépôts nus, un clone, `fast-import`), puis seul le clone est copié.

## Essai du parcours, en local

Dépôts nus à la place de GitHub (`url.….insteadOf`, configuration Git isolée, aucun réseau) :

- cas A (clone HTTPS du module 0.0, `starter/` modifiés, un fichier nouveau, `README.md` modifié) :
  étapes 1, 2, 4, 6, 7, 9 et 10 ; `verifier` répond « prêt » ; puis mise à jour de `main` et fusion ;
- commits déjà faits sur `main`, avec des modifications en cours ;
- `mes-exercices` déjà présente en local (refus de `git switch`, passage par `mes-exercices-2`, conflit) ;
- `mes-exercices` déjà présente sur le fork (push refusé, `fetch first`) ;
- cas B (`set-url`).

Non essayé : tout ce qui se passe sur GitHub (fork, activation, exécution, badge).

## Contrôles

- Starter : `check.py` échoue proprement, 31 tests échoués, trois messages « À toi de jouer ».
- Solution : 31 tests réussis. Aucune durée retenue : la charge de la machine est restée au-dessus de 20.
- `ruff check` : rien à signaler (solution, starter, tests, `mon_badge.py`).
- Mutants, un processus à la fois : 45 sur 47 détectés (7 écrits à la main, 40 de `check.py`). Les deux
  survivants sont équivalents : `text=True` → `False` dans `_run_git` (`encoding=` suffit à donner du
  texte) et `return False` → `None` dans `_remote_is` (les deux sont faux dans un `if not`).
- `check.py --production` : non lancé (à faire par l'intégrateur).

## Doutes

- Le texte et la forme du bouton d'activation d'Actions dans un fork ne sont dans aucune page lue :
  l'énoncé le dit.
- Le message exact de GitHub pour un push sans permission n'est pas cité.
- `Repository not found` (étape 4) : présent dans `pages/92a1c7f9accc48e2` (vérifié par l’intégrateur).

## Contrôle de production (intégrateur, 26 décembre 2026)

- `check.py --production` : 0 bloquant, 0 alerte ; 11,2 s, charge de 3 à 4 en fin de mesure ; 38 mutants sur 40, les 2 survivants sont les équivalents notés plus haut.
- Cas C et D rejoués en local (dépôts nus) : fork cloné, `upstream` ajouté ou déjà là, push, `verifier`, puis mise à jour de `main`. Tout passe. `verifier` doit être lancé sans `insteadOf`, car `git remote get-url` applique cette redirection.
