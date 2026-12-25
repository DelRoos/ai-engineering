# Tableau des faits — caracteres-speciaux

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il annonce une **séquence d'échappement** (*escape sequence*) dont le sens dépend du caractère suivant. | `python-lexical` | f7 | Inside a string literal, the backslash (\) character introduces an escape sequence, which has special meaning depending on the character after the backslash. | 80% |
| | |  | f10 | Unrecognized escape sequences produce a SyntaxWarning. In a future Python version they will raise a SyntaxError. | 30% |
| 2 | Par exemple, utilise pour garder l'apostrophe sans fermer la chaîne trop tôt. | `python-tutorial-intro` | f1 | To quote a quote, we need to “escape” it, by preceding it with \. | 12% |
| | |  | f3 | If you don’t want characters prefaced by \ to be interpreted as special characters, you can use raw strings by adding an r before the first quote: | 12% |
| 3 | Les deux types de guillemets traitent et les autres séquences de la même manière. | `python-tutorial-intro` | f13 | Unlike other languages, special characters such as \n have the same meaning with both single ('...') and double ("...") quotes. | 25% |
| | |  | f1 | To quote a quote, we need to “escape” it, by preceding it with \. | 12% |
| 4 | Lorsque rencontre , l'affichage passe aussitôt à la ligne suivante. | `python-tutorial-intro` | f5 | String literals can span multiple lines. One way is using triple-quotes: """...""" or '''...'''. End-of-line characters are automatically included in the string, but it’s possible to prevent this by adding a \ at the en… | 14% |
| | |  | f1 | To quote a quote, we need to “escape” it, by preceding it with \. | 0% |
| 5 | La deuxième séquence est , qui produit une tabulation horizontale. | `python-lexical` | f14 | ASCII Horizontal Tab (TAB) | 60% |
| | |  | f10 | Unrecognized escape sequences produce a SyntaxWarning. In a future Python version they will raise a SyntaxError. | 40% |
| 6 | La troisième est , qui sert à écrire un véritable antislash dans le texte. | `python-lexical` | f9 | To include a backslash in a non-raw Python string literal, it must be doubled. The \\ escape sequence denotes a single backslash character: | 33% |
| | |  | f12 | Specifically, a raw literal cannot end in a single backslash (since the backslash would escape the following quote character). | 17% |
| 7 | Comme un seul annonce une séquence spéciale, il faut le doubler pour afficher le symbole lui-même. | `python-lexical` | f9 | To include a backslash in a non-raw Python string literal, it must be doubled. The \\ escape sequence denotes a single backslash character: | 18% |
| | |  | f7 | Inside a string literal, the backslash (\) character introduces an escape sequence, which has special meaning depending on the character after the backslash. | 9% |
| 8 | Sans , le mode interactif affiche la représentation avec guillemets et visibles. | `python-tutorial-intro` | f2 | The print() function produces a more readable output, by omitting the enclosing quotes and by printing escaped and special characters: | 17% |
| | |  | f5 | String literals can span multiple lines. One way is using triple-quotes: """...""" or '''...'''. End-of-line characters are automatically included in the string, but it’s possible to prevent this by adding a \ at the en… | 17% |
| 9 | Avec , Python retire les guillemets et affiche l'effet de chaque caractère spécial de façon lisible. | `python-tutorial-intro` | f2 | The print() function produces a more readable output, by omitting the enclosing quotes and by printing escaped and special characters: | 20% |
| | |  | f3 | If you don’t want characters prefaced by \ to be interpreted as special characters, you can use raw strings by adding an r before the first quote: | 10% |
| 10 | Pour un texte sur plusieurs lignes, Python propose les triples guillemets : ou . | `python-tutorial-intro` | f5 | String literals can span multiple lines. One way is using triple-quotes: """...""" or '''...'''. End-of-line characters are automatically included in the string, but it’s possible to prevent this by adding a \ at the en… | 57% |
| | |  | f2 | The print() function produces a more readable output, by omitting the enclosing quotes and by printing escaped and special characters: | 14% |
| 11 | Tout ce que tu tapes dedans, y compris tes retours à la ligne, reste dans la chaîne. | `python-lexical` | f8b | Unescaped newlines are also allowed and retained: | 25% |
| | |  | f7 | Inside a string literal, the backslash (\) character introduces an escape sequence, which has special meaning depending on the character after the backslash. | 12% |
| 12 | À l'intérieur d'un bloc , tu peux écrire des apostrophes et des guillemets doubles sans les échapper. | `python-lexical` | f7 | Inside a string literal, the backslash (\) character introduces an escape sequence, which has special meaning depending on the character after the backslash. | 22% |
| | |  | f8 | In triple-quoted literals, unescaped quotes are allowed (and are retained), except that three unescaped quotes in a row terminate the literal, if they are of the same kind (' or ") used at the start: | 22% |
| 13 | Seule une suite de trois guillemets identiques à ceux du début ferme la chaîne. | `python-lexical` | f8 | In triple-quoted literals, unescaped quotes are allowed (and are retained), except that three unescaped quotes in a row terminate the literal, if they are of the same kind (' or ") used at the start: | 44% |
| | |  | f8b | Unescaped newlines are also allowed and retained: | 22% |
| 14 | Ajoute simplement un à la fin de la première ligne. | `python-tutorial-intro` | f5 | String literals can span multiple lines. One way is using triple-quotes: """...""" or '''...'''. End-of-line characters are automatically included in the string, but it’s possible to prevent this by adding a \ at the en… | 60% |
| | |  | f1 | To quote a quote, we need to “escape” it, by preceding it with \. | 0% |
| 15 | Ce final demande à Python d'ignorer le retour à la ligne qui suit immédiatement. | `python-lexical` | f7 | Inside a string literal, the backslash (\) character introduces an escape sequence, which has special meaning depending on the character after the backslash. | 12% |
| | |  | f8b | Unescaped newlines are also allowed and retained: | 12% |
| 16 | Python propose donc la **raw string** (chaîne brute) avec la lettre ou devant le premier guillemet. | `python-lexical` | f9 | To include a backslash in a non-raw Python string literal, it must be doubled. The \\ escape sequence denotes a single backslash character: | 36% |
| | |  | f12 | Specifically, a raw literal cannot end in a single backslash (since the backslash would escape the following quote character). | 36% |
| 17 | Dans une chaîne brute, Python lit chaque antislash comme un caractère ordinaire sans interpréter les séquences d'échappement. | `python-lexical` | f9 | To include a backslash in a non-raw Python string literal, it must be doubled. The \\ escape sequence denotes a single backslash character: | 33% |
| | |  | f7 | Inside a string literal, the backslash (\) character introduces an escape sequence, which has special meaning depending on the character after the backslash. | 25% |
| 18 | Une chaîne brute ne peut jamais finir par un seul antislash, ni par un nombre impair d'antislashs. | `python-tutorial-intro` | f4 | a raw string may not end in an odd number of \ characters | 60% |
| | |  | f3 | If you don’t want characters prefaced by \ to be interpreted as special characters, you can use raw strings by adding an r before the first quote: | 30% |
| 19 | Même dans une chaîne brute, un devant le guillemet fermant échappe ce guillemet. | `python-lexical` | f12 | Specifically, a raw literal cannot end in a single backslash (since the backslash would escape the following quote character). | 57% |
| | |  | f7 | Inside a string literal, the backslash (\) character introduces an escape sequence, which has special meaning depending on the character after the backslash. | 14% |
| 20 | Avec une séquence inconnue comme , Python 3.12+ affiche un et prévoit une plus tard. | `python-lexical` | f10 | Unrecognized escape sequences produce a SyntaxWarning. In a future Python version they will raise a SyntaxError. | 29% |
| | |  | f7 | Inside a string literal, the backslash (\) character introduces an escape sequence, which has special meaning depending on the character after the backslash. | 14% |
| 21 | Écrire un antislash juste avant le guillemet fermant d'une chaîne brute empêche Python de fermer la chaîne. | `python-lexical` | f12 | Specifically, a raw literal cannot end in a single backslash (since the backslash would escape the following quote character). | 42% |
| | |  | f9 | To include a backslash in a non-raw Python string literal, it must be doubled. The \\ escape sequence denotes a single backslash character: | 25% |

## Termes en gras absents du glossaire

- antislash
- séquence d'échappement
- raw string

## Sorties de commande sans date de relevé

- aucune
