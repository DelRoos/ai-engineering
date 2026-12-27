# Tableau des faits — tdd

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Recopier la valeur calculée supprime la double vérification. | `beck-canon` | f8 | Mistake: copying actual, computed values & pasting them into the expected values of the test. That defeats double checking, which creates much of the validation value of TDD. | 100% |
| | |  | f4 | Change the code to make the test (& all previous tests) pass (adding items to the list as you discover them) | 0% |
| 2 | Pour chaque cas, tu fais ensuite un tour, avec trois gestes nommés rouge, vert et refactoriser : 1. | `fowler-tdd` | f1 | Although these three steps, often summarized as Red - Green - Refactor, are the heart of the process, there's also a vital initial step where we write out a list of test cases first. | 45% |
| | |  | f2 | The second benefit is that thinking about the test first forces us to think about the interface to the code first. | 0% |
| 3 | Les tests précédents doivent réussir aussi. | `beck-canon` | f4 | Change the code to make the test (& all previous tests) pass (adding items to the list as you discover them) | 40% |
| | |  | f7 | What happens when making the first test pass causes you to reconsider a decision that affects all those speculative tests? Rework. | 20% |
| 4 | Vu de l'extérieur, il fait toujours la même chose. | `fowler-refactoring` | f9 | a change made to the internal structure of software to make it easier to understand and cheaper to modify without changing its observable behavior. | 0% |
| 5 | Il est facultatif à chaque tour. | `beck-canon` | f5 | Optionally refactor to improve the implementation design | 100% |
| | |  | f4 | Change the code to make the test (& all previous tests) pass (adding items to the list as you discover them) | 0% |
| 6 | Mais si tu ne le fais jamais, tu finis avec un tas de morceaux mal rangés. | `fowler-tdd` | f3 | Refactoring the code to keep it clean is a key part of the process, otherwise we just end up with a messy aggregation of code fragments. | 12% |
| | |  | f1 | Although these three steps, often summarized as Red - Green - Refactor, are the heart of the process, there's also a vital initial step where we write out a list of test cases first. | 0% |
| 7 | Barre un cas quand son test est vert, et ajoute ceux qui te viennent en route. | `beck-canon` | f4 | Change the code to make the test (& all previous tests) pass (adding items to the list as you discover them) | 44% |
| | |  | f6 | When the test passes, mark it off the list. | 44% |
| 8 | Écrire le test d'abord t'oblige à penser à la façon dont on appellera ton code. | `fowler-tdd` | f2 | The second benefit is that thinking about the test first forces us to think about the interface to the code first. | 67% |
| | |  | f1 | Although these three steps, often summarized as Red - Green - Refactor, are the heart of the process, there's also a vital initial step where we write out a list of test cases first. | 11% |
| 9 | Garde ce test : il t'avertira si le bug revient. | `fowler-self-testing` | f10 | The usual reaction of a team using self-testing code is to first write a test that exposes the bug, and only then to try to fix it. | 40% |
| | |  | f11 | it's also essential to ensure that once the bug is fixed it stays fixed. | 40% |
| 10 | Tous les développeurs ne travaillent pas en TDD. | `openclassrooms-tdd` | f13 | tous les développeurs n'utilisent pas forcément le TDD. | 75% |
| | |  | f14 | Le Test-Driven Development (TDD), ou développement piloté par les tests, est une technique de développement qui préconise d'écrire les tests avant le code source d'un logiciel. | 25% |
| 11 | L'important est de les avoir, et qu'ils réussissent, avant de dire que c'est fini. | `fowler-self-testing` | f15 | you can't consider your work to be done until you have the tests (and they pass). | 25% |
| | |  | f12 | The important point of self-testing code is that you have the tests, not how you got to them. | 12% |
| 12 | Depuis Python 3.12, le message propose même le bon nom. | `python-312` | f16 | ImportError exceptions raised from failed from <module> import <name> statements now include suggestions for the value of <name> based on the available names in <module>. | 57% |
| 13 | Tu devrais alors réécrire tous les tests suivants. | `beck-canon` | f4 | Change the code to make the test (& all previous tests) pass (adding items to the list as you discover them) | 33% |
| | |  | f7 | What happens when making the first test pass causes you to reconsider a decision that affects all those speculative tests? Rework. | 33% |

## Termes en gras absents du glossaire

- avant
- Choisir un cas
- Rouge
- Vert
- Rouge.
- Vert.
- Tu fais un essai jetable
- Tu ne connais pas encore la règle.
- tests
- gratuit

## Sorties de commande sans date de relevé

- aucune
