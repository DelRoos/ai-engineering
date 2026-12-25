# Tableau des faits — if

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Une **instruction conditionnelle** (*conditional statement*) permet justement d'exécuter un bloc de code seulement si une condition est vraie. | `python-reference-compound` | f1 | The if statement is used for conditional execution: | 42% |
| | |  | f7 | It selects exactly one of the suites by evaluating the expressions one by one until one is found to be true (see section Boolean operations for the definition of true and false); then that suite is executed (and no othe… | 25% |
| 2 | ### Comment fonctionne une structure conditionnelle En Python, l'instruction est une instruction composée formée d'une ou plusieurs **clauses** (*clauses*). | `python-reference-compound` | f2 | A compound statement consists of one or more ‘clauses.’ A clause consists of a header and a ‘suite.’ | 50% |
| | |  | f1 | The if statement is used for conditional execution: | 17% |
| 3 | Chaque clause commence par un en-tête terminé par deux-points ( ), suivi d'un bloc d'instructions indenté. | `python-reference-compound` | f3 | Each clause header begins with a uniquely identifying keyword and ends with a colon. | 50% |
| | |  | f2 | A compound statement consists of one or more ‘clauses.’ A clause consists of a header and a ‘suite.’ | 25% |
| 4 | Ajoute alors une clause au même niveau d'indentation que . | `python-reference-compound` | f4 | The clause headers of a particular compound statement are all at the same indentation level. | 67% |
| | |  | f2 | A compound statement consists of one or more ‘clauses.’ A clause consists of a header and a ‘suite.’ | 17% |
| 5 | La clause reste facultative : si tu n'as rien à faire dans le cas contraire, ne l'écris pas. | `python-tutorial-controlflow` | f5 | There can be zero or more elif parts, and the else part is optional. | 11% |
| | |  | f6 | The keyword ‘elif’ is short for ‘else if’, and is useful to avoid excessive indentation. | 0% |
| 6 | Le mot-clé est l'abréviation de *else if* (« sinon si ») et évite d'empiler des blocs trop indentés. | `python-tutorial-controlflow` | f6 | The keyword ‘elif’ is short for ‘else if’, and is useful to avoid excessive indentation. | 30% |
| | |  | f5 | There can be zero or more elif parts, and the else part is optional. | 10% |
| 7 | Tu peux ajouter autant de clauses que tu veux pour couvrir plusieurs tranches ou plusieurs cas. | `python-tutorial-controlflow` | f5 | There can be zero or more elif parts, and the else part is optional. | 11% |
| | |  | f6 | The keyword ‘elif’ is short for ‘else if’, and is useful to avoid excessive indentation. | 0% |
| 8 | Tous les en-têtes ( , , ) doivent rester alignés sur la même colonne. | `python-reference-compound` | f4 | The clause headers of a particular compound statement are all at the same indentation level. | 57% |
| | |  | f1 | The if statement is used for conditional execution: | 0% |
| 9 | ### L'ordre d'évaluation compte Python évalue les conditions de haut en bas, une par une, et s'arrête dès qu'il en trouve une vraie. | `python-reference-compound` | f7 | It selects exactly one of the suites by evaluating the expressions one by one until one is found to be true (see section Boolean operations for the definition of true and false); then that suite is executed (and no othe… | 23% |
| | |  | f9 | the ‘dangling else’ problem is solved in Python by requiring nested if statements to be indented | 8% |
| 10 | Il exécute alors uniquement le bloc correspondant et ignore toutes les clauses suivantes, même si leur condition serait aussi vraie. | `python-reference-compound` | f7 | It selects exactly one of the suites by evaluating the expressions one by one until one is found to be true (see section Boolean operations for the definition of true and false); then that suite is executed (and no othe… | 33% |
| | |  | f8 | If all expressions are false, the suite of the else clause, if present, is executed. | 13% |
| 11 | Si toutes les conditions sont fausses, Python exécute le bloc s'il existe ; sinon, il continue après la structure. | `python-reference-compound` | f8 | If all expressions are false, the suite of the else clause, if present, is executed. | 33% |
| | |  | f7 | It selects exactly one of the suites by evaluating the expressions one by one until one is found to be true (see section Boolean operations for the definition of true and false); then that suite is executed (and no othe… | 25% |
| 12 | Comme chaque niveau est décalé (de quatre espaces par convention), Python sait toujours à quel appartient chaque . | `python-reference-compound` | f9 | the ‘dangling else’ problem is solved in Python by requiring nested if statements to be indented | 17% |
| | |  | f2 | A compound statement consists of one or more ‘clauses.’ A clause consists of a header and a ‘suite.’ | 8% |
| 13 | Il évite aussi de décaler ton code vers la droite. | `python-tutorial-controlflow` | f5 | There can be zero or more elif parts, and the else part is optional. | 0% |
| | |  | f6 | The keyword ‘elif’ is short for ‘else if’, and is useful to avoid excessive indentation. | 0% |

## Termes en gras absents du glossaire

- instruction conditionnelle
- clauses

## Sorties de commande sans date de relevé

- aucune
