# Journal du chapitre 3 « Déboguer » (module 0.3)

## Chapitre (cadre, assemblage) — 2026-12-27

- 5 leçons écrites par 5 rédacteurs, relues une par une par un expert (0 bloquant partout), corrigées. Cadre écrit par l'intégrateur.
- Sorties rejouées avec Python 3.14 et 3.12, la version d'Ubuntu 24.04. Les leçons signalent les différences.
- Glossaire : 11 termes ajoutés, « debug (le), déboguer » aligné sur le programme.
- `contenu.py --executer` : 0 bloquant.

## Relecture élève (étape 7) — 2026-12-27

Rapport `relecture-eleve-chapitre-3.md` : 0 bloquant, 1 important, 8 mineurs. Awa a réussi les exercices 11, 12 et 13 sans indice. Les solutions des mini-exercices étaient visibles avant sa réponse. Corrections faites par l'intégrateur :

| Point | Correction |
| --- | --- |
| Important, 3.2, `--no-cov` | Ligne de `settings.json` montrée, « moteur » retiré |
| Mineur, 3.1, phrase sur le MIT et TypeScript | Phrase simplifiée ; la nuance est dans la note de source |
| Mineur, 3.1, `^` en Python 3.12 | « à la place des `~` » |
| Mineur, 3.2, retirer un point d'arrêt | Geste donné : la ligne, puis `F9` |
| Mineur, 3.2, déboguer un test | Point d'arrêt à garder, dit dans la phrase |
| Mineur, 3.4, `caplog` | Phrase et source retirées |
| Mineur, ex12, `%%` | Exemple ajouté |
| Mineur, ex13, « tirage du jour » | « gagnant du jour » |
| Mineur, ex13, indice 3 | « dictionnaire de français » |

## Relecture expert du QCM — 2026-12-27

Rapport `relecture-expert-qcm.md` : 0 bloquant, 2 importants, 5 mineurs ; tout est appliqué (détail dans `journal-qcm.md`).

## Contrôle de production des exercices — 2026-12-27

Même lanceur de session qu'aux chapitres 1 et 2.

| Exercice | Durée de la solution | Versions fausses détectées | Réponses bidon acceptées |
| --- | --- | --- | --- |
| ex11 | 2,2 s | 24 / 24 | 0 / 72 |
| ex12 | 4,2 s | 21 / 21 | 0 / 47 |
| ex13 | 3,8 s | 32 / 32 | 0 / 93 |

ex12, premier passage : bloquant « le starter plante au chargement ». Fausse alerte : la trace de pytest recopiait une ligne du test contenant `SyntaxError`. La lecture de `findings.py` est passée dans une fonction masquée des traces, puis le contrôle a été rejoué.

## Test visuel — 2026-12-27

Premier passage : 1 bloquant, en 3.4 : un code en ligne trop long faisait défiler la page sur téléphone. Phrase raccourcie. Second passage, `visuel.py 0.3 --chapitre 3` : 0 bloquant. Les 5 schémas ont été regardés en entier.

## Non essayé

- L'interface de VS Code (leçon 3.2) : 15 gestes à essayer, liste dans `debogueur/audits/relecture-1-expert.md`.
- Windows, WSL et Ubuntu : tous les relevés viennent d'un Mac.
