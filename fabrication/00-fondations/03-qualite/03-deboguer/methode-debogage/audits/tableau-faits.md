# Tableau des faits — methode-debogage

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le cœur, de 3 à 6, est la méthode scientifique appliquée au code : 1. | `mit-debugging` | f1 | To localize the bug and its cause, you can use the scientific method: | 40% |
| | |  | f4 | If you’ve spent 10 minutes hunting for a bug using ad hoc, unsystematic inspection, then it’s time to take a step back and start applying the scientific method instead. | 40% |
| 2 | C'est la règle des 10 minutes. | `mit-debugging` | f4 | If you’ve spent 10 minutes hunting for a bug using ad hoc, unsystematic inspection, then it’s time to take a step back and start applying the scientific method instead. | 33% |
| | |  | f1 | To localize the bug and its cause, you can use the scientific method: | 0% |
| 3 | ### Une hypothèse qui peut être fausse Une **hypothèse** (*hypothesis*) est une explication possible, en accord avec tous les faits. | `mit-debugging` | f21 | Propose a hypothesis, consistent with all the data, about where the bug might be, or where it cannot be. | 40% |
| | |  | f1 | To localize the bug and its cause, you can use the scientific method: | 20% |
| 4 | Le code ancien et bien testé est probablement plus sûr que le code récent. | `mit-debugging` | f6 | old, well-tested code is probably more trustworthy than recently-added code. | 71% |
| | |  | f17 | one possible hypothesis is that the code you’re running (the object code) doesn’t match the code you’re reading (the source). | 29% |
| 5 | Une réparation essayée trop tôt peut seulement masquer le bug. | `mit-debugging` | f9 | your fix may just mask the true bug without actually removing it | 75% |
| | |  | f1 | To localize the bug and its cause, you can use the scientific method: | 25% |
| 6 | ### Le carnet d'enquête Mireille a rempli ce tableau au fur et à mesure : \| N° \| Hypothèse \| Prédiction \| Expérience \| Observé \| \| --- \| --- \| --- \| --- \| --- \| \| 1 \| Le calcul ajoute le matin \| Liste lue… | `mit-debugging` | f11 | the short-term memory in your brain will very quickly lose track of what’s working and what isn’t. | 10% |
| | |  | f1 | To localize the bug and its cause, you can use the scientific method: | 5% |
| 7 | Eric Lippert, développeur, prévient que sa propre méthode ne trouvera pas tous les bugs de tous les programmes. | `lippert-debug` | f20 | This methodology will not find every bug in every program | 60% |
| | |  | f18 | Explain to the duck using simple words why each line of each method in your program is obviously correct. | 0% |
| 8 | - **Certains bugs se reproduisent mal**, par exemple s'ils dépendent du moment où les choses arrivent. | `mit-debugging` | f15 | a bug may be hard to reproduce consistently if it depends on timing of events or thread execution. | 20% |
| | |  | f5 | This kind of deliberate process isn’t needed for every bug. | 10% |
| 9 | Les développeurs parlent de canard en plastique (*rubber duck debugging*). | `lippert-debug` | f18 | Explain to the duck using simple words why each line of each method in your program is obviously correct. | 43% |
| | |  | f19 | Concentrate your efforts on that method; that’s probably where the bug is. | 0% |
| 10 | Fais une pause : avec la fatigue, on cherche mal. | `mit-debugging` | f13 | Think about whether any similar bugs might appear elsewhere in your code. | 20% |
| | |  | f1 | To localize the bug and its cause, you can use the scientific method: | 0% |

## Termes en gras absents du glossaire

- Reproduire
- Réduire
- Lire les faits
- Poser une hypothèse
- Faire une expérience
- Noter
- Corriger la cause
- Chercher le même bug ailleurs.
- Ce fichier contient un bug.
- avant
- hypothèse
- rejetée
- même
- tous
- confirmée
- commencer
- Certains bugs se reproduisent mal
- soir
- Une seule modification à la fois.
- Une prédiction.
- Le rejet.
- Réduire.
- Ailleurs

## Sorties de commande sans date de relevé

- lecon.mdx:132
- lecon.mdx:280
