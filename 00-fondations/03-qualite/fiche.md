---
id: "0.3"
titre: "Code de qualité"
parcours: "00-fondations"
promesse: "Écrire du code qu'on peut croire : testé avec pytest, débogué avec méthode, lisible par les autres, et assez rapide."
question_saut: "Tu écris déjà des tests avec pytest ?"
qcm: true
prerequis: ["0.1", "0.2"]
statut: brouillon
version: 1
mise_a_jour: 2026-11-25
---

# Fiche du module 0.3 — Code de qualité

## Extrait du programme

- **Contenu** : Tests avec pytest, débogage, lisibilité, documentation, notions d'algorithmique (complexité, listes, dictionnaires)
- **Exercice clé** : Couvrir un module existant à 80 % de tests

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Écrire des tests pytest qui couvrent les cas normaux, les cas limites et les erreurs. | ex01 à ex05, ex06 à ex10, qcm |
| O2 | Mesurer la couverture de tests d'un module. | ex06 à ex10, exercice clé (ex33), qcm |
| O3 | Trouver et corriger un bug avec méthode (trace d'erreur, débogueur). | ex11 à ex13, qcm |
| O4 | Rendre un code lisible : noms, fonctions courtes, documentation. | ex17 à ex21, qcm |
| O5 | Estimer la complexité d'un algorithme et choisir la bonne structure de données. | ex14 à ex16, ex22 à ex25, ex26 à ex29, qcm |
| O6 | Modifier un code sans le casser, grâce aux tests. | ex30 à ex32, exercice clé (ex33), qcm |
| O7 | Livrer un projet installable en une commande, vérifié automatiquement à chaque push. | ex34 à ex38, qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Tester avec pytest | 5 |
| 2 | Des tests utiles | 5 |
| 3 | Déboguer | 3 |
| 4 | Mesurer les performances | 3 |
| 5 | Un code lisible | 5 |
| 6 | Algorithmique | 4 |
| 7 | Structures de données | 4 |
| 8 | Améliorer sans casser | 4 |
| 9 | Livrer un projet Python | 5 |

## Notions, dans l'ordre

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `pourquoi-tester` | Pourquoi tester : le bug qui coûte cher | O1 |
| 1 | `premier-test` | Ton premier test avec pytest | O1 |
| 1 | `lancer-pytest` | Lancer pytest : options et choix des tests | O1 |
| 1 | `bons-tests` | Cas normaux, cas limites, cas d'erreur | O1 |
| 1 | `pytest-raises` | Vérifier qu'une erreur est levée | O1 |
| 1 | `fixtures-parametrize` | Préparer les données d'un test : les fixtures | O1 |
| 1 | `conftest` | Partager des fixtures : conftest.py | O1 |
| 1 | `parametrize` | Un test, plusieurs cas : parametrize | O1 |
| 2 | `couverture` | Mesurer la couverture de tests | O2 |
| 2 | `tester-fichiers` | Tester du code qui lit des fichiers | O1 |
| 2 | `capsys` | Tester ce qu'un programme affiche | O1 |
| 2 | `monkeypatch` | Remplacer une dépendance pendant un test | O1 |
| 2 | `marqueurs` | Marquer, sauter et accepter un échec : mark, skip, xfail | O1 |
| 2 | `doctest` | Des exemples qui sont aussi des tests : doctest | O1 |
| 2 | `organiser-tests` | Organiser ses tests | O1 |
| 2 | `tdd` | Écrire le test avant le code | O1 |
| 3 | `trace-erreur` | Lire une trace d'erreur et localiser un bug | O3 |
| 3 | `debogueur` | Le débogueur de VS Code : points d'arrêt et pas à pas | O3 |
| 3 | `pdb` | Déboguer dans le terminal : pdb et breakpoint() | O3 |
| 3 | `logging` | Garder une trace avec logging | O3 |
| 3 | `methode-debogage` | Une méthode pour trouver n'importe quel bug | O3 |
| 4 | `mesurer-temps` | Mesurer le temps d'un programme | O5 |
| 4 | `profiler-code` | Trouver ce qui ralentit : cProfile | O5 |
| 4 | `memoire-programme` | Mesurer la mémoire d'un programme | O5 |
| 4 | `timeit` | Comparer deux versions d'un code : timeit | O5 |
| 4 | `optimiser-boucles` | Accélérer une boucle : les bons réflexes | O5 |
| 5 | `nommer` | Bien nommer variables et fonctions | O4 |
| 5 | `fonctions-courtes` | Des fonctions courtes, sans répétition | O4 |
| 5 | `odeurs-code` | Reconnaître du code difficile à maintenir | O4 |
| 5 | `gerer-erreurs` | Gérer les erreurs : quand lever, quand attraper | O4 |
| 5 | `documenter` | Documenter le code : docstrings et commentaires utiles | O4 |
| 5 | `readme` | Écrire un bon README | O4 |
| 5 | `mypy` | Vérifier les types avec mypy | O4 |
| 6 | `complexite` | La complexité : O(1), O(n), O(n²) | O5 |
| 6 | `complexite-memoire` | La complexité en mémoire | O5 |
| 6 | `chercher` | Chercher dans une liste ou dans un dictionnaire | O5 |
| 6 | `dichotomie` | Chercher vite dans une liste triée : la dichotomie | O5 |
| 6 | `algos-tri` | Comment trier : les algorithmes de tri | O5 |
| 6 | `recursivite` | La récursivité | O5 |
| 7 | `tables-hachage` | Comment marche un dictionnaire : les tables de hachage | O5 |
| 7 | `piles-files` | Les piles et les files | O5 |
| 7 | `tas` | Garder le plus petit sous la main : le tas (heapq) | O5 |
| 7 | `graphes` | Les graphes : des nœuds et des liens | O5 |
| 7 | `parcours-graphe` | Parcourir un graphe en largeur et en profondeur | O5 |
| 7 | `structures` | Choisir la bonne structure de données | O5 |
| 8 | `refactoriser` | Refactoriser sans casser grâce aux tests | O6 |
| 8 | `revue-code` | Relire ton code comme un relecteur | O6 |
| 8 | `tests-avant-refactoriser` | Poser des tests avant de modifier un code ancien | O6 |
| 8 | `extraire-fonction` | Extraire une fonction, renommer, déplacer : les gestes sûrs | O6 |
| 8 | `dette-technique` | La dette technique : la repérer et la rembourser | O6 |
| 9 | `pyproject` | Décrire ton projet : pyproject.toml | O7 |
| 9 | `point-entree` | Une commande installable en une ligne | O7 |
| 9 | `pre-commit` | Vérifier avant chaque commit : pre-commit | O7 |
| 9 | `ci-tests` | Lancer tes tests à chaque push : l'intégration continue | O7 |
| 9 | `versions-semantiques` | Numéroter ses versions : le versionnage sémantique | O7 |
| 9 | `release` | Publier une version : tags et releases | O7 |
| 9 | `licence-projet` | Choisir une licence pour ton projet | O7 |
| 9 | `publier-pypi` | Publier un paquet sur PyPI | O7 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| test unitaire, assert | A | `premier-test` |
| pytest | A | `premier-test` |
| cas limite (edge case) | A | `bons-tests` |
| fixture, paramétrer | A | `fixtures-parametrize` |
| couverture (coverage) | A | `couverture` |
| bug, débogueur (debugger), point d'arrêt (breakpoint) | A | `debogueur` |
| docstring, README | A | `documenter` |
| complexité, notation O | B | `complexite` |
| refactoriser (refactoring) | A | `refactoriser` |
| paramétrer (parametrize) | A | `parametrize` |
| tmp_path | A | `tester-fichiers` |
| monkeypatch, double de test (mock) | A | `monkeypatch` |
| TDD (développement piloté par les tests) | A | `tdd` |
| logging, niveau de log | A | `logging` |
| mypy, vérification de types | A | `mypy` |
| dichotomie (binary search) | A | `dichotomie` |
| algorithme de tri | B | `algos-tri` |
| récursivité, cas de base | B | `recursivite` |
| pile (stack), file (queue) | A | `piles-files` |
| pyproject.toml, paquet (package) | A | `pyproject` |
| point d'entrée (entry point) | A | `point-entree` |
| pre-commit, hook | A | `pre-commit` |
| intégration continue (CI) | A | `ci-tests` |
| tag, release, version sémantique | A | `release` |

## Fil rouge et ancrage local

- **Situation** : un service de mobile money à Yaoundé calcule les frais de chaque transfert. Une erreur d'arrondi fait payer trop cher certains clients. Tu reprends ce code : tu le testes, tu trouves le bug, tu le rends lisible et rapide.
- **Personnages** : Mireille, développeuse de l'équipe, et les clients qui se plaignent au guichet.
- **Données utilisées** : une grille de frais fictive et un fichier de 10 000 transferts fictifs générés pour le cours (moins de 1 Mo).

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 0.3-ex01 à ex05 | Tester avec pytest | O1 | 1 | non |
| 0.3-ex06 à ex10 | Des tests utiles | O1, O2 | 1 | non |
| 0.3-ex11 à ex13 | Déboguer | O3 | 1 | non |
| 0.3-ex14 à ex16 | Mesurer les performances | O5 | 2 | non |
| 0.3-ex17 à ex21 | Un code lisible | O4 | 2 | non |
| 0.3-ex22 à ex25 | Algorithmique | O5 | 2 | non |
| 0.3-ex26 à ex29 | Structures de données | O5 | 2–3 | non |
| 0.3-ex30 à ex32 | Améliorer sans casser | O6 | 2–3 | non |
| 0.3-ex33 | Exercice clé : couvrir un module existant à 80 % de tests | O2, O6 | 3 | non |
| 0.3-ex34 à ex38 | Livrer un projet Python | O7 | 2–3 | non |

## Ressources matérielles

- **RAM maximale** : moins de 300 Mo.
- **Téléchargements** : aucun en dehors de la formation.
- **Temps de calcul le plus long** : quelques secondes pour comparer deux algorithmes sur 10 000 lignes.
- **Dépendances nouvelles** : pytest-cov, mypy et pre-commit (quelques Mo en tout).
- **API payante** : aucune.

## Point de contrôle sécurité et éthique

Un calcul d'argent faux fait du tort à de vraies personnes : la notion `pourquoi-tester` part de ce cas. Pas d'autre point.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Documentation de pytest](https://docs.pytest.org/) | anglais | documentation | MIT | Les fixtures, la paramétrisation et toutes les options. |
| [Problem Solving with Algorithms and Data Structures](https://runestone.academy/ns/books/published/pythonds3/index.html) | anglais | livre interactif | gratuit en ligne | Les algorithmes et structures de données, en Python. |
| [VisuAlgo](https://visualgo.net/fr) | français | outil en ligne | gratuit | Voir les algorithmes de tri et de graphe en animation. |
| [Python Packaging User Guide](https://packaging.python.org/en/latest/) | anglais | documentation | CC BY-SA 3.0 | Créer, construire et publier un paquet Python. |
| [Choisir une licence](https://choosealicense.com/) | anglais | guide | CC BY 3.0 | Choisir la licence de son projet en trois questions. |

## Circuit

- [x] 1. Fiche validée par le mainteneur — date : 2026-12-27
- [ ] 2. Solution et tests (passent sur solution, échouent sur starter) — date :
- [ ] 3. Cours — date :
- [ ] 4. Exercices (énoncés, indices, starters) — date :
- [ ] 5. QCM (valide contre le schéma) — date :
- [ ] 6. Grille — sans objet
- [ ] 7. Relecture élève — date :
- [ ] 8. Relecture expert — date :

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| 2026-12-27 | 8 (expert), chapitre 1 | les 8 leçons | 0 bloquant ; faits à préciser, sorties et tournures | Corrigé par les rédacteurs, rapports dans `fabrication/` |
| 2026-12-27 | 7 (élève), chapitre 1 | `cours/01-tester-avec-pytest.mdx` | 0 bloquant, 3 gênants, 7 points de confort | Corrigé, sauf un point refusé (voir le journal du chapitre) |
| 2026-12-27 | 8 (expert), chapitre 1 | `qcm/01-tester-avec-pytest.yaml` | 0 bloquant, 3 importants, 5 mineurs | 2 questions remplacées, 5 retouchées, 1 gardée |
| 2026-12-27 | 8 (expert), chapitre 2 | les 8 leçons | 0 bloquant ; règles mal suivies, nuances et sorties à préciser | Corrigé, rapports dans `fabrication/` |
| 2026-12-27 | 7 (élève), chapitre 2 | `cours/02-des-tests-utiles.mdx` | 0 bloquant, 3 gênants, 6 mineurs | Corrigé, sauf la répétition de la préparation, gardée (voir le journal du chapitre) |
| 2026-12-27 | 8 (expert), chapitre 2 | `qcm/02-des-tests-utiles.yaml` | 0 bloquant, 6 importants, 1 mineur | 6 questions réécrites, 1 retouchée |
| 2026-12-27 | 8 (expert), chapitre 3 | les 5 leçons | 0 bloquant ; différences avec Python 3.12, gestes et nuances à préciser | Corrigé, rapports dans `fabrication/` |
| 2026-12-27 | 7 (élève), chapitre 3 | `cours/03-deboguer.mdx`, ex11 à ex13 | 0 bloquant, 1 important, 8 mineurs | Tout est corrigé |
| 2026-12-27 | 8 (expert), chapitre 3 | `qcm/03-deboguer.yaml` | 0 bloquant, 2 importants, 5 mineurs | 3 questions réécrites, 3 retouchées |
| 2026-12-27 | 8 (expert), chapitre 4 | les 5 leçons | 1 bloquant (code en ligne trop long pour un téléphone) ; but chiffré, durées et différences avec Python 3.12 à préciser | Corrigé, rapports dans `fabrication/` |
| 2026-12-27 | 7 (élève), chapitre 4 | `cours/04-mesurer-les-performances.mdx`, ex14 et ex15 | 0 bloquant, 1 important, 9 mineurs | Corrigé, sauf deux mots déjà expliqués dans le texte |
| 2026-12-27 | 8 (expert), chapitre 4 | `qcm/04-mesurer-les-performances.yaml` | 0 bloquant, 3 importants, 4 mineurs | Tout est corrigé |

## Points à vérifier

- TODO(vérifier) : choisir le « module existant » de l'exercice clé (code du fil rouge, d'environ 150 lignes, sans tests).
- TODO(vérifier) : compléter le vocabulaire des notions ajoutées par la seconde passe d'audit (25/11/2026), en vérifiant chaque terme dans docs/glossaire.md.
