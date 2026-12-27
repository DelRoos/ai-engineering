# Consignes communes aux exercices 0.3-ex06 à ex10 (chapitre 2, « Des tests utiles »)

Décidées par l'intégrateur le 27 décembre 2026. Les consignes du chapitre 1
(`../01-tester-avec-pytest/consignes-exercices.md`) valent ici : l'apprenante écrit des tests, jugés sur un
code juste et sur des versions fausses. Lis aussi `outils/production/consignes/exercice.md`, défauts compris,
et les exercices `01-premiers-tests`, `03-tester-les-erreurs` et `05-bilan-tester-les-frais` pour le modèle.

## Règles

- Dossiers dans `00-fondations/03-qualite/exercices/`, identifiants `0.3-ex06` à `0.3-ex10`, difficulté 1,
  statut `brouillon`, `mise_a_jour: 2026-12-27`. Titre court.
- Outil commun `lancer_tests.py` (ce dossier) : copie-le tel quel dans `tests/`.
- **`outils/check.py` n'a pas pytest-cov** (ni la CI) : aucun test de l'exercice n'importe `pytest_cov` ou
  `coverage`. L'énoncé peut demander à Awa de lancer `--cov` elle-même (installé en leçon 2.1).
- Chaque test demandé est jugé : il doit être le seul à voir au moins une version fausse, ou être jugé à part
  (modèle : `spy.py` et `wrong.py` d'ex05). Un test vidé, sans `assert`, ou une réponse qui ne calcule rien est refusé.
- Pytest imbriqués : 8 lancements au plus sur la solution, 3 à la fois, arrêt au premier problème, un seul
  message clair. Solution sous 10 s machine calme.
- Tout doit donner le même résultat quel que soit le jour, l'heure et le fuseau.
- Une réponse juste écrite autrement est acceptée ; essaie au moins trois variantes justes.
- L'énoncé ne donne jamais un test complet, ne reprend pas un exemple des leçons et n'impose rien qu'il n'ait dit.
- Règles et montants inventés, dits comme tels. Un pays et des prénoms différents par exercice.
- N'écris que dans ton dossier d'exercice et `journal-exNN.md` d'ici. Retire tes caches. Aucun commit.
- **Ne lance pas `check.py --production`** : l'intégrateur le fait. Lance `check.py` sur la solution et sur le
  starter, `ruff check` et `ruff format --check` sur `solution` et `tests`.

| Exercice | Dossier | Notions | Idée |
| --- | --- | --- | --- |
| 0.3-ex06 | `06-trouver-les-oublis` | `couverture` | Une coopérative de cacao à San-Pédro paie les sacs selon leur qualité et leur humidité : `cocoa.py`, une fonction avec 4 ou 5 branches dont un refus. `test_cocoa.py` est donné avec deux tests qui laissent des lignes non lancées. Awa lance `--cov --cov-report=term-missing --cov-branch`, lit `Missing`, ajoute les tests qui manquent (noms fixés). Une version fausse par oubli. L'énoncé rappelle que 100 % ne prouve pas que les résultats sont justes : une version fausse ne se voit qu'avec un résultat calculé à la main. |
| 0.3-ex07 | `07-tester-un-fichier` | `tester-fichiers`, `capsys` | Un forage à Zinder : `readings.py` lit un CSV de relevés de compteur, écrit un bilan, et `show_alert` affiche une alerte (sortie ou erreur). Awa écrit les tests avec `tmp_path` et `capsys`. On vérifie aussi que ses tests ne laissent aucun fichier hors de `tmp_path`. |
| 0.3-ex08 | `08-remplacer-la-date` | `monkeypatch` | Une bibliothèque de quartier à Lubumbashi : l'amende dépend du nombre de jours de retard, donc d'aujourd'hui (`get_today`). Tests avec `monkeypatch`. La correction rejoue ses tests à deux dates différentes (elle remplace la date du système) : un test qui dépend du vrai jour est refusé. |
| 0.3-ex09 | `09-trier-et-documenter` | `marqueurs`, `doctest`, `organiser-tests` | Le petit projet d'une radio locale à Bobo-Dioulasso : `duration.py` avec une docstring dont un exemple est faux (à corriger), un test lent à marquer et un marqueur à enregistrer dans `pytest.toml`, un bug connu à marquer `xfail` avec sa raison, et un fichier de tests à ranger dans `tests/`. On juge le résultat des lancements (`-m "not slow"`, `--doctest-modules`, `-ra`), pas la forme du fichier. |
| 0.3-ex10 | `10-bilan-test-dabord` | `tdd` et tout le chapitre | Bilan. Règle nouvelle, donnée en français : le prix d'une course de moto-taxi à Cotonou (prise en charge, prix au kilomètre entamé, supplément de nuit, refus). `ride.py` ne contient que la signature. Awa écrit d'abord ses tests, puis le code. On juge les tests (version juste, versions fausses) **et** le code (cas cachés calculés à la main). |
