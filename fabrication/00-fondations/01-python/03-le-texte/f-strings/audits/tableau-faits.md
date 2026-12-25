# Tableau des faits — f-strings

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Pour éviter ce bricolage, Python propose une syntaxe beaucoup plus directe : la **f-string** (en anglais : *formatted string literal*). | `python-tutorial-io` | f2 | Inside this string, you can write a Python expression between { and } characters that can refer to variables or literal values. | 27% |
| | |  | f1 | To use formatted string literals, begin a string with f or F before the opening quotation mark or triple quotation mark. | 18% |
| 2 | Tu places la lettre ou juste devant le guillemet d'ouverture ou le triple guillemet. | `python-tutorial-io` | f1 | To use formatted string literals, begin a string with f or F before the opening quotation mark or triple quotation mark. | 43% |
| | |  | f17 | The example also prints percentage multiplied by 100, with 2 decimal places and followed by a percent sign (see Format specification mini-language for details). | 14% |
| 3 | Chaque case s'écrit entre accolades, avec pour ouvrir et pour fermer. | `python-tutorial-io` | f2 | Inside this string, you can write a Python expression between { and } characters that can refer to variables or literal values. | 14% |
| | |  | f1 | To use formatted string literals, begin a string with f or F before the opening quotation mark or triple quotation mark. | 0% |
| 4 | À l'intérieur des accolades, tu écris une expression Python : un nom de variable, un nombre ou un calcul. | `python-tutorial-io` | f2 | Inside this string, you can write a Python expression between { and } characters that can refer to variables or literal values. | 33% |
| | |  | f3 | An optional format specifier can follow the expression. This allows greater control over how the value is formatted. | 11% |
| 5 | Il transforme ensuite le résultat en texte, comme s'il appelait . | `python-library-string` | f6 | If you need to include a brace character in the literal text, it can be escaped by doubling: {{ and }}. | 14% |
| | |  | f7 | A general convention is that an empty format specification produces the same result as if you had called str() on the value. | 14% |
| 6 | Tu peux écrire un calcul arithmétique, comme , ou appeler une méthode sur une chaîne. | `python-tutorial-io` | f1 | To use formatted string literals, begin a string with f or F before the opening quotation mark or triple quotation mark. | 12% |
| | |  | f2 | Inside this string, you can write a Python expression between { and } characters that can refer to variables or literal values. | 12% |
| 7 | Par défaut, une expression sans consigne particulière s'affiche exactement comme avec . | `python-library-string` | f8 | Forces the field to be left-aligned within the available space (this is the default for most objects). | 14% |
| | |  | f9 | Forces the field to be right-aligned within the available space (this is the default for numbers). | 14% |
| 8 | Tu peux alors placer juste après l'expression pour appliquer avant le formatage. | `python-tutorial-io` | f3 | An optional format specifier can follow the expression. This allows greater control over how the value is formatted. | 22% |
| | |  | f1 | To use formatted string literals, begin a string with f or F before the opening quotation mark or triple quotation mark. | 11% |
| 9 | Il existe aussi pour et pour . | `python-tutorial-io` | f1 | To use formatted string literals, begin a string with f or F before the opening quotation mark or triple quotation mark. | 0% |
| | |  | f2 | Inside this string, you can write a Python expression between { and } characters that can refer to variables or literal values. | 0% |
| 10 | Tu peux enfin écrire une f-string sur plusieurs lignes avec des triples guillemets ( ). | `python-tutorial-io` | f2 | Inside this string, you can write a Python expression between { and } characters that can refer to variables or literal values. | 25% |
| | |  | f1 | To use formatted string literals, begin a string with f or F before the opening quotation mark or triple quotation mark. | 12% |
| 11 | Tu écris ensuite un **spécificateur de format** (*format specifier*). | `python-tutorial-io` | f3 | An optional format specifier can follow the expression. This allows greater control over how the value is formatted. | 60% |
| | |  | f5 | The = specifier can be used to expand an expression to the text of the expression, an equal sign, then the representation of the evaluated expression: | 40% |
| 12 | On écrit d'abord le remplissage et l'alignement, puis la largeur minimale, puis le séparateur, la précision et le type. | `python-library-string` | f11 | If a valid align value is specified, it can be preceded by a fill character that can be any character and defaults to a space if omitted. It is not possible to use a literal curly brace (”{” or “}”) as the fill characte… | 20% |
| | |  | f9 | Forces the field to be right-aligned within the available space (this is the default for numbers). | 10% |
| 13 | Pour régler le nombre de décimales d'un flottant, écris après . | `python-library-string` | f12 | The precision is a decimal integer indicating how many digits should be displayed after the decimal point for presentation types 'f' and 'F' | 14% |
| | |  | f6 | If you need to include a brace character in the literal text, it can be escaped by doubling: {{ and }}. | 0% |
| 14 | Ici, indique le nombre de chiffres voulus après le point. | `python-library-string` | f12 | The precision is a decimal integer indicating how many digits should be displayed after the decimal point for presentation types 'f' and 'F' | 57% |
| | |  | f13 | Inserts a comma every 3 digits for integer presentation type 'd' and floating-point presentation types, excluding 'n'. | 29% |
| 15 | Pour afficher un pourcentage à partir d'un ratio comme , utilise le type avec une précision. | `python-tutorial-io` | f17 | The example also prints percentage multiplied by 100, with 2 decimal places and followed by a percent sign (see Format specification mini-language for details). | 22% |
| | |  | f1 | To use formatted string literals, begin a string with f or F before the opening quotation mark or triple quotation mark. | 0% |
| 16 | Par exemple, multiplie automatiquement la valeur par 100, garde une décimale et ajoute le signe . | `python-tutorial-io` | f17 | The example also prints percentage multiplied by 100, with 2 decimal places and followed by a percent sign (see Format specification mini-language for details). | 67% |
| | |  | f5 | The = specifier can be used to expand an expression to the text of the expression, an equal sign, then the representation of the evaluated expression: | 22% |
| 17 | L'option insère une virgule tous les trois chiffres. | `python-library-string` | f13 | Inserts a comma every 3 digits for integer presentation type 'd' and floating-point presentation types, excluding 'n'. | 83% |
| | |  | f14 | Inserts an underscore every 3 digits for integer presentation type 'd' and floating-point presentation types, excluding 'n'. | 67% |
| 18 | L'option insère un tiret bas tous les trois chiffres. | `python-library-string` | f14 | Inserts an underscore every 3 digits for integer presentation type 'd' and floating-point presentation types, excluding 'n'. | 86% |
| | |  | f13 | Inserts a comma every 3 digits for integer presentation type 'd' and floating-point presentation types, excluding 'n'. | 57% |
| 19 | Ces deux options fonctionnent avec le type entier et les nombres à virgule. | `python-library-string` | f13 | Inserts a comma every 3 digits for integer presentation type 'd' and floating-point presentation types, excluding 'n'. | 43% |
| | |  | f12 | The precision is a decimal integer indicating how many digits should be displayed after the decimal point for presentation types 'f' and 'F' | 29% |
| 20 | Sans alignement explicite, ce remplit l'espace libre avec des zéros tout en gardant un éventuel signe devant. | `python-library-string` | f15 | When no explicit alignment is given, preceding the width field by a zero ('0') character enables sign-aware zero-padding for numeric types, excluding complex. | 55% |
| | |  | f10 | Forces the field to be centered within the available space. | 9% |
| 21 | Pour aligner plusieurs lignes en colonnes propres, indique une largeur minimale en caractères juste après . | `python-tutorial-io` | f4 | Passing an integer after the ':' will cause that field to be a minimum number of characters wide. This is useful for making columns line up. | 45% |
| | |  | f3 | An optional format specifier can follow the expression. This allows greater control over how the value is formatted. | 9% |
| 22 | Par défaut, Python aligne le texte à gauche et les nombres à droite. | `python-library-string` | f8 | Forces the field to be left-aligned within the available space (this is the default for most objects). | 71% |
| | |  | f9 | Forces the field to be right-aligned within the available space (this is the default for numbers). | 43% |
| 23 | Tu peux imposer ton choix avec pour la gauche, pour la droite et pour le centre. | `python-library-string` | f8 | Forces the field to be left-aligned within the available space (this is the default for most objects). | 50% |
| | |  | f9 | Forces the field to be right-aligned within the available space (this is the default for numbers). | 17% |
| 24 | Si le texte dépasse la largeur minimale, Python ne le coupe pas : la colonne s'élargit simplement pour garder toute l'information. | `python-library-string` | f6 | If you need to include a brace character in the literal text, it can be escaped by doubling: {{ and }}. | 8% |
| | |  | f15 | When no explicit alignment is given, preceding the width field by a zero ('0') character enables sign-aware zero-padding for numeric types, excluding complex. | 8% |
| 25 | Tu peux même choisir un caractère de remplissage devant , ou , à la place de l'espace par défaut. | `python-library-string` | f11 | If a valid align value is specified, it can be preceded by a fill character that can be any character and defaults to a space if omitted. It is not possible to use a literal curly brace (”{” or “}”) as the fill characte… | 33% |
| | |  | f7 | A general convention is that an empty format specification produces the same result as if you had called str() on the value. | 11% |
| 26 | Attention toutefois : et ne peuvent pas servir de caractère de remplissage dans une f-string. | `python-library-string` | f11 | If a valid align value is specified, it can be preceded by a fill character that can be any character and defaults to a space if omitted. It is not possible to use a literal curly brace (”{” or “}”) as the fill characte… | 71% |
| | |  | f6 | If you need to include a brace character in the literal text, it can be escaped by doubling: {{ and }}. | 0% |
| 27 | Python propose un raccourci très utile : ajoute juste après l'expression dans les accolades. | `python-tutorial-io` | f3 | An optional format specifier can follow the expression. This allows greater control over how the value is formatted. | 20% |
| | |  | f2 | Inside this string, you can write a Python expression between { and } characters that can refer to variables or literal values. | 10% |
| 28 | Pour un texte, affiche aussi les guillemets autour de la valeur. | `python-tutorial-io` | f5 | The = specifier can be used to expand an expression to the text of the expression, an equal sign, then the representation of the evaluated expression: | 33% |
| | |  | f3 | An optional format specifier can follow the expression. This allows greater control over how the value is formatted. | 17% |
| 29 | Pour les afficher comme du texte normal, il faut donc les doubler. | `python-library-string` | f6 | If you need to include a brace character in the literal text, it can be escaped by doubling: {{ and }}. | 29% |
| | |  | f12 | The precision is a decimal integer indicating how many digits should be displayed after the decimal point for presentation types 'f' and 'F' | 14% |
| 30 | Écris pour obtenir , et pour obtenir . | `python-library-string` | f6 | If you need to include a brace character in the literal text, it can be escaped by doubling: {{ and }}. | 0% |
| | |  | f7 | A general convention is that an empty format specification produces the same result as if you had called str() on the value. | 0% |

## Termes en gras absents du glossaire

- f-string
- spécificateur de format

## Sorties de commande sans date de relevé

- aucune
