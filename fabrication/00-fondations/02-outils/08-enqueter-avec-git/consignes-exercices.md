# Consignes communes aux exercices 0.2-ex32 à ex34 (chapitre 8, « Enquêter avec Git »)

Décidées par l'intégrateur le 26 décembre 2026. Elles reprennent celles du chapitre 7
(`../07-les-branches/consignes-exercices.md`) et ajoutent ce que les contrôles de production de
ex27 à ex31 ont appris (« Leçons du chapitre 7 »). Chaque rédacteur d'exercice les suit en plus de
`outils/production/consignes/exercice.md` (sa consigne principale, à suivre comme liste de contrôle).

## Répartition des exercices

| Exercice | Dossier | Notions entraînées | Idée |
| --- | --- | --- | --- |
| 0.2-ex32 | `32-enqueter-dans-l-historique` | `blame`, `git-log-avance` | Fonctions qui disent qui a écrit une ligne et dans quel commit (`git blame --porcelain` ou `-L`), quels commits ont ajouté ou retiré un texte (`git log -S`), et ce que contenait un fichier à un commit donné (`git show <commit>:<fichier>`). |
| 0.2-ex33 | `33-trouver-le-commit-fautif` | `bisect` | Une fonction qui trouve le premier commit fautif entre un bon et un mauvais commit, avec `git bisect run` et un petit script de test, et qui laisse toujours le dépôt hors bisect (`git bisect reset`), même en cas d'erreur. |
| 0.2-ex34 | `34-retrouver-et-chercher` | `reflog`, `git-grep` | Une fonction qui retrouve dans le reflog un commit qu'aucune branche ne désigne plus et le remet sous un nom de branche ; une fonction qui cherche un motif dans une version passée avec `git grep -n <motif> <commit>` et renvoie des triplets (fichier, numéro de ligne, texte). |

Les noms exacts des fonctions, leurs arguments et leurs retours sont à toi, tant que l'énoncé les
décrit précisément. L'exercice n'exige rien que les leçons du chapitre n'enseignent.

## À lire avant d'écrire

- `AGENTS.md` § 3 à 7 et § 10 ; `docs/guide-pedagogique.md` § 5 et § 6 ; `docs/format-contenu.md` § 2.2 (front matter de `ENONCE.md`).
- `templates/exercice/` (modèle à copier).
- Modèles de forme relus et contrôlés : `00-fondations/02-outils/exercices/29-rebase-et-cherry-pick/` (scènes construites une fois puis copiées) et `27-branches-et-fusion/`.
- Les leçons que ton exercice entraîne, dans `fabrication/00-fondations/02-outils/08-enqueter-avec-git/<notion>/lecon.mdx`, et le chapitre assemblé `00-fondations/02-outils/cours/08-enqueter-avec-git.mdx`.

## Règles

1. **Ordre** : `solution/exercice.py`, puis `tests/conftest.py` (copié du modèle) et `tests/test_exercice.py`, puis `starter/exercice.py`, puis `ENONCE.md`, puis `indices.md`.
2. **Étape 0** : Python 3.11+, PEP 8, noms en anglais, **commentaires et docstrings en français**, messages d'erreur (`ValueError`, `assert`) en français. Pas d'assistant de code IA.
3. **Git dans les tests** : chaque test travaille dans un dépôt de `tmp_path`, créé avec `git init -b main` et une identité **locale** : `Koffi Mensah <koffi@example.com>` ou `Aïcha Diallo <aicha@example.com>`. Isole la configuration de la machine : `GIT_CONFIG_GLOBAL` = fichier vide, `GIT_CONFIG_NOSYSTEM=1`, `GIT_PAGER=cat`, `GIT_EDITOR=true`, `LANG=C`, `LC_ALL=C`. Aucune commande n'ouvre d'éditeur ni n'attend une saisie. Les tests peuvent fixer les dates des commits (`GIT_AUTHOR_DATE`, `GIT_COMMITTER_DATE`) pour avoir un historique stable ; l'énoncé ne demande jamais à Awa de le faire.
4. **Ne dépends pas du texte exact des messages de Git** (Awa a Git 2.53, la machine de contrôle 2.54). Vérifie l'**état** : `git rev-parse`, `git rev-list`, `git log --format=…`, `git status --porcelain`, `git branch --list`, présence de `.git/BISECT_LOG` ou `.git/BISECT_START`, contenu des fichiers.
5. **Tests solides** : chaque `assert` a un message en français (attendu, obtenu, piste). Valeurs **différentes** de celles de l'énoncé. Cas limites et cas d'erreur (`pytest.raises(ValueError)`). Pas de test qui vérifie seulement un type, un `print`, ou une valeur recopiée de l'énoncé. Pense aux mutants : bon et mauvais commit inversés, option oubliée (`-n`, `-S`, `--porcelain`), mauvaise entrée du reflog (`HEAD@{0}` au lieu de celle d'avant), `bisect reset` oublié, liste vide renvoyée.
6. **Limites** : moins de 30 secondes et moins de 1 Go pour tous les tests de l'exercice ; aucun accès réseau ; aucune dépendance hors bibliothèque standard et pytest.
7. **Sécurité** : jamais `rm -rf`, `git clean`, `git push` ; `git reset --hard` seulement dans le dépôt temporaire d'un test qui prépare une perte volontaire (ex34). Toutes les commandes tournent avec `cwd=` le dépôt temporaire. Le starter et la solution n'écrivent que dans le dossier passé en argument.
8. **Starter** : même signature que la solution, corps `raise NotImplementedError("À toi de jouer : …")`, se charge sans erreur. Il peut garder une petite fonction d'aide `_run_git` déjà écrite si l'énoncé le dit.
9. **ENONCE.md** : front matter (`id`, `titre`, `module: "0.2"`, `objectifs: [O4]`, `difficulte`, `type: exercice`, `statut: brouillon`, `version: 1`, `mise_a_jour: <date du jour>`), contexte du fil rouge (Koffi et Aïcha, Lomé, site de la coopérative de karité de Kara), ce qu'il faut faire fonction par fonction, un exemple d'appel, la commande de vérification `python outils/check.py 00-fondations/02-outils/exercices/<dossier>`, « Si tu bloques ». Phrases de 20 mots au plus, tutoiement, termes conformes à `docs/glossaire.md`. Jamais le verbe « commiter ». Jamais le code de la solution. Un hash cité dans une phrase : 7 caractères.
10. **indices.md** : 3 indices dépliables (`<details>`), du plus léger au plus précis, **jamais une ligne de la solution** (l'outil `fuite-solution` les détecte : décris la démarche en phrases), plus un indice sur l'erreur la plus probable.
11. **Chemins** : aucun chemin réel de ta machine dans les fichiers gardés.

## Leçons du chapitre 7 (contrôles de production du 26 décembre 2026)

- **Temps.** Sur la machine de contrôle, chaque commande Git coûte environ 0,1 s. Compte les appels. Construis chaque scène de test **une seule fois par session** (fixture `scope="session"`, avec sa propre isolation de Git par `pytest.MonkeyPatch.context()`), puis donne à chaque test une copie (`shutil.copytree`) : voir `29-rebase-et-cherry-pick/tests/test_exercice.py`. Vise moins de 15 s pour la solution.
- **Dossier qui n'est pas un dépôt.** Si l'énoncé demande de vérifier que le dossier contient `.git`, teste aussi un **sous-dossier** d'un dépôt : Git y remonterait au dépôt parent.
- **Échec d'une commande Git.** Si la solution lève `ValueError` quand Git échoue, prévois un test qui fait vraiment échouer Git (commit inexistant, motif introuvable selon ce que dit l'énoncé), sinon ce `raise` n'est jamais vérifié.
- **Mutants équivalents.** Un `raise` suivi d'un refus de Git qui lève la même `ValueError` ne se tue pas sans tester le texte du message. Note-le dans ton journal au lieu de tester le texte.

## Contrôles que tu lances toi-même

- `~/.venvs/ai-engineer/bin/python outils/check.py 00-fondations/02-outils/exercices/<dossier>` (starter : doit échouer proprement) ;
- `cd` dans le dossier de l'exercice, puis `CHECK_TARGET=solution ~/.venvs/ai-engineer/bin/python -m pytest tests -q -p no:cacheprovider --durations=5` (solution au vert, durée notée) ;
- `~/.venvs/ai-engineer/bin/ruff check` sur `solution/`, `starter/` et `tests/`.
Ne lance **pas** `check.py --production` (l'intégrateur le fait, un exercice à la fois, machine au repos) ; il te renverra les mutants survivants.

## Trace

Écris la partie « Exercice 0.2-exNN » dans `fabrication/00-fondations/02-outils/08-enqueter-avec-git/journal-exNN.md` (un fichier par exercice) : fonctions, ce que chaque test attrape, nombre d'appels à Git et durée, choix faits, doutes. Ne touche à aucun autre fichier partagé (fiche, glossaire, cours, leçons, autres exercices). Aucun commit.
