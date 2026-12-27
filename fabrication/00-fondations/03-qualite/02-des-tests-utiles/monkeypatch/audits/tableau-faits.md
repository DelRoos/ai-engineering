# Tableau des faits — monkeypatch

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Puis crée , dans le même dossier : La méthode donne le numéro du jour de la semaine, de 0 pour lundi à 6 pour dimanche. | `python-datetime` | f11 | Return the day of the week as an integer, where Monday is 0 and Sunday is 6. | 36% |
| | |  | f12 | Return the current local date. | 0% |
| 2 | Certains auteurs réservent *mock* aux doubles qui vérifient aussi les appels reçus. | `fowler-test-double` | f4 | Mocks are pre-programmed with expectations which form a specification of the calls they are expected to receive. | 33% |
| | |  | f3 | Test Double is a generic term for any case where you replace a production object for testing purposes. | 0% |
| 3 | Dans la doc de pytest, comme dans cette leçon, le mot s'emploie plus largement. | `pytest-monkeypatch` | f5 | monkeypatch applies the mock for requests.get with our mock_get function. | 29% |
| | |  | f14 | it is not recommended to patch builtin functions such as open, compile, etc., because it might break pytest’s internals. | 29% |
| 4 | Il faut l'écrire **avant** l'appel que tu testes. | `pytest-monkeypatch` | f1 | monkeypatch.setattr must be called before the function which will use the patched function is called. | 20% |
| | |  | f2 | All modifications will be undone after the requesting test function or fixture has finished. | 0% |
| 5 | **Après** : pytest annule le changement quand le test est fini. | `pytest-monkeypatch` | f2 | All modifications will be undone after the requesting test function or fixture has finished. | 43% |
| | |  | f5 | monkeypatch applies the mock for requests.get with our mock_get function. | 14% |
| 6 | a deux méthodes pour cela : donne une valeur, retire la variable. | `pytest-monkeypatch` | f9 | If you are working with environment variables you often need to safely change the values or delete them from the system for testing purposes. monkeypatch provides a mechanism to do this using the setenv and delenv metho… | 14% |
| | |  | f14 | it is not recommended to patch builtin functions such as open, compile, etc., because it might break pytest’s internals. | 14% |
| 7 | Sans lui, s'arrête sur quand la variable est absente. | `pytest-monkeypatch` | f2 | All modifications will be undone after the requesting test function or fixture has finished. | 20% |
| | |  | f9 | If you are working with environment variables you often need to safely change the values or delete them from the system for testing purposes. monkeypatch provides a mechanism to do this using the setenv and delenv metho… | 20% |
| 8 | La doc le déconseille, car cela peut casser pytest lui-même. | `pytest-monkeypatch` | f14 | it is not recommended to patch builtin functions such as open, compile, etc., because it might break pytest’s internals. | 44% |
| | |  | f5 | monkeypatch applies the mock for requests.get with our mock_get function. | 22% |
| 9 | Python fournit aussi un module entier pour créer des mocks, . | `python-mock` | f7 | module b already has a reference to the real SomeClass and it looks like our patching had no effect. | 14% |
| | |  | f8 | In this case the class we want to patch is being looked up in the module and so we have to patch a.SomeClass instead: | 14% |
| 10 | **Correction :** remplace le nom là où il est **utilisé**, pas là où la fonction est écrite. | `python-mock` | f6 | The basic principle is that you patch where an object is looked up, which is not necessarily the same place as where it is defined. | 17% |
| | |  | f13 | unittest.mock is a library for testing in Python. It allows you to replace parts of your system under test with mock objects | 17% |

## Termes en gras absents du glossaire

- jour
- dimanche
- mock
- `monkeypatch`
- Avant
- Pendant le test
- avant
- Après
- tout
- recevoir
- deuxième nom
- utilisé
- vert
- rien

## Sorties de commande sans date de relevé

- aucune
