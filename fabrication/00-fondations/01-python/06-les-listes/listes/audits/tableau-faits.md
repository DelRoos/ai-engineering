# Tableau des faits — listes

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | On appelle cela une **liste** (*list*). | `python-tutorial-intro` | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 50% |
| | |  | f9 | It is possible to nest lists (create lists containing other lists), for example: | 25% |
| 2 | ### Créer une liste avec des crochets Pour créer une liste, tu places tes valeurs entre crochets et . | `python-tutorial-intro` | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 67% |
| | |  | f9 | It is possible to nest lists (create lists containing other lists), for example: | 17% |
| 3 | Tu les sépares par des virgules. | `python-tutorial-intro` | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 50% |
| | |  | f6 | Unlike strings, which are immutable, lists are a mutable type, i.e. it is possible to change their content: | 0% |
| 4 | Une liste contient le plus souvent des valeurs du même type, comme des entiers pour des prix en FCFA. | `python-tutorial-intro` | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 50% |
| | |  | f6 | Unlike strings, which are immutable, lists are a mutable type, i.e. it is possible to change their content: | 10% |
| 5 | Python autorise aussi de mélanger des types différents dans une même liste. | `python-tutorial-intro` | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 50% |
| | |  | f8 | Python strings cannot be changed — they are immutable. | 12% |
| 6 | Tu peux aussi placer une liste à l'intérieur d'une autre liste. | `python-tutorial-intro` | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 14% |
| | |  | f8 | Python strings cannot be changed — they are immutable. | 14% |
| 7 | Pour lire un élément précis, tu enchaînes deux paires de crochets. | `python-tutorial-intro` | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 14% |
| | |  | f6 | Unlike strings, which are immutable, lists are a mutable type, i.e. it is possible to change their content: | 0% |
| 8 | Pour créer une liste vide, tu écris simplement une paire de crochets sans rien dedans : . | `python-stdtypes` | f2 | Using a pair of square brackets to denote the empty list: [] | 56% |
| | |  | f5 | An IndexError is raised if i is outside the sequence range. | 11% |
| 9 | Le constructeur sans argument crée également une liste vide. | `python-stdtypes` | f2 | Using a pair of square brackets to denote the empty list: [] | 50% |
| | |  | f5 | An IndexError is raised if i is outside the sequence range. | 17% |
| 10 | Comme pour les chaînes de caractères vues au chapitre 3, la position d'un élément s'appelle un **indice** (*index*). | `python-stdtypes` | f3 | ith item of s, origin 0 | 27% |
| | |  | f4 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. But note that -0 is still 0. | 27% |
| 11 | Ainsi, lit le premier élément et lit le deuxième. | `python-stdtypes` | f3 | ith item of s, origin 0 | 40% |
| | |  | f2 | Using a pair of square brackets to denote the empty list: [] | 0% |
| 12 | Python propose aussi des indices négatifs pour compter depuis la fin de la liste. | `python-stdtypes` | f2 | Using a pair of square brackets to denote the empty list: [] | 11% |
| | |  | f3 | ith item of s, origin 0 | 11% |
| 13 | L'indice désigne toujours le dernier élément, et l'avant-dernier. | `python-stdtypes` | f4 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. But note that -0 is still 0. | 33% |
| | |  | f3 | ith item of s, origin 0 | 17% |
| 14 | En interne, Python ajoute la taille de la liste à l'indice négatif pour trouver la position. | `python-stdtypes` | f4 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. But note that -0 is still 0. | 22% |
| | |  | f2 | Using a pair of square brackets to denote the empty list: [] | 11% |
| 15 | Attention à un détail : vaut toujours et désigne donc le premier élément. | `python-stdtypes` | f4 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. But note that -0 is still 0. | 38% |
| | |  | f3 | ith item of s, origin 0 | 25% |
| 16 | Si tu demandes un indice qui n'existe pas, Python s'arrête et lève une erreur . | `python-stdtypes` | f5 | An IndexError is raised if i is outside the sequence range. | 43% |
| | |  | f4 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. But note that -0 is still 0. | 14% |
| 17 | Non, car une liste est **modifiable** (*mutable*) : tu peux changer son contenu après sa création. | `python-tutorial-intro` | f6 | Unlike strings, which are immutable, lists are a mutable type, i.e. it is possible to change their content: | 30% |
| | |  | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 10% |
| 18 | Pour remplacer un élément précis, tu utilises le signe avec son indice : . | `python-stdtypes` | f3 | ith item of s, origin 0 | 17% |
| | |  | f4 | If i or j is negative, the index is relative to the end of sequence s: len(s) + i or len(s) + j is substituted. But note that -0 is still 0. | 17% |
| 19 | Python remplace directement la valeur rangée à l'indice par le nouveau montant. | `python-stdtypes` | f7 | item i of s is replaced by x | 12% |
| | |  | f2 | Using a pair of square brackets to denote the empty list: [] | 0% |
| 20 | Les chaînes sont immuables : une fois créées, tu ne peux pas remplacer un seul caractère. | `python-tutorial-intro` | f6 | Unlike strings, which are immutable, lists are a mutable type, i.e. it is possible to change their content: | 25% |
| | |  | f8 | Python strings cannot be changed — they are immutable. | 12% |
| 21 | Il lève alors une erreur . | `python-tutorial-intro` | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 0% |
| | |  | f6 | Unlike strings, which are immutable, lists are a mutable type, i.e. it is possible to change their content: | 0% |
| 22 | La boucle vue au chapitre précédent sait donc la parcourir du début à la fin. | `python-tutorial-controlflow` | f10 | Python’s for statement iterates over the items of any sequence (a list or a string), in the order that they appear in the sequence. | 11% |
| 23 | **Symptôme** : le programme plante avec une erreur ( ). | `python-stdtypes` | f5 | An IndexError is raised if i is outside the sequence range. | 25% |
| | |  | f2 | Using a pair of square brackets to denote the empty list: [] | 0% |
| 24 | **Symptôme** : modifier un élément par indice lève . | `python-tutorial-intro` | f8 | Python strings cannot be changed — they are immutable. | 40% |
| | |  | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 0% |
| 25 | Une chaîne est immuable et refuse qu'on modifie un caractère sur place. | `python-tutorial-intro` | f8 | Python strings cannot be changed — they are immutable. | 43% |
| | |  | f1 | The most versatile is the list, which can be written as a list of comma-separated values (items) between square brackets. Lists might contain items of different types, but usually the items all have the same type. | 0% |

## Termes en gras absents du glossaire

- modifiable

## Sorties de commande sans date de relevé

- aucune
