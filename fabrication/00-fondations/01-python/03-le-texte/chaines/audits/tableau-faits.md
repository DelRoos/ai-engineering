# Tableau des faits — chaines

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python, toute donnée textuelle est représentée par une **chaîne de caractères** (*string*), dont le type s'appelle **str**. | `python-stdtypes` | f1 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 33% |
| | |  | f13 | If object is not provided, returns the empty string. | 25% |
| 2 | En Python, toute donnée textuelle est représentée par une **chaîne de caractères** (*string*), dont le type s'appelle **str**. | `python-tutorial-intro` | f2 | Python can manipulate text (represented by type str, so-called “strings”) as well as numbers. | 25% |
| | |  | f9 | Two or more string literals (i.e. the ones enclosed between quotes) next to each other are automatically concatenated. | 25% |
| 3 | Une chaîne de caractères est une suite ordonnée de caractères Unicode. | `python-stdtypes` | f1 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 40% |
| | |  | f13 | If object is not provided, returns the empty string. | 20% |
| 4 | Pour créer une chaîne, tu entoures ton texte de guillemets simples ( ) ou de guillemets doubles ( ). | `python-tutorial-intro` | f3 | They can be enclosed in single quotes ('...') or double quotes ("...") with the same result | 57% |
| | |  | f4 | '1975' # digits and numerals enclosed in quotes are also strings | 29% |
| 5 | Les deux écritures produisent exactement le même résultat en mémoire. | `python-tutorial-intro` | f3 | They can be enclosed in single quotes ('...') or double quotes ("...") with the same result | 43% |
| | |  | f9 | Two or more string literals (i.e. the ones enclosed between quotes) next to each other are automatically concatenated. | 14% |
| 6 | C'est très pratique dès que ton texte contient déjà une apostrophe ou une citation. | `python-stdtypes` | f1 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 0% |
| | |  | f5 | Single quotes: 'allows embedded "double" quotes' Double quotes: "allows embedded 'single' quotes" | 0% |
| 7 | À l'inverse, si ton texte contient des guillemets doubles, entoure-le de guillemets simples : . | `python-stdtypes` | f5 | Single quotes: 'allows embedded "double" quotes' Double quotes: "allows embedded 'single' quotes" | 43% |
| | |  | f1 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 0% |
| 8 | Attention à un piège classique : des chiffres entourés de guillemets forment aussi du texte, pas un nombre. | `python-tutorial-intro` | f4 | '1975' # digits and numerals enclosed in quotes are also strings | 60% |
| | |  | f2 | Python can manipulate text (represented by type str, so-called “strings”) as well as numbers. | 10% |
| 9 | Une chaîne peut même ne contenir aucun caractère du tout : ou représente la chaîne vide. | `python-stdtypes` | f13 | If object is not provided, returns the empty string. | 22% |
| | |  | f8 | The + (concatenation) and * (repetition) operations have the same priority as the corresponding numeric operations. | 11% |
| 10 | Appeler sans argument renvoie aussi cette chaîne vide. | `python-stdtypes` | f13 | If object is not provided, returns the empty string. | 83% |
| | |  | f1 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 0% |
| 11 | En revanche, la fonction retire ces guillemets pour afficher un texte propre à l'écran. | `python-tutorial-intro` | f6 | The print() function produces a more readable output, by omitting the enclosing quotes | 25% |
| | |  | f2 | Python can manipulate text (represented by type str, so-called “strings”) as well as numbers. | 12% |
| 12 | En Python, coller deux chaînes bout à bout s'appelle la **concaténation** (*concatenation*). | `python-tutorial-intro` | f7 | Strings can be concatenated (glued together) with the + operator, and repeated with *: | 25% |
| | |  | f9 | Two or more string literals (i.e. the ones enclosed between quotes) next to each other are automatically concatenated. | 25% |
| 13 | On la réalise avec l'opérateur . | `python-tutorial-intro` | f7 | Strings can be concatenated (glued together) with the + operator, and repeated with *: | 50% |
| | |  | f11 | If you want to concatenate variables or a variable and a literal, use +: | 50% |
| 14 | Tu peux aussi répéter une même chaîne plusieurs fois avec l'opérateur et un nombre entier. | `python-tutorial-intro` | f4 | '1975' # digits and numerals enclosed in quotes are also strings | 30% |
| | |  | f3 | They can be enclosed in single quotes ('...') or double quotes ("...") with the same result | 20% |
| 15 | Tu peux aussi répéter une même chaîne plusieurs fois avec l'opérateur et un nombre entier. | `python-stdtypes` | f14 | s and t are sequences of the same type, n, i, j and k are integers | 20% |
| | |  | f8 | The + (concatenation) and * (repetition) operations have the same priority as the corresponding numeric operations. | 10% |
| 16 | Comme pour les nombres, est prioritaire sur . | `python-stdtypes` | f1 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 0% |
| | |  | f5 | Single quotes: 'allows embedded "double" quotes' Double quotes: "allows embedded 'single' quotes" | 0% |
| 17 | Attention : le facteur doit être un entier ( ). | `python-stdtypes` | f14 | s and t are sequences of the same type, n, i, j and k are integers | 20% |
| | |  | f1 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 0% |
| 18 | Python possède aussi une astuce de syntaxe : deux textes littéraux placés côte à côte se collent automatiquement. | `python-tutorial-intro` | f9 | Two or more string literals (i.e. the ones enclosed between quotes) next to each other are automatically concatenated. | 50% |
| | |  | f2 | Python can manipulate text (represented by type str, so-called “strings”) as well as numbers. | 8% |
| 19 | Mais cette astuce ne marche qu'avec des textes écrits en dur entre guillemets. | `python-tutorial-intro` | f3 | They can be enclosed in single quotes ('...') or double quotes ("...") with the same result | 22% |
| | |  | f4 | '1975' # digits and numerals enclosed in quotes are also strings | 11% |
| 20 | Dès que tu utilises une variable, tu dois obligatoirement écrire l'opérateur . | `python-tutorial-intro` | f11 | If you want to concatenate variables or a variable and a literal, use +: | 29% |
| | |  | f7 | Strings can be concatenated (glued together) with the + operator, and repeated with *: | 14% |
| 21 | Enfin, retiens une propriété essentielle : en Python, une chaîne de caractères est **immuable** (*immutable*). | `python-tutorial-intro` | f3 | They can be enclosed in single quotes ('...') or double quotes ("...") with the same result | 22% |
| | |  | f4 | '1975' # digits and numerals enclosed in quotes are also strings | 22% |
| 22 | Enfin, retiens une propriété essentielle : en Python, une chaîne de caractères est **immuable** (*immutable*). | `python-stdtypes` | f1 | Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. | 33% |
| | |  | f13 | If object is not provided, returns the empty string. | 11% |

## Termes en gras absents du glossaire

- chaîne de caractères
- concaténation
- immuable

## Sorties de commande sans date de relevé

- aucune
