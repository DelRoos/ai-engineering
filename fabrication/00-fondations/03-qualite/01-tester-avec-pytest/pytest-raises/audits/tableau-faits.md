# Tableau des faits — pytest-raises

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | **L'erreur attendue est levée.** l'attrape, et le test continue après le bloc. | `pytest-reference` | f8 | Lines of code after that, within the scope of the context manager will not be executed. | 38% |
| | |  | f2 | If the code block does not raise the expected exception (ZeroDivisionError in the example above), or no exception at all, the check will fail instead. | 25% |
| 2 | **Aucune erreur n'est levée.** Le test échoue. | `pytest-reference` | f2 | If the code block does not raise the expected exception (ZeroDivisionError in the example above), or no exception at all, the check will fail instead. | 33% |
| | |  | f8 | Lines of code after that, within the scope of the context manager will not be executed. | 17% |
| 3 | **Une autre erreur est levée.** Le test échoue aussi. | `pytest-reference` | f2 | If the code block does not raise the expected exception (ZeroDivisionError in the example above), or no exception at all, the check will fail instead. | 17% |
| | |  | f8 | Lines of code after that, within the scope of the context manager will not be executed. | 17% |
| 4 | Il reçoit une regex, que pytest cherche avec . | `pytest-assert` | f4 | that a regular expression matches on the string representation of an exception | 25% |
| | |  | f11 | Note that pytest.raises will match the exception type or any subclasses (like the standard except statement). | 25% |
| 5 | La documentation de Ruff, un outil qui relit le code Python, conseille une seule instruction simple dans ce bloc. | `ruff-pt012` | f9 | A pytest.raises context manager should only contain a single simple statement that raises the expected exception. | 27% |
| | |  | f10 | When a pytest.raises is used as a context manager and contains multiple statements, it can lead to the test passing when it actually should fail. | 9% |
| 6 | Les lignes placées après, dans le même bloc, ne sont jamais exécutées. | `pytest-reference` | f8 | Lines of code after that, within the scope of the context manager will not be executed. | 71% |
| | |  | f2 | If the code block does not raise the expected exception (ZeroDivisionError in the example above), or no exception at all, the check will fail instead. | 14% |
| 7 | Ce nom, choisi par habitude, désigne un objet qui entoure l'erreur attrapée. | `pytest-assert` | f7 | excinfo is an ExceptionInfo instance, which is a wrapper around the actual exception raised. | 25% |
| | |  | f3 | The match parameter is matched with the re.search() function | 0% |
| 8 | accepte le type annoncé **et ses sous-classes**, comme . | `pytest-assert` | f11 | Note that pytest.raises will match the exception type or any subclasses (like the standard except statement). | 100% |
| | |  | f7 | excinfo is an ExceptionInfo instance, which is a wrapper around the actual exception raised. | 17% |
| 9 | Le test accepte donc presque n'importe quel bug. | `pytest-reference` | f12 | Because Exception is the base class of almost all exceptions, it is easy for this to hide real bugs | 14% |
| | |  | f1 | Use pytest.raises as a context manager, which will capture the exception of the given type, or any of its subclasses: | 0% |
| 10 | place un antislash devant les caractères spéciaux, pour qu'ils soient cherchés tels quels. | `python-re` | f6 | This is useful if you want to match an arbitrary literal string that may have regular expression metacharacters in it. | 20% |

## Termes en gras absents du glossaire

- parce que
- avec ou sans
- `pytest.raises`
- L'erreur attendue est levée.
- Aucune erreur n'est levée.
- Une autre erreur est levée.
- raison
- avant
- après
- et ses sous-classes

## Sorties de commande sans date de relevé

- aucune
