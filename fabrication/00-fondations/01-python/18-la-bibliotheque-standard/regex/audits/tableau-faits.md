# Tableau des faits — regex

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | À partir de Python 3.12, une séquence invalide dans une chaîne normale déclenche un (future ). | `python-doc-re` | f2 | Also, please note that any invalid escape sequences in Python’s usage of the backslash in string literals now generate a SyntaxWarning and in the future this will become a SyntaxError. This behaviour will happen even if… | 88% |
| | |  | f1 | The solution is to use Python’s raw string notation for regular expression patterns; backslashes are not handled in any special way in a string literal prefixed with 'r'. | 25% |
| 2 | Ainsi, transmet bien les deux caractères et au module , et reste suivi de . | `python-doc-re` | f5 | Matches any Unicode decimal digit (that is, any character in Unicode character category [Nd]). | 12% |
| | |  | f6 | Matches Unicode word characters; this includes all Unicode alphanumeric characters (as defined by str.isalnum()), as well as the underscore (_). | 12% |
| 3 | Voici les métacaractères les plus courants pour désigner des caractères : - (point) correspond par défaut à n'importe quel caractère, sauf un saut de ligne. | `python-doc-re` | f3 | In the default mode, this matches any character except a newline. | 64% |
| | |  | f4 | By default, '^' matches only at the beginning of the string, and '$' only at the end of the string and immediately before the newline (if any) at the end of the string. | 29% |
| 4 | - correspond à un chiffre décimal (notamment à ). | `python-doc-re` | f5 | Matches any Unicode decimal digit (that is, any character in Unicode character category [Nd]). | 75% |
| | |  | f3 | In the default mode, this matches any character except a newline. | 25% |
| 5 | Il accepte une lettre (même accentuée en Unicode), un chiffre ou le tiret bas . | `python-doc-re` | f5 | Matches any Unicode decimal digit (that is, any character in Unicode character category [Nd]). | 50% |
| | |  | f6 | Matches Unicode word characters; this includes all Unicode alphanumeric characters (as defined by str.isalnum()), as well as the underscore (_). | 38% |
| 6 | - correspond à un caractère d'espacement : espace, tabulation ou saut de ligne . | `python-doc-re` | f5 | Matches any Unicode decimal digit (that is, any character in Unicode character category [Nd]). | 86% |
| | |  | f3 | In the default mode, this matches any character except a newline. | 57% |
| 7 | Si tu veux chercher un vrai point ou un signe littéral, place un antislash devant : ou . | `python-doc-re` | f3 | In the default mode, this matches any character except a newline. | 11% |
| | |  | f21 | Either escapes special characters (permitting you to match characters like '*', '?', and so forth), or signals a special sequence | 11% |
| 8 | Si tu écris , le motif exige exactement quatre répétitions. | `python-doc-re` | f11 | Specifies that exactly m copies of the previous RE should be matched; fewer matches cause the entire RE not to match. | 50% |
| | |  | f14 | If the whole string matches the regular expression pattern, return a corresponding Match. Return None if the string does not match the pattern | 33% |
| 9 | Ces quantificateurs sont gloutons par défaut : ils essaient de prendre le maximum de caractères possible. | `python-doc-re` | f3 | In the default mode, this matches any character except a newline. | 12% |
| | |  | f4 | By default, '^' matches only at the beginning of the string, and '$' only at the end of the string and immediately before the newline (if any) at the end of the string. | 12% |
| 10 | De son côté, la force à la fin, ou juste avant un saut de ligne final. | `python-doc-re` | f4 | By default, '^' matches only at the beginning of the string, and '$' only at the end of the string and immediately before the newline (if any) at the end of the string. | 75% |
| | |  | f3 | In the default mode, this matches any character except a newline. | 25% |
| 11 | - parcourt toute la chaîne de gauche à droite et s'arrête à la première correspondance. | `python-doc-re` | f12 | Scan through string looking for the first location where the regular expression pattern produces a match, and return a corresponding Match. Return None if no position in the string matches the pattern | 50% |
| | |  | f16 | If there are no groups, return a list of strings matching the whole pattern. If there is exactly one group, return a list of strings matching that group. If multiple groups are present, return a list of tuples of string… | 25% |
| 12 | - vérifie uniquement le tout début de la chaîne. | `python-howto-regex` | f13 | prefixmatch() aka match() only checks if the RE matches at the beginning of the string while search() scans forward through the string for a match. | 60% |
| | |  | f20 | Strings have several methods for performing operations with fixed strings and they’re usually much faster, because the implementation is a single small C loop | 0% |
| 13 | Garde pour rester compatible avec Python 3.11 à 3.14. | `python-doc-re` | f1 | The solution is to use Python’s raw string notation for regular expression patterns; backslashes are not handled in any special way in a string literal prefixed with 'r'. | 25% |
| | |  | f2 | Also, please note that any invalid escape sequences in Python’s usage of the backslash in string literals now generate a SyntaxWarning and in the future this will become a SyntaxError. This behaviour will happen even if… | 25% |
| 14 | - exige que la chaîne entière corresponde au motif, du premier au dernier caractère. | `python-doc-re` | f14 | If the whole string matches the regular expression pattern, return a corresponding Match. Return None if the string does not match the pattern | 62% |
| | |  | f12 | Scan through string looking for the first location where the regular expression pattern produces a match, and return a corresponding Match. Return None if no position in the string matches the pattern | 25% |
| 15 | En revanche, est évalué à dans une condition . | `python-doc-re` | f1 | The solution is to use Python’s raw string notation for regular expression patterns; backslashes are not handled in any special way in a string literal prefixed with 'r'. | 0% |
| | |  | f2 | Also, please note that any invalid escape sequences in Python’s usage of the backslash in string literals now generate a SyntaxWarning and in the future this will become a SyntaxError. This behaviour will happen even if… | 0% |
| 16 | Avec , la chaîne entière doit correspondre, donc le final est refusé. | `python-doc-re` | f4 | By default, '^' matches only at the beginning of the string, and '$' only at the end of the string and immediately before the newline (if any) at the end of the string. | 29% |
| | |  | f14 | If the whole string matches the regular expression pattern, return a corresponding Match. Return None if the string does not match the pattern | 29% |
| 17 | Ensuite, renvoie le texte du premier groupe, celui du deuxième, et ainsi de suite. | `python-doc-re` | f16 | If there are no groups, return a list of strings matching the whole pattern. If there is exactly one group, return a list of strings matching that group. If multiple groups are present, return a list of tuples of string… | 22% |
| | |  | f12 | Scan through string looking for the first location where the regular expression pattern produces a match, and return a corresponding Match. Return None if no position in the string matches the pattern | 11% |
| 18 | Avec plusieurs groupes, elle renvoie une liste de tuples. | `python-doc-re` | f16 | If there are no groups, return a list of strings matching the whole pattern. If there is exactly one group, return a list of strings matching that group. If multiple groups are present, return a list of tuples of string… | 100% |
| | |  | f18 | If a groupN argument is zero, the corresponding return value is the entire matching string; if it is a positive integer, it is the string matching the corresponding parenthesized group. | 40% |
| 19 | Si le motif n'apparaît pas, renvoie la chaîne d'origine sans erreur. | `python-doc-re` | f12 | Scan through string looking for the first location where the regular expression pattern produces a match, and return a corresponding Match. Return None if no position in the string matches the pattern | 50% |
| | |  | f14 | If the whole string matches the regular expression pattern, return a corresponding Match. Return None if the string does not match the pattern | 50% |
| 20 | Tu obtiens un objet compilé une seule fois, plus efficace à réutiliser. | `python-doc-re` | f19 | using re.compile() and saving the resulting regular expression object for reuse is more efficient when the expression will be used several times in a single program. | 43% |
| | |  | f8 | Causes the resulting RE to match 0 or more repetitions of the preceding RE, as many repetitions as are possible. | 14% |
| 21 | Ces méthodes natives sont plus simples et plus rapides sur du texte fixe. | `python-howto-regex` | f20 | Strings have several methods for performing operations with fixed strings and they’re usually much faster, because the implementation is a single small C loop | 100% |
| | |  | f13 | prefixmatch() aka match() only checks if the RE matches at the beginning of the string while search() scans forward through the string for a match. | 0% |
| 22 | **Cause :** en Python, vérifie uniquement le tout début de la chaîne. | `python-howto-regex` | f13 | prefixmatch() aka match() only checks if the RE matches at the beginning of the string while search() scans forward through the string for a match. | 57% |
| | |  | f20 | Strings have several methods for performing operations with fixed strings and they’re usually much faster, because the implementation is a single small C loop | 0% |
| 23 | **Correction :** utilise pour chercher n'importe où dans le texte, ou pour valider toute la chaîne. | `python-doc-re` | f12 | Scan through string looking for the first location where the regular expression pattern produces a match, and return a corresponding Match. Return None if no position in the string matches the pattern | 25% |
| | |  | f18 | If a groupN argument is zero, the corresponding return value is the entire matching string; if it is a positive integer, it is the string matching the corresponding parenthesized group. | 25% |
| 24 | **Cause :** quand le motif ne correspond pas, , et renvoient . | `python-doc-re` | f12 | Scan through string looking for the first location where the regular expression pattern produces a match, and return a corresponding Match. Return None if no position in the string matches the pattern | 40% |
| | |  | f17 | Return the string obtained by replacing the leftmost non-overlapping occurrences of pattern in string by the replacement repl. If the pattern isn’t found, string is returned unchanged. | 40% |

## Termes en gras absents du glossaire

- regex
- motif
- métacaractère
- quantificateur
- ancres
- groupe de capture

## Sorties de commande sans date de relevé

- aucune
