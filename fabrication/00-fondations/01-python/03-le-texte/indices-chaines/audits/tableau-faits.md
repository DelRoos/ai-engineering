# Tableau des faits — indices-chaines

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Accéder à une lettre par sa position Une chaîne de caractères ( ) range ses caractères les uns après les autres, dans un ordre précis. | `python-stdtypes` | f12 | Since there is no separate “character” type, indexing a string produces strings of length 1. | 9% |
| | |  | f11 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 0% |
| 2 | Entre ces crochets, tu places un nombre entier qui indique la position voulue. | `python-tutorial-intro` | f7 | Therefore, assigning to an indexed position in the string results in an error: | 12% |
| | |  | f1 | Strings can be indexed (subscripted), with the first character having index 0. | 0% |
| 3 | En Python, le comptage commence toujours à pour le premier caractère. | `python-tutorial-intro` | f1 | Strings can be indexed (subscripted), with the first character having index 0. | 33% |
| | |  | f2 | There is no separate character type; a character is simply a string of size one: | 33% |
| 4 | Il n'existe pas de type séparé pour un caractère isolé. | `python-tutorial-intro` | f2 | There is no separate character type; a character is simply a string of size one: | 80% |
| | |  | f1 | Strings can be indexed (subscripted), with the first character having index 0. | 20% |
| 5 | Lorsque tu lis , Python te renvoie simplement une chaîne de caractères ( ) de longueur . | `python-stdtypes` | f12 | Since there is no separate “character” type, indexing a string produces strings of length 1. | 25% |
| | |  | f11 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 12% |
| 6 | Python propose une solution directe pour cela : les indices négatifs. | `python-tutorial-intro` | f3 | Indices may also be negative numbers, to start counting from the right: | 29% |
| | |  | f4 | Note that since -0 is the same as 0, negative indices start from -1. | 29% |
| 7 | Un indice négatif permet de compter à partir de la droite, donc depuis la fin de la chaîne. | `python-tutorial-intro` | f3 | Indices may also be negative numbers, to start counting from the right: | 30% |
| | |  | f2 | There is no separate character type; a character is simply a string of size one: | 10% |
| 8 | En mathématiques, est égal à , qui désigne déjà le tout premier caractère. | `python-tutorial-intro` | f1 | Strings can be indexed (subscripted), with the first character having index 0. | 29% |
| | |  | f2 | There is no separate character type; a character is simply a string of size one: | 14% |
| 9 | Python fournit la fonction intégrée (abréviation de *length*, longueur) pour compter les caractères d'une chaîne. | `python-tutorial-intro` | f9 | The built-in function len() returns the length of a string: | 64% |
| | |  | f2 | There is no separate character type; a character is simply a string of size one: | 18% |
| 10 | Tu lui donnes une chaîne entre parenthèses, et elle renvoie un entier ( ). | `python-functions` | f10 | Return the length (the number of items) of an object. The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set). | 29% |
| 11 | En Python, une chaîne est une séquence de points de code Unicode. | `python-stdtypes` | f11 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 67% |
| | |  | f12 | Since there is no separate “character” type, indexing a string produces strings of length 1. | 17% |
| 12 | ### Lire, oui ; modifier en place, non En Python, les chaînes de caractères sont **immuables** (*immutable*) : une fois créées, leur contenu ne peut plus changer. | `python-tutorial-intro` | f6 | Python strings cannot be changed — they are immutable. | 25% |
| | |  | f1 | Strings can be indexed (subscripted), with the first character having index 0. | 6% |
| 13 | ### Lire, oui ; modifier en place, non En Python, les chaînes de caractères sont **immuables** (*immutable*) : une fois créées, leur contenu ne peut plus changer. | `python-stdtypes` | f11 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 19% |
| | |  | f12 | Since there is no separate “character” type, indexing a string produces strings of length 1. | 0% |
| 14 | Tu peux lire n'importe quel caractère avec , mais tu ne peux pas écrire pour le remplacer. | `python-tutorial-intro` | f1 | Strings can be indexed (subscripted), with the first character having index 0. | 12% |
| | |  | f2 | There is no separate character type; a character is simply a string of size one: | 12% |
| 15 | Si tu tentes quand même de modifier une lettre sur place, Python refuse et lève une erreur . | `python-tutorial-intro` | f2 | There is no separate character type; a character is simply a string of size one: | 10% |
| | |  | f5 | Attempting to use an index that is too large will result in an error: | 10% |
| 16 | Pour corriger une faute de frappe dans un code, tu dois construire une nouvelle chaîne. | `python-tutorial-intro` | f8 | If you need a different string, you should create a new one: | 25% |
| | |  | f2 | There is no separate character type; a character is simply a string of size one: | 12% |
| 17 | Demander l'indice dépasse la fin de la chaîne et déclenche une **IndexError** (erreur d'indice hors limites). | `python-tutorial-intro` | f5 | Attempting to use an index that is too large will result in an error: | 18% |
| | |  | f1 | Strings can be indexed (subscripted), with the first character having index 0. | 9% |
| 18 | ### Les deux erreurs classiques **Symptôme :** Python arrête le script et affiche . | `python-tutorial-intro` | f2 | There is no separate character type; a character is simply a string of size one: | 12% |
| | |  | f6 | Python strings cannot be changed — they are immutable. | 12% |
| 19 | Python affiche alors . | `python-tutorial-intro` | f2 | There is no separate character type; a character is simply a string of size one: | 33% |
| | |  | f6 | Python strings cannot be changed — they are immutable. | 33% |
| 20 | Or, une chaîne est immuable et refuse toute modification sur place. | `python-tutorial-intro` | f2 | There is no separate character type; a character is simply a string of size one: | 17% |
| | |  | f7 | Therefore, assigning to an indexed position in the string results in an error: | 17% |
| 21 | **Correction :** Crée une nouvelle chaîne au lieu de modifier l'ancienne, par exemple . | `python-tutorial-intro` | f8 | If you need a different string, you should create a new one: | 25% |
| | |  | f2 | There is no separate character type; a character is simply a string of size one: | 12% |

## Termes en gras absents du glossaire

- indice
- immuables
- IndexError

## Sorties de commande sans date de relevé

- aucune
