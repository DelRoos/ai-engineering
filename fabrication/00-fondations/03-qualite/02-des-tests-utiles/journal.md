# Journal du chapitre 2 « Des tests utiles » (module 0.3)

## Chapitre (cadre, assemblage) — 2026-12-27

- 8 leçons écrites par 8 rédacteurs, relues une par une par un expert (0 bloquant partout), corrigées. Cadre écrit par l'intégrateur.
- Glossaire : 14 termes ajoutés, « dépendance » complété.
- `contenu.py --executer` : 0 bloquant.

## Relecture élève (étape 7) — 2026-12-27

Rapport `relecture-eleve-chapitre-2.md` : 0 bloquant, 3 gênants, 6 mineurs. Awa a lu le chapitre et ses mini-exercices, dont 6 sur 16 après avoir vu la réponse. Awa n'a pas fait les exercices 06 à 10, encore en écriture. Corrections faites par l'intégrateur :

| Point | Correction |
| --- | --- |
| Gênant, 2.6, « le premier », « le second » | Les deux fonctions sont nommées |
| Gênant, 2.1, test de Salif sans fichier | Fichier et place indiqués |
| Gênant, 2.1, test du client ordinaire | Fonction entière donnée, avec le fichier |
| Mineur, 2.1, `index.html` | Dossier à ouvrir indiqué |
| Mineur, 2.1, ligne `ERROR: Coverage failure` | Annoncée ; sortie rejouée |
| Mineur, 2.1, script lancé à part | Phrase supprimée |
| Mineur, 2.2, exemple `cp1252` | Réécrit sans hypothèse |
| Mineur, cadre, « en dur », « docstring » | Phrase simplifiée ; « docstring », déjà vu au module 0.1, retiré du vocabulaire |
| Mineur, préparation répétée | **Gardée** : chaque leçon peut se reprendre seule, règle du chapitre 1 |

Ajout de l'intégrateur en 2.7 : avec `testpaths = ["tests"]`, pytest ne cherche plus les exemples doctest placés à la racine. Trouvé par l'auteur de l'exercice 09, vérifié par un essai (2 tests sans le réglage, 1 avec).

## Relecture expert du QCM — 2026-12-27

Rapport `relecture-expert-qcm.md` : 0 bloquant, 6 importants, 1 mineur ; tout est appliqué (détail dans `journal-qcm.md`).

## Contrôle de production des exercices — 2026-12-27

Lanceur de session du chapitre 1 : mêmes cas que `check.py --production`, trois à la fois, dépassements comptés à part. Aucun dépassement. Les versions fausses non détectées sont équivalentes : une autre valeur du même côté du bord, même résultat.

| Exercice | Durée de la solution | Versions fausses détectées | Réponses bidon acceptées |
| --- | --- | --- | --- |
| ex06 | 6,9 s | 37 / 44 (7 équivalentes) | 0 / 67 |
| ex07 | 4,4 s | 22 / 22 | 0 / 96 |
| ex08 | 3,5 s | 37 / 43 (6 équivalentes) | 0 / 71 |
| ex09 | 4,2 s | 18 / 18 | 0 / 68 |
| ex10 | 3,2 s | 45 / 58 (13 équivalentes) | 0 / 36 |

## Test visuel — 2026-12-27

`visuel.py 0.3 --chapitre 2` : 0 bloquant, 0 alerte. Les 8 schémas ont été regardés en entier.
