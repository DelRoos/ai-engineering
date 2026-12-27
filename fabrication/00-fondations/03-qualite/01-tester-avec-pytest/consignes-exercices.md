# Consignes communes aux exercices 0.3-ex01 à ex05 (chapitre 1, « Tester avec pytest »)

Décidées par l'intégrateur le 27 décembre 2026. Suis `outils/production/consignes/exercice.md`,
`docs/guide-pedagogique.md` § 5 et § 6, `docs/format-contenu.md` § 2.2, `templates/exercice/` et les
`regles-communes.md` de ce chapitre. Exemple relu et publié : `00-fondations/02-outils/exercices/42-tester-a-chaque-push/`.

## La particularité : l'apprenante écrit des tests

- `starter/` contient le code à tester, **donné et complet**, et un ou plusieurs fichiers de tests à
  écrire (`test_<module>.py`). Awa travaille dans `starter/` et peut y lancer `python -m pytest`.
- Chaque fonction de test à écrire existe déjà dans le starter, avec une docstring qui dit ce qu'elle
  vérifie et `raise NotImplementedError("À toi de jouer : …")`. Noms fixés par l'énoncé.
- `solution/` : les mêmes fichiers, avec les tests de référence. Le plus court possible.
- `tests/test_exercice.py` juge les tests d'Awa :
  1. le code donné n'a pas été modifié (comparaison des `ast.dump` avec une copie de référence rangée
     dans `tests/versions/` ; message : « ce sont les tests qu'on te demande d'écrire ») — sauf ex05 ;
  2. sur la version juste, tous ses tests réussissent, et ils sont bien tous là ;
  3. sur chaque **version fausse** (`tests/versions/<nom>.py`), au moins un test échoue. Le message dit
     le comportement qui n'est pas surveillé, sans donner le montant à tester ni le code.
     Vérifie aussi que l'échec vient d'un vrai résultat faux, pas d'une erreur d'import.
- **Chaque test de référence est le seul à attraper au moins une version fausse** : sinon, un test vidé
  de son contenu passe, et `check.py` le signale (« réponse qui ne calcule rien »).
- Un test valable écrit autrement (autres montants, autre ordre, `match` ou non, plusieurs `assert`)
  doit être accepté : ne juge que le comportement. Écris au moins une variante valable et vérifie-la.
- Copie `../lancer_tests.py` (dossier de fabrication du chapitre) dans `tests/` sans le modifier :
  `run_learner_tests(work_dir, target_dir, test_files, replacements)`. Chaque appel lance un pytest
  (0,3 à 1 s, plus sous charge) : 6 versions fausses au plus, une fixture de session par version, lancées
  en parallèle par 3 avec `ThreadPoolExecutor`. Les fichiers de `tests/versions/` ne s'appellent pas `test_*.py`.
- Les commandes de l'énoncé : aller dans `starter/`, `python -m pytest`, puis depuis la racine du dépôt
  `python outils/check.py 00-fondations/03-qualite/exercices/<dossier>`. Relève en vrai toute sortie citée.
- `check.py` affiche seulement les premiers messages : mets l'essentiel dans la première ligne.

## Règles de rédaction

- Front matter : `module: "0.3"`, `objectifs: [O1]`, difficulté 1, notions du tableau, statut `brouillon`.
  Fiche : module 0.3, `chapitre: 1` si le format le prévoit (regarde un exercice du 0.2).
- Règles métier et montants fictifs, dits inventés. **Pas** la grille de frais des leçons, sauf ex05.
  Commentaires en français (étape 0), noms en anglais. Seulement des notions déjà vues.
- Pas de `capsys`, `tmp_path`, `monkeypatch`, marqueurs autres que `parametrize`, ni couverture (chapitre 2).
- Indices : 3 niveaux, jamais un test complet qui résout une consigne.
- `requirements` : rien à installer.
- Trace : `journal-exNN.md` dans le dossier de fabrication du chapitre.

| Exercice | Dossier | Notions | Idée |
| --- | --- | --- | --- |
| 0.3-ex01 | `01-premiers-tests` | `pourquoi-tester`, `premier-test`, `lancer-pytest` | Une cagnotte de tontine à Douala : `tontine.py` avec une fonction simple (montant total versé selon le nombre de membres, la cotisation et une retenue de l'organisatrice). Trois tests nommés à écrire. L'énoncé guide pas à pas : lancer, lire l'échec `NotImplementedError`, écrire, lancer un seul test. |
| 0.3-ex02 | `02-choisir-ses-cas` | `bons-tests` | Tarif de bagages d'un car Abidjan–Bouaké, par tranches de poids. La règle est dans l'énoncé avec ses bornes ; Awa choisit les cas limites. Les versions fausses se trompent d'une borne chacune. |
| 0.3-ex03 | `03-tester-les-erreurs` | `pytest-raises` | Retrait d'une cagnotte ou validation d'un numéro de carnet : deux sortes d'erreurs (`ValueError`, exception personnalisée), message à vérifier avec `match`. Versions fausses : ne lève rien, mauvaise exception, bon type mais mauvaise raison, état modifié malgré le refus. |
| 0.3-ex04 | `04-partager-des-fixtures` | `fixtures-parametrize`, `conftest` | Un stock de pharmacie de quartier à Cotonou : `stock.py` (retirer, total), une fixture dans `conftest.py`, deux fichiers de tests qui l'utilisent. On vérifie qu'elle vient bien du `conftest.py` et que chaque test reçoit des données neuves (les tests passent dans l'ordre inverse et un par un). |
| 0.3-ex05 | `05-bilan-tester-les-frais` | tout le chapitre, surtout `parametrize` | Bilan sur le fil rouge : Mireille reçoit `fees.py` d'un collègue, avec **deux** bugs qui ne sont pas ceux des leçons (autre grille, à inventer : par exemple un plafond de frais et une borne). Awa écrit des tests paramétrés d'après la règle, trouve les bugs, corrige `fees.py`. On juge les tests (versions fausses) **et** la correction (cas cachés). |

## Contrôles à rendre

Pendant l'écriture : `~/.venvs/ai-engineer/bin/python outils/check.py <dossier> --cible solution`, puis
sans `--cible` (le starter doit échouer proprement), `ruff check` et `ruff format --check`. À la fin, une seule fois :
`~/.venvs/ai-engineer/bin/python outils/check.py <dossier> --production --details` (long : lance-le en arrière-plan
ou avec un délai de 10 minutes). Note la charge (`uptime`) avec les durées. Un mutant équivalent se note
au journal avec sa raison. N'écris rien hors du dossier de l'exercice et du journal ; aucun commit.
