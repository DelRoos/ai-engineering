# Tableau des faits — for

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elle parcourt les éléments d'une **séquence** (*sequence*), dans leur ordre d'apparition. | `python-tutorial-controlflow` | f1 | Python’s for statement iterates over the items of any sequence (a list or a string), in the order that they appear in the sequence. | 50% |
| | |  | f2 | Code that modifies a collection while iterating over that same collection can be tricky to get right. Instead, it is usually more straight-forward to loop over a copy of the collection or to create a new collection: | 12% |
| 2 | Elle parcourt les éléments d'une **séquence** (*sequence*), dans leur ordre d'apparition. | `python-reference-compound` | f4 | The for statement is used to iterate over the elements of a sequence (such as a string, tuple or list) or other iterable object: | 50% |
| | |  | f8 | Names in the target list are not deleted when the loop is finished, but if the sequence is empty, they will not have been assigned to at all by the loop. | 25% |
| 3 | La boucle fonctionne aussi sur tout objet **itérable** (*iterable*). | `python-reference-compound` | f4 | The for statement is used to iterate over the elements of a sequence (such as a string, tuple or list) or other iterable object: | 43% |
| | |  | f5 | The starred_expression_list expression is evaluated once; it should yield an iterable object. An iterator is created for that iterable. | 43% |
| 4 | Il crée un outil interne qui livre les éléments un par un. | `python-reference-compound` | f4 | The for statement is used to iterate over the elements of a sequence (such as a string, tuple or list) or other iterable object: | 20% |
| | |  | f5 | The starred_expression_list expression is evaluated once; it should yield an iterable object. An iterator is created for that iterable. | 20% |
| 5 | S'il n'y en a plus, il passe directement à l'étape 4. | `python-reference-compound` | f4 | The for statement is used to iterate over the elements of a sequence (such as a string, tuple or list) or other iterable object: | 0% |
| | |  | f5 | The starred_expression_list expression is evaluated once; it should yield an iterable object. An iterator is created for that iterable. | 0% |
| 6 | **Affecter la variable et exécuter le bloc.** Python range l'élément dans la variable placée entre et . | `python-reference-compound` | f6 | The first item provided by the iterator is then assigned to the target list using the standard rules for assignments (see Assignment statements), and the suite is executed. This repeats for each item provided by the ite… | 22% |
| | |  | f7 | The for-loop makes assignments to the variables in the target list. This overwrites all previous assignments to those variables including those made in the suite of the for-loop: | 22% |
| 7 | **Terminer la boucle.** Quand tous les éléments sont épuisés, la boucle se termine. | `python-reference-compound` | f6 | The first item provided by the iterator is then assigned to the target list using the standard rules for assignments (see Assignment statements), and the suite is executed. This repeats for each item provided by the ite… | 43% |
| | |  | f4 | The for statement is used to iterate over the elements of a sequence (such as a string, tuple or list) or other iterable object: | 14% |
| 8 | La variable de boucle n'est même pas créée si elle n'existait pas avant. | `python-reference-compound` | f6 | The first item provided by the iterator is then assigned to the target list using the standard rules for assignments (see Assignment statements), and the suite is executed. This repeats for each item provided by the ite… | 29% |
| | |  | f7 | The for-loop makes assignments to the variables in the target list. This overwrites all previous assignments to those variables including those made in the suite of the for-loop: | 29% |
| 9 | Au tour suivant, Python réaffecte la variable avec l'élément suivant et écrase ta modification. | `python-reference-compound` | f7 | The for-loop makes assignments to the variables in the target list. This overwrites all previous assignments to those variables including those made in the suite of the for-loop: | 50% |
| | |  | f5 | The starred_expression_list expression is evaluated once; it should yield an iterable object. An iterator is created for that iterable. | 12% |
| 10 | - **Après la fin de la boucle**, la variable de boucle n'est pas effacée. | `python-reference-compound` | f6 | The first item provided by the iterator is then assigned to the target list using the standard rules for assignments (see Assignment statements), and the suite is executed. This repeats for each item provided by the ite… | 33% |
| | |  | f7 | The for-loop makes assignments to the variables in the target list. This overwrites all previous assignments to those variables including those made in the suite of the for-loop: | 33% |
| 11 | La boucle fonctionne sur une liste ou un tuple comme sur une chaîne. | `python-reference-compound` | f4 | The for statement is used to iterate over the elements of a sequence (such as a string, tuple or list) or other iterable object: | 50% |
| | |  | f6 | The first item provided by the iterator is then assigned to the target list using the standard rules for assignments (see Assignment statements), and the suite is executed. This repeats for each item provided by the ite… | 17% |
| 12 | Python fournit la fonction intégrée , qui produit une suite de nombres. | `python-tutorial-controlflow` | f3 | If you do need to iterate over a sequence of numbers, the built-in function range() comes in handy. | 57% |
| | |  | f1 | Python’s for statement iterates over the items of any sequence (a list or a string), in the order that they appear in the sequence. | 14% |
| 13 | La documentation Python conseille plutôt de parcourir une copie ou de créer une nouvelle collection. | `python-tutorial-controlflow` | f2 | Code that modifies a collection while iterating over that same collection can be tricky to get right. Instead, it is usually more straight-forward to loop over a copy of the collection or to create a new collection: | 56% |
| | |  | f1 | Python’s for statement iterates over the items of any sequence (a list or a string), in the order that they appear in the sequence. | 11% |

## Termes en gras absents du glossaire

- séquence
- itérable
- itération
- Évaluer l'itérable une seule fois.
- Vérifier s'il reste un élément.
- Terminer la boucle.
- Si l'itérable est vide
- Si tu modifies la variable dans le bloc
- Après la fin de la boucle

## Sorties de commande sans date de relevé

- aucune
