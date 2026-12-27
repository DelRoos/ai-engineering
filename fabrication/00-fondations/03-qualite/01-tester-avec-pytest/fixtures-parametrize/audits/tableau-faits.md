# Tableau des faits — fixtures-parametrize

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elle s'occupe de l'étape *arrange* du test. | `pytest-about-fixtures` | f1 | Fixtures define the steps and data that constitute the arrange phase of a test (see Anatomy of a test). In pytest, they are functions you define that serve this purpose. | 50% |
| | |  | f12 | It just means the test couldn’t even be attempted because one of the things it depends on had a problem. | 25% |
| 2 | Il signale à pytest que cette fonction est une fixture. | `pytest-about-fixtures` | f2 | We can tell pytest that a particular function is a fixture by decorating it with @pytest.fixture. | 75% |
| | |  | f1 | Fixtures define the steps and data that constitute the arrange phase of a test (see Anatomy of a test). In pytest, they are functions you define that serve this purpose. | 25% |
| 3 | Voici ce que fait pytest quand il lance : 1. | `pytest-fixtures` | f3 | When pytest goes to run a test, it looks at the parameters in that test function’s signature, and then searches for fixtures that have the same names as those parameters. | 20% |
| | |  | f4 | Once pytest finds them, it runs those fixtures, captures what they returned (if anything), and passes those objects into the test function as arguments. | 20% |
| 4 | Et par défaut, pytest recommence ces étapes pour chaque test qui la demande. | `pytest-fixtures` | f3 | When pytest goes to run a test, it looks at the parameters in that test function’s signature, and then searches for fixtures that have the same names as those parameters. | 29% |
| | |  | f4 | Once pytest finds them, it runs those fixtures, captures what they returned (if anything), and passes those objects into the test function as arguments. | 29% |
| 5 | Une fixture demande une autre fixture comme un test le fait : par le nom d'un paramètre. | `pytest-fixtures` | f5 | Two different tests can request the same fixture and have pytest give each test their own result from that fixture. | 22% |
| | |  | f6 | the default is to invoke once per test function | 22% |
| 6 | La fixture demandée passe toujours avant celle qui la demande. | `pytest-fixtures-reference` | f8 | When a fixture requests another fixture, the other fixture is executed first. | 71% |
| 7 | Pendant **un même test**, pytest n'exécute chaque fixture qu'une fois, même si plusieurs la demandent. | `pytest-fixtures` | f9 | Fixtures can also be requested more than once during the same test, and pytest won’t execute them again for that test. | 64% |
| | |  | f5 | Two different tests can request the same fixture and have pytest give each test their own result from that fixture. | 45% |
| 8 | Voici comment pytest profite de cette pause : 1. | `pytest-fixtures` | f3 | When pytest goes to run a test, it looks at the parameters in that test function’s signature, and then searches for fixtures that have the same names as those parameters. | 20% |
| | |  | f4 | Once pytest finds them, it runs those fixtures, captures what they returned (if anything), and passes those objects into the test function as arguments. | 20% |
| 9 | La méthode supprime le fichier, comme dans le terminal : Lance seulement ce fichier, puis regarde le dossier : pytest affiche , et ne montre pas . | `python-pathlib` | f13 | Remove this file or symbolic link. | 15% |
| 10 | Si la fixture s'arrête sur une erreur **avant** le , son nettoyage n'est pas exécuté. | `pytest-fixtures` | f14 | If a yield fixture raises an exception before yielding, pytest won’t try to run the teardown code after that yield fixture’s yield statement. | 43% |
| | |  | f9 | Fixtures can also be requested more than once during the same test, and pytest won’t execute them again for that test. | 29% |
| 11 | Ici, le test n'a même pas pu commencer. | `pytest-about-fixtures` | f12 | It just means the test couldn’t even be attempted because one of the things it depends on had a problem. | 40% |
| | |  | f1 | Fixtures define the steps and data that constitute the arrange phase of a test (see Anatomy of a test). In pytest, they are functions you define that serve this purpose. | 20% |

## Termes en gras absents du glossaire

- seul
- partage
- fixture
- Déclarer
- Demander
- tout
- dans
- après
- à la fin
- un même test
- avant

## Sorties de commande sans date de relevé

- aucune
