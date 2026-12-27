# Journal du chapitre 4 « Mesurer les performances » (module 0.3)

## Chapitre (cadre, assemblage) — 2026-12-27

- 5 leçons écrites par 5 rédacteurs, relues une par une par un expert (1 bloquant, en 4.2 : un code en ligne trop long pour un téléphone), corrigées. Cadre écrit par l'intégrateur.
- Sorties rejouées avec Python 3.14 et 3.12, la version d'Ubuntu 24.04. Les leçons signalent les différences.
- Durées : le PC de rédaction ralentit dès qu'il chauffe. Celles de la 4.2 ont été refaites au calme, avec des pauses ; celles de la 4.1 et de la 4.4 ont été contrôlées de la même façon et confirment les rapports annoncés ; celles de la 4.5 sont le minimum de 20 lancements.
- Glossaire : 10 termes ajoutés, `buffer` élargi.
- `contenu.py --executer` : 0 bloquant.

## Relecture élève (étape 7) — 2026-12-27

Rapport `relecture-eleve-chapitre-4.md` : 0 bloquant, 1 important, 9 mineurs. Les solutions des mini-exercices de la 4.3 ont été vues avant la réponse. Corrections faites par l'intégrateur :

| Point | Correction |
| --- | --- |
| Important, 4.5, but manqué sur un PC lent | La leçon dit quand la correction est réussie, et où s'arrêter |
| Mineur, cadre, quand faire les exercices | Ex15 après la 4.3, ex14 et ex16 après la 4.5 |
| Mineur, ex14 placé après la 4.2 | Réglé par la ligne précédente |
| Mineur, objectif des exercices | « mesurer un programme et l'améliorer sans changer son résultat » |
| Mineur, 4.5, but de la 4.1 | « la même durée qu'en leçon 4.1 » |
| Mineur, 4.5, profil trop long | `| head -20` ajouté, sortie vérifiée |
| Mineur, 4.2, numéros différents en 3.12 | Phrase ajoutée |
| Mineur, 4.3, sortie après correction | `ligne 13 : 1.84 Mo`, vérifiée en 3.12 et 3.14 |
| Mineur, 4.5, `repeat=5` | Expliqué |
| Mineur, *snapshot* et *buffer* au vocabulaire | Non fait : déjà expliqués dans le texte |

Exercices : 14 et 15 réussis (indices du 14 vus par accident avant la correction) ; 16 réussi sans indice, rapport `relecture-eleve-ex16.md` : 4 remarques mineures sur l'énoncé, corrigées.

## Relecture expert du QCM — 2026-12-27

Rapport `relecture-expert-qcm.md` : 0 bloquant, 3 importants, 4 mineurs ; tout est appliqué (détail dans `journal-qcm.md`).

## Contrôle de production des exercices — 2026-12-27

Même lanceur de session qu'aux chapitres précédents. Processeur bridé à 23 % pendant le contrôle des exercices 14 et 15 : ces durées sont donc hautes.

| Exercice | Durée de la solution | Versions fausses détectées | Réponses bidon acceptées |
| --- | --- | --- | --- |
| ex14 | 3,1 s | 41 / 41 | 0 / 72 |
| ex15 | 10,0 s | 14 / 14 | 0 / 36 |
| ex16 | 1,2 s | 39 / 40 | 0 / 120 |

Survivante de l'ex16 : `totals.get(product, 1)`. Elle est équivalente : chaque produit d'un vendeur gagne 1, donc le classement ne change pas, et le total du vendeur est compté à part.

## Test visuel — 2026-12-27

`visuel.py 0.3 --chapitre 4` : 0 bloquant, 0 alerte. Les 5 schémas ont été regardés en entier. Ce test précède les nouvelles durées de la 4.2 : seuls des nombres ont changé depuis.

## Non essayé

- Windows, WSL et Ubuntu : tous les relevés viennent d'un Mac.
- La version lente de la 4.5 sur le fichier entier, par Awa.
