# Tableau des faits — while

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### L'idée de la boucle while En Python, le mot-clé (qui signifie « tant que ») répète une suite d'instructions tant qu'une expression reste vraie. | `python-reference-compound` | f1 | The while statement is used for repeated execution as long as an expression is true: | 40% |
| | |  | f2 | This repeatedly tests the expression and, if it is true, executes the first suite; if the expression is false (which may be the first time it is tested) the suite of the else clause, if present, is executed and the loop… | 33% |
| 2 | Comme pour , le corps de la boucle doit être indenté pour regrouper ses instructions. | `python-tutorial-intro` | f6 | The body of the loop is indented: indentation is Python’s way of grouping statements. | 62% |
| | |  | f3 | The while loop executes as long as the condition (here: a < 10) remains true. | 12% |
| 3 | **Test de la condition** : Python évalue l'expression placée après . | `python-reference-compound` | f2 | This repeatedly tests the expression and, if it is true, executes the first suite; if the expression is false (which may be the first time it is tested) the suite of the else clause, if present, is executed and the loop… | 43% |
| | |  | f1 | The while statement is used for repeated execution as long as an expression is true: | 0% |
| 4 | **Exécution du corps** : si la condition est vraie, Python exécute toutes les lignes indentées, de haut en bas. | `python-reference-compound` | f2 | This repeatedly tests the expression and, if it is true, executes the first suite; if the expression is false (which may be the first time it is tested) the suite of the else clause, if present, is executed and the loop… | 36% |
| | |  | f1 | The while statement is used for repeated execution as long as an expression is true: | 9% |
| 5 | **Sortie de la boucle** : dès que la condition est fausse, Python ignore le corps. | `python-reference-compound` | f2 | This repeatedly tests the expression and, if it is true, executes the first suite; if the expression is false (which may be the first time it is tested) the suite of the else clause, if present, is executed and the loop… | 62% |
| | |  | f1 | The while statement is used for repeated execution as long as an expression is true: | 0% |
| 6 | Si elle est déjà fausse au départ, le corps de la boucle ne s'exécute jamais. | `python-reference-compound` | f2 | This repeatedly tests the expression and, if it is true, executes the first suite; if the expression is false (which may be the first time it is tested) the suite of the else clause, if present, is executed and the loop… | 43% |
| | |  | f1 | The while statement is used for repeated execution as long as an expression is true: | 0% |
| 7 | Mais Python accepte aussi directement un entier ou une chaîne de caractères comme condition. | `python-tutorial-intro` | f4 | In Python, like in C, any non-zero integer value is true; zero is false. | 30% |
| | |  | f5 | The condition may also be a string or list value, in fact any sequence; anything with a non-zero length is true, empty sequences are false. | 20% |
| 8 | Pour un entier, toute valeur différente de zéro est considérée comme vraie, tandis que est faux. | `python-tutorial-intro` | f4 | In Python, like in C, any non-zero integer value is true; zero is false. | 40% |
| | |  | f5 | The condition may also be a string or list value, in fact any sequence; anything with a non-zero length is true, empty sequences are false. | 20% |
| 9 | De même, une chaîne non vide est vraie, et une chaîne vide est fausse. | `python-tutorial-intro` | f5 | The condition may also be a string or list value, in fact any sequence; anything with a non-zero length is true, empty sequences are false. | 83% |
| | |  | f3 | The while loop executes as long as the condition (here: a < 10) remains true. | 17% |
| 10 | Ce raccourci déclenche normalement l'exception **KeyboardInterrupt** (interruption par le clavier) et interrompt le script. | `python-exceptions` | f7 | Raised when the user hits the interrupt key (normally Control-C or Delete). During execution, a check for interrupts is made regularly. | 33% |

## Termes en gras absents du glossaire

- boucle
- Initialisation
- Test de la condition
- itération
- Exécution du corps
- Sortie de la boucle
- boucle infinie
- KeyboardInterrupt

## Sorties de commande sans date de relevé

- aucune
