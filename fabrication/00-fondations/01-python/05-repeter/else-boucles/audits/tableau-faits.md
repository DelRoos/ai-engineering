# Tableau des faits — else-boucles

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python autorise aussi à placer une **clause** (*clause*) juste après une boucle ou . | `python-tutorial-controlflow` | f2 | In a for loop, the else clause is executed after the loop finishes its final iteration, that is, if no break occurred. | 38% |
| | |  | f1 | In a for or while loop the break statement may be paired with an else clause. If the loop finishes without executing the break, the else clause executes. | 25% |
| 2 | Ce bloc forme un couple avec l'instruction placée dans la boucle. | `python-tutorial-controlflow` | f1 | In a for or while loop the break statement may be paired with an else clause. If the loop finishes without executing the break, the else clause executes. | 33% |
| | |  | f2 | In a for loop, the else clause is executed after the loop finishes its final iteration, that is, if no break occurred. | 17% |
| 3 | Si la boucle se termine normalement sans jamais exécuter , Python exécute le bloc . | `python-tutorial-controlflow` | f1 | In a for or while loop the break statement may be paired with an else clause. If the loop finishes without executing the break, the else clause executes. | 38% |
| | |  | f6 | One way to think of the else clause is to imagine it paired with the if inside the loop. As the loop executes, it will run a sequence like if/if/if/else. | 25% |
| 4 | À l'inverse, si un interrompt la boucle, Python ignore complètement ce bloc . | `python-tutorial-controlflow` | f1 | In a for or while loop the break statement may be paired with an else clause. If the loop finishes without executing the break, the else clause executes. | 14% |
| | |  | f2 | In a for loop, the else clause is executed after the loop finishes its final iteration, that is, if no break occurred. | 14% |
| 5 | Dans une boucle, tu dois le lire comme « sinon, aucun n'a eu lieu ». | `python-tutorial-controlflow` | f2 | In a for loop, the else clause is executed after the loop finishes its final iteration, that is, if no break occurred. | 50% |
| | |  | f6 | One way to think of the else clause is to imagine it paired with the if inside the loop. As the loop executes, it will run a sequence like if/if/if/else. | 25% |
| 6 | La documentation officielle propose une astuce simple pour retenir ce sens. | `python-tutorial-controlflow` | f1 | In a for or while loop the break statement may be paired with an else clause. If the loop finishes without executing the break, the else clause executes. | 0% |
| | |  | f2 | In a for loop, the else clause is executed after the loop finishes its final iteration, that is, if no break occurred. | 0% |
| 7 | Au fil des tours, la boucle enchaîne une suite de tests successifs. | `python-tutorial-controlflow` | f1 | In a for or while loop the break statement may be paired with an else clause. If the loop finishes without executing the break, the else clause executes. | 14% |
| | |  | f2 | In a for loop, the else clause is executed after the loop finishes its final iteration, that is, if no break occurred. | 14% |
| 8 | Si aucun n'a été vrai, Python exécute le final. | `python-tutorial-controlflow` | f2 | In a for loop, the else clause is executed after the loop finishes its final iteration, that is, if no break occurred. | 43% |
| | |  | f4 | In either kind of loop, the else clause is not executed if the loop was terminated by a break. Of course, other ways of ending the loop early, such as a return or a raised exception, will also skip execution of the else… | 14% |
| 9 | En Python, si la séquence est vide, aucun ne s'exécute, donc le bloc tourne quand même. | `python-reference-compound` | f9 | if the expression is false (which may be the first time it is tested) the suite of the else clause, if present, is executed and the loop terminates. | 20% |
| | |  | f7 | When the iterator is exhausted, the suite in the else clause, if present, is executed, and the loop terminates. | 10% |
| 10 | ### Comment Python exécute else avec for et while Lorsqu'une boucle possède une clause , l'interpréteur Python suit toujours les mêmes règles : 1. | `python-reference-compound` | f8 | A break statement executed in the first suite terminates the loop without executing the else clause’s suite. A continue statement executed in the first suite skips the rest of the suite and continues with the next item,… | 29% |
| | |  | f9 | if the expression is false (which may be the first time it is tested) the suite of the else clause, if present, is executed and the loop terminates. | 29% |
| 11 | Tu écris au même niveau d'indentation que ou . | `python-tutorial-controlflow` | f1 | In a for or while loop the break statement may be paired with an else clause. If the loop finishes without executing the break, the else clause executes. | 0% |
| | |  | f2 | In a for loop, the else clause is executed after the loop finishes its final iteration, that is, if no break occurred. | 0% |
| 12 | Dans une boucle , quand tous les éléments ont été parcourus, le bloc s'exécute une fois. | `python-reference-compound` | f7 | When the iterator is exhausted, the suite in the else clause, if present, is executed, and the loop terminates. | 22% |
| | |  | f8 | A break statement executed in the first suite terminates the loop without executing the else clause’s suite. A continue statement executed in the first suite skips the rest of the suite and continues with the next item,… | 22% |
| 13 | Dans une boucle , dès que la condition devient fausse, le bloc s'exécute une fois. | `python-tutorial-controlflow` | f3 | In a while loop, it’s executed after the loop’s condition becomes false. | 75% |
| | |  | f6 | One way to think of the else clause is to imagine it paired with the if inside the loop. As the loop executes, it will run a sequence like if/if/if/else. | 38% |
| 14 | Dès que Python rencontre dans la boucle, il sort aussitôt et saute tout le bloc . | `python-reference-compound` | f9 | if the expression is false (which may be the first time it is tested) the suite of the else clause, if present, is executed and the loop terminates. | 44% |
| | |  | f7 | When the iterator is exhausted, the suite in the else clause, if present, is executed, and the loop terminates. | 22% |
| 15 | Une sortie anticipée par (dans une fonction, que tu verras plus loin) ou par une exception saute aussi le bloc . | `python-tutorial-controlflow` | f4 | In either kind of loop, the else clause is not executed if the loop was terminated by a break. Of course, other ways of ending the loop early, such as a return or a raised exception, will also skip execution of the else… | 33% |
| | |  | f1 | In a for or while loop the break statement may be paired with an else clause. If the loop finishes without executing the break, the else clause executes. | 0% |
| 16 | Quand s'exécute, il saute la fin du tour courant et passe au tour suivant. | `python-reference-compound` | f8 | A break statement executed in the first suite terminates the loop without executing the else clause’s suite. A continue statement executed in the first suite skips the rest of the suite and continues with the next item,… | 12% |
| | |  | f7 | When the iterator is exhausted, the suite in the else clause, if present, is executed, and the loop terminates. | 0% |
| 17 | S'il n'y a plus d'élément après ce tour, Python enchaîne directement avec le bloc . | `python-reference-compound` | f8 | A break statement executed in the first suite terminates the loop without executing the else clause’s suite. A continue statement executed in the first suite skips the rest of the suite and continues with the next item,… | 44% |
| | |  | f7 | When the iterator is exhausted, the suite in the else clause, if present, is executed, and the loop terminates. | 22% |
| 18 | Dans les deux cas, Python n'entre pas dans le corps de la boucle. | `python-reference-compound` | f7 | When the iterator is exhausted, the suite in the else clause, if present, is executed, and the loop terminates. | 17% |
| | |  | f8 | A break statement executed in the first suite terminates the loop without executing the else clause’s suite. A continue statement executed in the first suite skips the rest of the suite and continues with the next item,… | 17% |
| 19 | Comme aucun n'a pu s'exécuter, la clause s'exécute immédiatement. | `python-reference-compound` | f7 | When the iterator is exhausted, the suite in the else clause, if present, is executed, and the loop terminates. | 14% |
| | |  | f8 | A break statement executed in the first suite terminates the loop without executing the else clause’s suite. A continue statement executed in the first suite skips the rest of the suite and continues with the next item,… | 14% |
| 20 | Cet exemple reprend le classique test de primalité montré dans la documentation officielle. | `python-tutorial-controlflow` | f1 | In a for or while loop the break statement may be paired with an else clause. If the loop finishes without executing the break, the else clause executes. | 0% |
| | |  | f2 | In a for loop, the else clause is executed after the loop finishes its final iteration, that is, if no break occurred. | 0% |
| 21 | Au deuxième tour, saute l'affichage et renvoie Python au test . | `python-reference-compound` | f9 | if the expression is false (which may be the first time it is tested) the suite of the else clause, if present, is executed and the loop terminates. | 14% |
| | |  | f7 | When the iterator is exhausted, the suite in the else clause, if present, is executed, and the loop terminates. | 0% |
| 22 | Comme aucun n'a interrompu la boucle, le bloc s'exécute bien à la fin. | `python-reference-compound` | f7 | When the iterator is exhausted, the suite in the else clause, if present, is executed, and the loop terminates. | 22% |
| | |  | f8 | A break statement executed in the first suite terminates the loop without executing the else clause’s suite. A continue statement executed in the first suite skips the rest of the suite and continues with the next item,… | 22% |
| 23 | **Cause** : tu as aligné sous le interne, au lieu de l'aligner sous ou . | `python-tutorial-controlflow` | f2 | In a for loop, the else clause is executed after the loop finishes its final iteration, that is, if no break occurred. | 17% |
| | |  | f1 | In a for or while loop the break statement may be paired with an else clause. If the loop finishes without executing the break, the else clause executes. | 0% |
| 24 | En réalité, vérifie uniquement « aucun n'a été exécuté ». | `python-reference-compound` | f7 | When the iterator is exhausted, the suite in the else clause, if present, is executed, and the loop terminates. | 14% |
| | |  | f9 | if the expression is false (which may be the first time it is tested) the suite of the else clause, if present, is executed and the loop terminates. | 14% |

## Termes en gras absents du glossaire

- flag

## Sorties de commande sans date de relevé

- aucune
