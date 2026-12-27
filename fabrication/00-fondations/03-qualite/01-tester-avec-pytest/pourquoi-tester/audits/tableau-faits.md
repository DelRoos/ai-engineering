# Tableau des faits — pourquoi-tester

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python garde la plupart des nombres à virgule sous une forme approchée. | `python-doc-flottants` | f13 | Malheureusement, la plupart des fractions décimales ne peuvent pas avoir de représentation exacte en fractions binaires. | 38% |
| 2 | Ce petit code appelle une partie du programme, en général avec une entrée connue, puis vérifie le résultat. | `swe-google-tests` | f1 | The test code sets up an expected environment, calls into the system, usually with a known input, and verifies the result. | 82% |
| | |  | f2 | An automated test is a small bit of code, usually a single function or method, that calls into an isolated part of a larger system that you want to test. | 36% |
| 3 | Tu l'écris une fois, puis tu peux recontrôler ton code au fil des modifications. | `django-tests` | f7 | Vous créez une seule fois un ensemble de tests, puis au fur et à mesure des modifications de votre application, vous pouvez contrôler que votre code fonctionne toujours tel qu’il devrait, sans devoir effectuer des tests… | 62% |
| | |  | f8 | Jusqu’à un certain point, « contrôler que cela fonctionne apparemment » est un test satisfaisant. | 0% |
| 4 | Une personne vérifie mal quand elle doit répéter la même tâche. | `dora-tests` | f9 | Manual tests and inspections are not reliable, because people are poor at repetitive tasks like manual regression tests | 0% |
| 5 | La machine, elle, ne se fatigue pas et ne s'ennuie pas. | `swe-google-tests` | f4 | Unlike human testers, machines never grow tired or bored. | 100% |
| | |  | f1 | The test code sets up an expected environment, calls into the system, usually with a known input, and verifies the result. | 0% |
| 6 | Dans un système complexe, corriger un bug peut souvent en créer un autre. | `swe-google-tests` | f6 | Worse yet, in a complex system, fixing one bug can often cause another, as engineers adapt to known bugs and code around them. | 88% |
| | |  | f2 | An automated test is a small bit of code, usually a single function or method, that calls into an isolated part of a larger system that you want to test. | 25% |
| 7 | Après une correction, on relance donc les tests pour vérifier que le reste marche encore. | `ibm-regression` | f11 | Regression testing is typically conducted after bug fixes are implemented, and it involves re-running tests to ensure features function as expected after new code is added. | 33% |
| | |  | f10 | The regression testing process is a software testing strategy used to check that code modifications aren’t harming existing functionality or introducing new bugs. | 11% |
| 8 | L'informaticien Edsger Dijkstra l'a résumé ainsi : tester peut montrer que des bugs sont présents, jamais qu'ils sont absents. | `dijkstra-notes` | f12 | Program testing can be used to show the presence of bugs, but never to show their absence! | 43% |
| 9 | ### Quand tester Plus un bug est découvert tard, plus il coûte cher. | `swe-google-tests` | f5 | The later in the development cycle a bug is caught, the more expensive it is; exponentially so in many cases. | 71% |
| | |  | f6 | Worse yet, in a complex system, fixing one bug can often cause another, as engineers adapt to known bugs and code around them. | 14% |
| 10 | Jusqu'à un certain point, regarder si le résultat semble bon suffit. | `django-tests` | f8 | Jusqu’à un certain point, « contrôler que cela fonctionne apparemment » est un test satisfaisant. | 62% |
| | |  | f7 | Vous créez une seule fois un ensemble de tests, puis au fur et à mesure des modifications de votre application, vous pouvez contrôler que votre code fonctionne toujours tel qu’il devrait, sans devoir effectuer des tests… | 0% |
| 11 | Ils ont été accusés à tort de vol et de fraude, à cause de défauts du système informatique Horizon. | `enquete-horizon` | f14 | where hundreds of Post Office postmasters, managers and assistants were wrongly accused of theft and fraud due to faults in the Horizon IT system. | 90% |
| | |  | f15 | How the Post Office responded when postmasters reported accounting shortfalls. | 0% |
| 12 | Elle examine aussi la réaction de la Poste britannique, quand des gérants signalaient des manques dans leurs comptes. | `enquete-horizon` | f15 | How the Post Office responded when postmasters reported accounting shortfalls. | 91% |
| | |  | f14 | where hundreds of Post Office postmasters, managers and assistants were wrongly accused of theft and fraud due to faults in the Horizon IT system. | 9% |

## Termes en gras absents du glossaire

- inventée pour ce cours
- test automatique
- Une entrée
- Un résultat attendu
- Une comparaison
- régression
- `ERREUR`
- `OK` partout
- Quand tu écris une règle
- Après chaque modification
- Quand un bug est signalé
- inclus

## Sorties de commande sans date de relevé

- aucune
