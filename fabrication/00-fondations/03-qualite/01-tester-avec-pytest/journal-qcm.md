# Journal du QCM du chapitre 1 (0.3)

Écrit le 27 décembre 2026. 18 questions, `0.3-q01` à `0.3-q18`, objectif O1. Non relu.

## Relevés

Python 3.14.8, pytest 9.0.3, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Chaque dossier `qNN` contient le code montré, et un dossier par distracteur essayé. Les blocs de code et de sortie du QCM ont été comparés ligne à ligne aux relevés. Les sorties sont des extraits, sans retouche.

## Preuves

| Question | Notion | Phrase du cours | Relevé |
| --- | --- | --- | --- |
| 0.3-q01 | `pourquoi-tester` | « Le résultat attendu se calcule avec la règle, jamais en recopiant la sortie du programme. » | q01 : 100 pages → 2500, 99 pages → 2475, 100 × 15 = 1500 |
| 0.3-q02 | `pourquoi-tester` | « ajoute d'abord son cas au script, et vois-le échouer » | q02 : quatre cas justes, 60 sacs → 3 au lieu de 2 |
| 0.3-q03 | `premier-test` | « Python ne garde que le second, et le premier n'est jamais lancé. » | q03 : `collected 2 items` ; q03b (noms différents) : 3 |
| 0.3-q04 | `premier-test` | « À gauche, ce que le code a donné. À droite, ce que tu attendais. » | q04 |
| 0.3-q05 | `lancer-pytest` | « Un test en sort quand il réussit » (liste des échecs connus) | q05 (v2, rejoué par l'expert) : premier `--lf`, 1 failed 1 passed ; second, `rerun previous 1 failure`, un seul test |
| 0.3-q06 | `lancer-pytest` | « `-k` regarde aussi le nom du fichier » | q06 : `--collect-only -q`, puis `-k` : 2 passed, 4 deselected |
| 0.3-q07 | `lancer-pytest` | « La panne arrive à l'étape 1, donc même les trois tests de `test_fees.py` ne sont pas lancés. » | q07 : code 2 ; `test_sales.py` seul : 2 passed. Extrait : trace interne coupée (chemins réels) |
| 0.3-q08 | `bons-tests` | « Pour chaque bord, tu testes la dernière valeur d'une famille et la première de la suivante » | q08 : quatre bugs essayés sur les quatre séries ; seule c les voit tous |
| 0.3-q09 | `bons-tests` | « S'ils restent tous verts, il manque un cas ou une vérification » | q09 : `< 5` 1 rouge, `<= 6` 0 rouge, `>= 5` 2 rouges, `1_100` 1 rouge |
| 0.3-q10 | `bons-tests` | « le premier qui échoue l'arrête. Tu ne sais alors rien des suivants. » | q10 |
| 0.3-q11 | `pytest-raises` | « Doit-elle vraiment être refusée ? Si oui, le bug est dans le code testé. » | q11 rouge ; `>=` vert ; 9 vert ; `Exception` rouge ; `match` rouge (DID NOT RAISE) |
| 0.3-q12 | `pytest-raises` | « Enfin, chaque appel remplit une seule condition de refus. » | q12 rouge ; `paid=True` vert ; 60 rouge ; `Exception` rouge ; match « billet non payé » vert |
| 0.3-q13 | `fixtures-parametrize` | « Par défaut, elle est exécutée de nouveau pour chaque test » | q13 : 2 passed |
| 0.3-q14 | `fixtures-parametrize` | « il reprend la fixture après le `yield`, pour le nettoyage. » | q14 (v2, rejoué par l'expert) : 1 failed, 1 passed ; fichier créé 2 fois, supprimé 2 fois, rien ne reste |
| 0.3-q15 | `conftest` | « place-la dans le `conftest.py` du dossier qui les contient tous » | q15 : racine 2 passed ; market et port 1 erreur ; fixtures.py 2 erreurs |
| 0.3-q16 | `conftest` | « 2, une par fichier » | q16 : préparations comptées : module 3, session 1, function 30 (durée calculée × 3 s, non mesurée) |
| 0.3-q17 | `parametrize` | « Un échec arrête ce test-là, pas les autres. » | q17 (v2) : 2 failed, 5 passed ; boucle : 1 failed, 1 passed |
| 0.3-q18 | `parametrize` | « tu ajoutes un `if` dans le test pour traiter certains cas autrement. Écris alors un second test. » | q18 vert ; deux tests : 3 passed ; `id` vert ; boucle verte ; `(0, 0)` : 1 failed |

## Équilibre

Bonne réponse : a 4, b 5, c 5, d 4. Longueur : la plus longue 1 fois, la plus courte 3 fois, choix de même longueur 2 fois, entre les deux 12 fois. Niveaux : 1 × 5, 2 × 9, 3 × 4.

## Contrôle

`outils/qcm.py … --valider` : 0 bloquant, 0 alerte.

## Corrections après relecture expert — 2026-12-27

Rapport : `audits/relecture-qcm-expert.md` (0 bloquant, 3 importants, 5 mineurs). Version d'avant : `audits/qcm-v1.yaml`. Identifiants et places des bonnes réponses inchangés.

- q05 et q14 : remplacées (elles reprenaient un exemple du cours).
- q17 : une ligne de plus, le bilan n'est plus celui du cours.
- q01 et q09 : « FCFA » en entier. q10 : prix en millimes. q06 : extrait annoncé, explication de a précisée.
- q12 : gardée, comme l'expert le conseille.
