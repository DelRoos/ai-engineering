# Consignes communes aux exercices 0.2-ex27 à ex31 (chapitre 7, « Les branches »)

Décidées par l'intégrateur le 25 décembre 2026. Chaque rédacteur d'exercice les suit en plus de
`outils/production/consignes/exercice.md` (sa consigne principale, à suivre comme liste de contrôle).

## À lire avant d'écrire

- `AGENTS.md` § 3 à 7 et § 10 ; `docs/guide-pedagogique.md` § 5 et § 6 ; `docs/format-contenu.md` § 2.2 (front matter de `ENONCE.md`).
- `templates/exercice/` (modèle à copier).
- Le modèle de forme déjà relu : `00-fondations/02-outils/exercices/26-tags-de-version/` (fonctions Python qui pilotent Git avec `subprocess` dans un dépôt temporaire). Prends sa forme, pas ses défauts (voir « Pièges connus »).
- Les leçons du chapitre que ton exercice entraîne, dans `fabrication/00-fondations/02-outils/07-les-branches/<notion>/lecon.mdx`, et le chapitre assemblé `00-fondations/02-outils/cours/07-les-branches.mdx`. L'exercice n'exige rien que le cours n'enseigne.

## Règles

1. **Ordre** : `solution/exercice.py`, puis `tests/conftest.py` (copié du modèle) et `tests/test_exercice.py`, puis `starter/exercice.py`, puis `ENONCE.md`, puis `indices.md`.
2. **Étape 0** : Python 3.11+, PEP 8, noms en anglais, **commentaires et docstrings en français**, messages d'erreur (`ValueError`, `assert`) en français. Pas d'assistant de code IA.
3. **Git dans les tests** : chaque test crée son dépôt dans `tmp_path`, avec `git init -b main` et une identité **locale** au dépôt : `Koffi Mensah <koffi@example.com>` ou `Aïcha Diallo <aicha@example.com>`. Isole la configuration de la machine : dans `conftest.py` ou une fixture, `monkeypatch.setenv("GIT_CONFIG_GLOBAL", <fichier vide dans tmp_path>)`, `GIT_CONFIG_NOSYSTEM=1`, `GIT_PAGER=cat`, `GIT_EDITOR=true`, `LANG=C`, `LC_ALL=C`. Aucune commande ne doit ouvrir d'éditeur ni attendre une saisie.
4. **Ne dépends pas du texte exact des messages de Git** (il change selon la version : Awa a Git 2.53, la machine de contrôle 2.54). Vérifie l'**état** du dépôt : `git rev-parse`, `git rev-list --count`, `git log --format=%P`, `git status --porcelain`, `git diff --name-only --diff-filter=U`, `git branch --list`, `git stash list`, contenu des fichiers.
5. **Tests solides** : chaque `assert` a un message en français (attendu, obtenu, piste). Valeurs **différentes** de celles de l'énoncé. Cas limites et cas d'erreur (`pytest.raises(ValueError)`). Pas de test qui vérifie seulement un type, un `print`, ou une valeur recopiée de l'énoncé. Pense aux mutants : opérateurs inversés, branche inversée (fusion dans le mauvais sens), option oubliée (`--no-ff`, `-x`, `-u`), étape oubliée (`git add` avant `--continue`), retour vide.
6. **Limites** : moins de 30 secondes et moins de 1 Go pour tous les tests de l'exercice ; aucun accès réseau ; aucune dépendance hors bibliothèque standard et pytest.
7. **Sécurité** : jamais `rm -rf`, `git reset --hard`, `git clean`, `git push` hors du dépôt temporaire ; toutes les commandes tournent avec `cwd=` le dépôt temporaire. Le starter et la solution n'écrivent que dans le dossier passé en argument.
8. **Starter** : même signature que la solution, corps `raise NotImplementedError("À toi de jouer : …")`, se charge sans erreur. Il peut garder une petite fonction d'aide `_run_git` déjà écrite (comme ex26) si l'énoncé le dit.
9. **ENONCE.md** : front matter (`id`, `titre`, `module: "0.2"`, `objectifs: [O5]`, `difficulte`, `type: exercice`, `statut: brouillon`, `version: 1`, `mise_a_jour: 2026-12-25`), contexte du fil rouge (Koffi et Aïcha, Lomé, site de la coopérative de karité de Kara), ce qu'il faut faire fonction par fonction, un exemple d'appel, la commande de vérification `python outils/check.py 00-fondations/02-outils/exercices/<dossier>`, « Si tu bloques ». Phrases de 20 mots au plus, tutoiement, termes conformes à `docs/glossaire.md`. Jamais le verbe « commiter » (« faire un commit », « non enregistré dans un commit »). Jamais le code de la solution.
10. **indices.md** : 3 indices dépliables (`<details>`), du plus léger au plus précis, jamais le code complet, plus un indice sur l'erreur la plus probable.
11. **Chemins** : aucun chemin réel de ta machine dans les fichiers gardés.

## Contrôles que tu lances toi-même

- `~/.venvs/ai-engineer/bin/python outils/check.py 00-fondations/02-outils/exercices/<dossier>` (starter : doit échouer proprement) ;
- `CHECK_TARGET=solution ~/.venvs/ai-engineer/bin/python outils/check.py 00-fondations/02-outils/exercices/<dossier>` si l'outil l'accepte, sinon `cd` dans le dossier et `CHECK_TARGET=solution ~/.venvs/ai-engineer/bin/python -m pytest tests -q` ;
- `~/.venvs/ai-engineer/bin/ruff check` sur `solution/`, `starter/` et `tests/`.
Ne lance **pas** `check.py --production` (l'intégrateur le fait, un exercice à la fois) ; il te renverra les mutants survivants.

## Trace

Écris la partie « Exercice 0.2-exNN » dans `fabrication/00-fondations/02-outils/07-les-branches/journal-exNN.md` (un fichier par exercice, pour ne pas écrire à plusieurs dans le même fichier) : fonctions, ce que chaque test attrape, choix faits, doutes. Ne touche à aucun autre fichier partagé (fiche, glossaire, cours, leçons, autres exercices). Aucun commit.

## Pièges connus (à ne pas recopier de l'exercice 26)

- Adresse e-mail `@kara-karite.tg` : utilise `@example.com`.
- Identité réglée sans isoler la configuration globale de la machine.
