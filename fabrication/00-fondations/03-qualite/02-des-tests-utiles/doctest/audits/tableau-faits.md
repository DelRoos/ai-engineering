# Tableau des faits — doctest

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il cherche ces morceaux de séance, les exécute et vérifie qu'ils donnent exactement ce qui est écrit. | `python-doctest` | f1 | The doctest module searches for pieces of text that look like interactive Python sessions, and then executes those sessions to verify that they work exactly as shown. | 89% |
| | |  | f2 | The module docstring, and all function, class and method docstrings are searched. | 0% |
| 2 | **Chercher.** Il lit la docstring du fichier et celles de ses fonctions, classes et méthodes. | `python-doctest` | f2 | The module docstring, and all function, class and method docstrings are searched. | 62% |
| | |  | f4 | This means examples can freely use any names defined at top-level in M, and names defined earlier in the docstring being run. | 12% |
| 3 | Les noms du fichier sont déjà disponibles, donc se passe d'import. | `python-doctest` | f4 | This means examples can freely use any names defined at top-level in M, and names defined earlier in the docstring being run. | 14% |
| | |  | f1 | The doctest module searches for pieces of text that look like interactive Python sessions, and then executes those sessions to verify that they work exactly as shown. | 0% |
| 4 | Celui-ci s'arrête au prochain ou à la première ligne vide. | `python-doctest` | f3 | Any expected output must immediately follow the final '>>> ' or '... ' line containing the code, and the expected output (if any) extends to the next '>>> ' or all-whitespace line. | 50% |
| | |  | f12 | If expected output does contain a blank line, put <BLANKLINE> in your doctest example each place a blank line is expected. | 33% |
| 5 | doctest, lui, refuse un seul caractère de différence. | `python-doctest` | f5 | doctest is serious about requiring exact matches in expected output. If even a single character doesn’t match, the test fails. | 50% |
| | |  | f1 | The doctest module searches for pieces of text that look like interactive Python sessions, and then executes those sessions to verify that they work exactly as shown. | 17% |
| 6 | C'est normal : le silence veut dire qu'aucun exemple n'a échoué. | `python-doctest` | f6 | There’s no output! That’s normal, and it means all the examples worked. | 22% |
| | |  | f1 | The doctest module searches for pieces of text that look like interactive Python sessions, and then executes those sessions to verify that they work exactly as shown. | 0% |
| 7 | Ajoute : doctest détaille alors chaque essai et finit par un bilan. | `python-doctest` | f1 | The doctest module searches for pieces of text that look like interactive Python sessions, and then executes those sessions to verify that they work exactly as shown. | 12% |
| | |  | f5 | doctest is serious about requiring exact matches in expected output. If even a single character doesn’t match, the test fails. | 12% |
| 8 | Il vérifie la première ligne de la trace, puis le type et le message de l'erreur. | `python-doctest` | f8 | The expected output for an exception must start with a traceback header | 25% |
| | |  | f1 | The doctest module searches for pieces of text that look like interactive Python sessions, and then executes those sessions to verify that they work exactly as shown. | 12% |
| 9 | En mode interactif, Python affiche le du résultat, sauf si c'est . | `python-sys` | f16 | If value is not None, this function prints repr(value) to sys.stdout, and saves value in builtins._. | 100% |
| 10 | Python ne garantit pas l'ordre d'affichage d'un ensemble. | `python-doctest` | f11 | For example, when printing a set, Python doesn’t guarantee that the element is printed in any particular order | 100% |
| | |  | f1 | The doctest module searches for pieces of text that look like interactive Python sessions, and then executes those sessions to verify that they work exactly as shown. | 17% |
| 11 | Voici les pièges de texte les plus courants : \| Le code affiche \| Pourquoi l'exemple échoue \| Quoi écrire \| \| --- \| --- \| --- \| \| \| Tu as écrit ou \| La réponse exacte de Python, espaces compris \| \| Un ensem… | `python-doctest` | f3 | Any expected output must immediately follow the final '>>> ' or '... ' line containing the code, and the expected output (if any) extends to the next '>>> ' or all-whitespace line. | 12% |
| | |  | f11 | For example, when printing a set, Python doesn’t guarantee that the element is printed in any particular order | 9% |
| 12 | Ajoute l'option , qui les cherche dans les fichiers Python : Extrait, sortie relevée le 27 décembre 2026 : Compte bien : contient trois exemples, mais un seul point. | `pytest-doctest` | f17 | In addition to text files, you can also execute doctests directly from docstrings of your classes and functions, including from test modules: | 11% |
| | |  | f18 | By default, pytest would report only the first failure for a given doctest. | 0% |
| 13 | En cas d'échec, il ne montre par défaut que le premier exemple faux de chaque docstring. | `pytest-doctest` | f18 | By default, pytest would report only the first failure for a given doctest. | 44% |
| | |  | f17 | In addition to text files, you can also execute doctests directly from docstrings of your classes and functions, including from test modules: | 0% |
| 14 | Les auteurs de doctest préviennent : une docstring remplie de cas obscurs devient une mauvaise documentation. | `python-doctest` | f15 | In particular, filling your docstrings with obscure test cases makes for bad documentation. | 40% |
| | |  | f1 | The doctest module searches for pieces of text that look like interactive Python sessions, and then executes those sessions to verify that they work exactly as shown. | 10% |

## Termes en gras absents du glossaire

- doctest
- Chercher.
- Lancer.
- Comparer.
- Répondre.
- Test Failed
- s'affiche
- Dans la docstring
- Dans `test_fees.py`
- A échoue.
- B réussit.
- C échoue.
- D échoue.

## Sorties de commande sans date de relevé

- aucune
