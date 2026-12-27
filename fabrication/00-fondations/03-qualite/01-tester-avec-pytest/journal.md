# Journal du chapitre 1 « Tester avec pytest » (module 0.3)

## Chapitre (cadre, assemblage) — 2026-12-27

- 8 leçons écrites par 8 rédacteurs, relues une par une par un expert (0 bloquant partout), corrigées. Cadre écrit par l'intégrateur. Assemblage sans alerte.
- Le vocabulaire est dans le cadre seulement : les blocs `<Vocabulaire>` des leçons ont été retirés.
- Glossaire : 11 termes ajoutés, « test » et « edge case » révisés.
- `visuel.py 0.3 --chapitre 1` : 0 bloquant ; 4 alertes, toutes le même débordement sur téléphone (node id long dans une phrase, leçon 1.3), corrigé par un bloc de code. Les 8 schémas ont été regardés en entier.

## Relecture élève (étape 7) — 2026-12-27

Rapport `relecture-eleve-chapitre-1.md` : 0 bloquant, 3 gênants, 7 points de confort. Mini-exercices conformes, mais faits après avoir vu les solutions. Corrections faites par l'intégrateur :

| Point | Correction |
| --- | --- |
| Gênant, 1.3, `ERROR` ou `FAILED` | « Cause » réécrite : aucun test n'a tourné |
| Gênant, longueur | Cadre : une ou deux leçons par séance, avec des points d'arrêt |
| Gênant, répétitions | Même préparation courte dans les leçons 1.3 à 1.8 ; elles disent si `fees.py` change |
| Confort, 1.4, trois valeurs | Raison ajoutée : un cas normal voit l'erreur |
| Confort, 1.3, 3 tests sur 6 et `collected 2 items` | Phrases précisées |
| Confort, 1.5, `During handling…` et `as excinfo` | Expliqués ou annoncés |
| Confort, numéros des leçons | Cadre en 1.1 à 1.8, comme les renvois |
| Confort, 1.1, affaire Horizon | **Refusé** : le passage court porte la responsabilité envers l'utilisateur, prévue par la leçon |

## Contrôle de production des exercices — 2026-12-27

Lanceur de session : mêmes fonctions que `check.py --production`, versions fausses jouées trois à la fois, dépassements de temps comptés à part. Aucun dépassement.

ex01 24/24, ex02 30/33, ex03 24/28, ex04 20/20, ex05 35/37. Les 9 versions non détectées sont équivalentes (un autre poids ou un autre montant, même résultat). Aucune réponse bidon acceptée. Un seul bloquant, un défaut de lint dans `lancer_tests.py` (ISC004), corrigé ensuite dans les cinq dossiers et vérifié avec `ruff`. Limite de temps relevée de 15 à 20 s, message précisé.
