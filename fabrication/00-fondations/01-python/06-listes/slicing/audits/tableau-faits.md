# Tableau des faits — slicing

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | C'est le **slicing** (en français : découpage par tranches). | `python-tutorial-intro` | f1 | While indexing is used to obtain individual characters, slicing allows you to obtain a substring: | 20% |
| | |  | f4 | However, out of range slice indexes are handled gracefully when used for slicing: | 20% |
| 2 | ### Couper entre deux repères : début inclus, fin exclue Le slicing fonctionne sur les séquences, comme les listes et les chaînes de caractères. | `python-stdtypes` | f12 | The operations in the following table are supported by most sequence types, both mutable and immutable. | 13% |
| | |  | f8 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. | 7% |
| 3 | Entre crochets, tu indiques l'indice de départ et l'indice d'arrivée, séparés par un deux-points : . | `python-reference-expr` | f11 | Any of the expressions may be omitted, but a slice must contain at least one colon: | 22% |
| 4 | Le second indice ( ) est toujours exclu. | `python-tutorial-intro` | f2 | Note how the start is always included, and the end always excluded. This makes sure that s[:i] + s[i:] is always equal to s: | 50% |
| | |  | f4 | However, out of range slice indexes are handled gracefully when used for slicing: | 25% |
| 5 | Un slice rassemble donc tous les éléments dont l'indice vérifie . | `python-stdtypes` | f7 | The slice of s from i to j is defined as the sequence of items with index k such that i <= k < j. If i is omitted or None, use 0. If j is omitted or None, use len(s). | 25% |
| | |  | f9 | If i is greater than or equal to j, the slice is empty. | 12% |
| 6 | Le trait se trouve tout à droite du dernier motif, si la bande contient motifs. | `python-tutorial-intro` | f3 | One way to remember how slices work is to think of the indices as pointing between characters, with the left edge of the first character numbered 0. Then the right edge of the last character of a string of n characters … | 22% |
| | |  | f1 | While indexing is used to obtain individual characters, slicing allows you to obtain a substring: | 0% |
| 7 | Pour des indices positifs dans les limites de la séquence, la longueur obtenue vaut . | `python-tutorial-intro` | f2 | Note how the start is always included, and the end always excluded. This makes sure that s[:i] + s[i:] is always equal to s: | 14% |
| | |  | f3 | One way to remember how slices work is to think of the indices as pointing between characters, with the left edge of the first character numbered 0. Then the right edge of the last character of a string of n characters … | 14% |
| 8 | La seule obligation est d'écrire au moins un deux-points entre les crochets. | `python-reference-expr` | f11 | Any of the expressions may be omitted, but a slice must contain at least one colon: | 38% |
| 9 | Si tu omets , Python commence automatiquement à . | `python-stdtypes` | f7 | The slice of s from i to j is defined as the sequence of items with index k such that i <= k < j. If i is omitted or None, use 0. If j is omitted or None, use len(s). | 0% |
| | |  | f8 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. | 0% |
| 10 | Si tu omets , Python va jusqu'au bout de la séquence, soit . | `python-stdtypes` | f8 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. | 17% |
| | |  | f9 | If i is greater than or equal to j, the slice is empty. | 17% |
| 11 | L'expression est toujours égale à . | `python-tutorial-intro` | f2 | Note how the start is always included, and the end always excluded. This makes sure that s[:i] + s[i:] is always equal to s: | 33% |
| | |  | f1 | While indexing is used to obtain individual characters, slicing allows you to obtain a substring: | 0% |
| 12 | Sur une liste, cette écriture fabrique une nouvelle liste qui contient les mêmes éléments. | `python-tutorial-intro` | f5 | All slice operations return a new list containing the requested elements. | 43% |
| | |  | f6 | Assignment to slices is also possible, and this can even change the size of the list or clear it entirely: | 29% |
| 13 | Python les convertit en ajoutant la longueur totale de la séquence, soit . | `python-stdtypes` | f8 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. | 14% |
| | |  | f9 | If i is greater than or equal to j, the slice is empty. | 14% |
| 14 | Quand tu écris sur un mot de six lettres, Python lève une . | `python-tutorial-intro` | f16 | Python strings cannot be changed — they are immutable. Therefore, assigning to an indexed position in the string results in an error: | 29% |
| | |  | f1 | While indexing is used to obtain individual characters, slicing allows you to obtain a substring: | 0% |
| 15 | Avec un slice comme ou , Python ne plante pas. | `python-tutorial-intro` | f3 | One way to remember how slices work is to think of the indices as pointing between characters, with the left edge of the first character numbered 0. Then the right edge of the last character of a string of n characters … | 50% |
| | |  | f16 | Python strings cannot be changed — they are immutable. Therefore, assigning to an indexed position in the string results in an error: | 50% |
| 16 | Avec un pas positif, il ramène une borne trop grande à et une borne trop négative à . | `python-stdtypes` | f9 | If i is greater than or equal to j, the slice is empty. | 17% |
| | |  | f10 | When k is positive, i and j are reduced to len(s) if they are greater. When k is negative, i and j are reduced to len(s) - 1 if they are greater. If i or j are omitted or None, they become “end” values (which end depend… | 17% |
| 17 | Il renvoie simplement une séquence vide : pour une liste ou pour une chaîne. | `python-stdtypes` | f9 | If i is greater than or equal to j, the slice is empty. | 33% |
| | |  | f8 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. | 17% |
| 18 | ### Avancer avec un pas : Tu peux ajouter un deuxième deux-points et un troisième entier : . | `python-reference-expr` | f11 | Any of the expressions may be omitted, but a slice must contain at least one colon: | 25% |
| 19 | Par défaut, ce pas vaut . | `python-stdtypes` | f7 | The slice of s from i to j is defined as the sequence of items with index k such that i <= k < j. If i is omitted or None, use 0. If j is omitted or None, use len(s). | 50% |
| | |  | f9 | If i is greater than or equal to j, the slice is empty. | 50% |
| 20 | Attention : un pas égal à est interdit et provoque une erreur. | `python-stdtypes` | f9 | If i is greater than or equal to j, the slice is empty. | 20% |
| | |  | f10 | When k is positive, i and j are reduced to len(s) if they are greater. When k is negative, i and j are reduced to len(s) - 1 if they are greater. If i or j are omitted or None, they become “end” values (which end depend… | 20% |
| 21 | Si tu omets les bornes en écrivant , Python part automatiquement de la fin pour remonter jusqu'au début. | `python-stdtypes` | f8 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. | 10% |
| | |  | f10 | When k is positive, i and j are reduced to len(s) if they are greater. When k is negative, i and j are reduced to len(s) - 1 if they are greater. If i or j are omitted or None, they become “end” values (which end depend… | 10% |
| 22 | ### Nouvelle séquence et différence entre chaîne et liste Sur une liste ou une chaîne, toute lecture par slicing crée une nouvelle séquence en mémoire. | `python-tutorial-intro` | f5 | All slice operations return a new list containing the requested elements. | 36% |
| | |  | f1 | While indexing is used to obtain individual characters, slicing allows you to obtain a substring: | 18% |
| 23 | Une chaîne de caractères est **immuable** : écrire déclenche une . | `python-tutorial-intro` | f1 | While indexing is used to obtain individual characters, slicing allows you to obtain a substring: | 20% |
| | |  | f16 | Python strings cannot be changed — they are immutable. Therefore, assigning to an indexed position in the string results in an error: | 20% |
| 24 | Tu utilises la concaténation, par exemple . | `python-tutorial-intro` | f1 | While indexing is used to obtain individual characters, slicing allows you to obtain a substring: | 0% |
| | |  | f2 | Note how the start is always included, and the end always excluded. This makes sure that s[:i] + s[i:] is always equal to s: | 0% |
| 25 | Tu peux même changer sa taille en insérant ou supprimant des éléments. | `python-tutorial-intro` | f6 | Assignment to slices is also possible, and this can even change the size of the list or clear it entirely: | 43% |
| | |  | f3 | One way to remember how slices work is to think of the indices as pointing between characters, with the left edge of the first character numbered 0. Then the right edge of the last character of a string of n characters … | 14% |
| 26 | Écrire vide entièrement la liste. | `python-tutorial-intro` | f5 | All slice operations return a new list containing the requested elements. | 25% |
| | |  | f6 | Assignment to slices is also possible, and this can even change the size of the list or clear it entirely: | 25% |

## Termes en gras absents du glossaire

- slicing

## Sorties de commande sans date de relevé

- aucune
