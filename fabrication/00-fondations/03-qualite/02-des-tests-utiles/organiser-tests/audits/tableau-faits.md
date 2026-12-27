# Tableau des faits — organiser-tests

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | C'est souvent une bonne idée : le code du guichet reste seul à la racine. | `pytest-pratiques` | f1 | to keep tests separate from actual application code (often a good idea): | 44% |
| | |  | f3 | your test files must have unique names. | 0% |
| 2 | C'est obligatoire dans un projet rangé comme le tien. | `pytest-pratiques` | f1 | to keep tests separate from actual application code (often a good idea): | 0% |
| | |  | f3 | your test files must have unique names. | 0% |
| 3 | C'est un **test d'intégration** (*integration test*) : il vérifie que des parties écrites séparément marchent une fois reliées. | `fowler-integration` | f4 | Integration tests determine if independently developed units of software work correctly when they are connected to each other. | 73% |
| | |  | f5 | The problem is that we have (at least) two different notions of what constitutes an integration test. | 18% |
| 4 | Le mot n'a pas le même sens dans toutes les équipes. | `fowler-integration` | f5 | The problem is that we have (at least) two different notions of what constitutes an integration test. | 17% |
| | |  | f4 | Integration tests determine if independently developed units of software work correctly when they are connected to each other. | 0% |
| 5 | Plus un test couvre de code, moins il en faut. | `vocke-pyramide` | f13 | Don't reflect your internal code structure within your unit tests. Test for observable behaviour instead. | 60% |
| | |  | f9 | The more high-level you get the fewer tests you should have | 40% |
| 6 | Google vise, comme ordre de grandeur « très approximatif », environ 80 % de tests unitaires. | `google-tests` | f10 | As a very rough guideline, we tend to aim to have a mix of around 80% of our tests being narrow-scoped unit tests | 70% |
| | |  | f11 | Tests should assume as little as possible about the outside environment, such as the order in which the tests are run. | 10% |
| 7 | Il ne doit pas compter sur l'ordre des tests, ni sur un fichier laissé par le précédent. | `google-tests` | f11 | Tests should assume as little as possible about the outside environment, such as the order in which the tests are run. | 43% |
| | |  | f10 | As a very rough guideline, we tend to aim to have a mix of around 80% of our tests being narrow-scoped unit tests | 14% |
| 8 | Chaque test se lit, se corrige et prend du temps. | `vocke-pyramide` | f24 | Writing and maintaining tests takes time. | 33% |
| | |  | f2 | stick to the one test class per production class rule of thumb and you're off to a good start. | 17% |
| 9 | Vérifie ta fonction , pas la lecture des CSV par Python ; - **du code sans calcul ni condition**. | `vocke-pyramide` | f12 | You won't gain anything from testing simple getters or setters or other trivial implementations (e.g. without any conditional logic). | 25% |
| | |  | f13 | Don't reflect your internal code structure within your unit tests. Test for observable behaviour instead. | 12% |
| 10 | Vérifie le résultat visible. | `vocke-pyramide` | f13 | Don't reflect your internal code structure within your unit tests. Test for observable behaviour instead. | 33% |
| | |  | f25 | Make sure that the higher-level test focuses on the part that the lower-level tests couldn't cover. | 33% |
| 11 | Il sert quand tu lances la commande depuis la racine, sans nommer de fichier. | `pytest-reference` | f14 | Sets list of directories that should be searched for tests when no specific directories, files or test ids are given in the command line when executing pytest from the rootdir directory. | 50% |
| | |  | f15 | Add the specified OPTS to the set of command line arguments as if they had been specified by the user. | 0% |
| 12 | - ajoute des options à chaque lancement, comme si tu les tapais. | `pytest-reference` | f15 | Add the specified OPTS to the set of command line arguments as if they had been specified by the user. | 50% |
| | |  | f16 | If set to true, enable “strict mode”, which enables the following options: | 17% |
| 13 | - active le mode strict, nouveau dans pytest 9.0. | `pytest-pratiques` | f21 | Therefore, you should only enable strict mode if you use a pinned/locked version of pytest, or if you want to proactively adopt new strictness options as they are added. | 60% |
| | |  | f26 | Using pytest’s strict mode¶ Added in version 9.0. | 60% |
| 14 | Le mode strict rend rouges quatre problèmes discrets. | `pytest-reference` | f16 | If set to true, enable “strict mode”, which enables the following options: | 29% |
| | |  | f14 | Sets list of directories that should be searched for tests when no specific directories, files or test ids are given in the command line when executing pytest from the rootdir directory. | 0% |
| 15 | La documentation le conseille donc seulement si la version de pytest est fixée, ou si tu acceptes ces futurs contrôles. | `pytest-pratiques` | f21 | Therefore, you should only enable strict mode if you use a pinned/locked version of pytest, or if you want to proactively adopt new strictness options as they are added. | 30% |
| | |  | f26 | Using pytest’s strict mode¶ Added in version 9.0. | 20% |
| 16 | Demande à pytest les cinq étapes les plus lentes : Extrait de la sortie relevée le 27 décembre 2026. | `pytest-reference` | f14 | Sets list of directories that should be searched for tests when no specific directories, files or test ids are given in the command line when executing pytest from the rootdir directory. | 10% |
| | |  | f17 | If set to true, any warnings encountered while parsing the pytest section of the configuration file will raise errors. | 10% |
| 17 | ajoute le dossier **courant** aux endroits où Python cherche les modules. | `pytest-imports` | f23 | the latter will add the current directory to sys.path, which is standard python behavior. | 57% |

## Termes en gras absents du glossaire

- test d'intégration
- entre
- Ils disent moins bien où est l'erreur.
- Ils coûtent plus cher.
- une bibliothèque.
- du code sans calcul ni condition
- un détail interne.
- courant

## Sorties de commande sans date de relevé

- aucune
