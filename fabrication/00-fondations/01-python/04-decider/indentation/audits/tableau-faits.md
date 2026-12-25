# Tableau des faits — indentation

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Dans la documentation officielle, ce groupe d'instructions s'appelle aussi une *suite*. | `python-compound` | f3 | Each clause header begins with a uniquely identifying keyword and ends with a colon. A suite is a group of statements controlled by a clause. | 29% |
| 2 | Il se termine toujours par deux-points ( ). | `python-compound` | f3 | Each clause header begins with a uniquely identifying keyword and ends with a colon. A suite is a group of statements controlled by a clause. | 75% |
| 3 | C'est le rôle de l'**indentation** (*indentation*), les espaces placés au début d'une ligne. | `python-lexical` | f1 | Leading whitespace (spaces and tabs) at the beginning of a logical line is used to compute the indentation level of the line, which in turn is used to determine the grouping of statements. | 62% |
| | |  | f2 | At the beginning of each logical line, the line’s indentation level is compared to the top of the stack. If it is equal, nothing happens. If it is larger, it is pushed on the stack, and one INDENT token is generated. If… | 38% |
| 4 | Ce niveau détermine quelles instructions sont regroupées dans le même bloc. | `python-lexical` | f1 | Leading whitespace (spaces and tabs) at the beginning of a logical line is used to compute the indentation level of the line, which in turn is used to determine the grouping of statements. | 43% |
| | |  | f2 | At the beginning of each logical line, the line’s indentation level is compared to the top of the stack. If it is equal, nothing happens. If it is larger, it is pushed on the stack, and one INDENT token is generated. If… | 14% |
| 5 | Python ferme alors tous les blocs supérieurs ( ) pour revenir à ce niveau. | `python-lexical` | f2 | At the beginning of each logical line, the line’s indentation level is compared to the top of the stack. If it is equal, nothing happens. If it is larger, it is pushed on the stack, and one INDENT token is generated. If… | 25% |
| | |  | f1 | Leading whitespace (spaces and tabs) at the beginning of a logical line is used to compute the indentation level of the line, which in turn is used to determine the grouping of statements. | 12% |
| 6 | Ce guide recommande d'utiliser exactement **4 espaces** par niveau d'indentation. | `pep-8` | f4 | Use 4 spaces per indentation level. | 71% |
| | |  | f5 | Spaces are the preferred indentation method. | 29% |
| 7 | PEP 8 précise aussi que les espaces sont préférés aux tabulations. | `pep-8` | f4 | Use 4 spaces per indentation level. | 33% |
| | |  | f5 | Spaces are the preferred indentation method. | 33% |
| 8 | Python remplace une tabulation par un à huit espaces jusqu'au multiple de huit suivant. | `python-lexical` | f9 | Tabs are replaced (from left to right) by one to eight spaces such that the total number of characters up to and including the replacement is a multiple of eight (this is intended to be the same rule as used by Unix). | 62% |
| | |  | f6 | Indentation is rejected as inconsistent if a source file mixes tabs and spaces in a way that makes the meaning dependent on the worth of a tab in spaces; a TabError is raised in that case. | 25% |
| 9 | Il lève aussitôt une ** ** (en français : erreur de tabulation). | `python-lexical` | f6 | Indentation is rejected as inconsistent if a source file mixes tabs and spaces in a way that makes the meaning dependent on the worth of a tab in spaces; a TabError is raised in that case. | 20% |
| | |  | f1 | Leading whitespace (spaces and tabs) at the beginning of a logical line is used to compute the indentation level of the line, which in turn is used to determine the grouping of statements. | 0% |
| 10 | Avant d'exécuter le script, il arrête la lecture avec une ** ** (en français : erreur d'indentation). | `python-exceptions` | f7 | Base class for syntax errors related to incorrect indentation. This is a subclass of SyntaxError. | 0% |
| | |  | f8 | Raised when indentation contains an inconsistent use of tabs and spaces. This is a subclass of IndentationError. | 0% |
| 11 | C'est une variante de : rien ne s'exécute tant que l'erreur reste présente. | `python-exceptions` | f7 | Base class for syntax errors related to incorrect indentation. This is a subclass of SyntaxError. | 12% |
| | |  | f8 | Raised when indentation contains an inconsistent use of tabs and spaces. This is a subclass of IndentationError. | 12% |
| 12 | Cette erreur est une forme particulière d' . | `python-exceptions` | f7 | Base class for syntax errors related to incorrect indentation. This is a subclass of SyntaxError. | 0% |
| | |  | f8 | Raised when indentation contains an inconsistent use of tabs and spaces. This is a subclass of IndentationError. | 0% |
| 13 | - **Symptôme** : Python affiche (ou ), ou bien . | `python-exceptions` | f7 | Base class for syntax errors related to incorrect indentation. This is a subclass of SyntaxError. | 0% |
| | |  | f8 | Raised when indentation contains an inconsistent use of tabs and spaces. This is a subclass of IndentationError. | 0% |
| 14 | - **Cause** : Une ligne revient à un décalage qui ne correspond à aucun bloc ouvert. | `python-lexical` | f1 | Leading whitespace (spaces and tabs) at the beginning of a logical line is used to compute the indentation level of the line, which in turn is used to determine the grouping of statements. | 12% |
| | |  | f2 | At the beginning of each logical line, the line’s indentation level is compared to the top of the stack. If it is equal, nothing happens. If it is larger, it is pushed on the stack, and one INDENT token is generated. If… | 12% |
| 15 | Cela arrive aussi en mélangeant espaces et tabulations. | `python-exceptions` | f8 | Raised when indentation contains an inconsistent use of tabs and spaces. This is a subclass of IndentationError. | 33% |
| | |  | f7 | Base class for syntax errors related to incorrect indentation. This is a subclass of SyntaxError. | 0% |

## Termes en gras absents du glossaire

- bloc de code
- indentation
- `TabError`
- `IndentationError`
- Symptôme
- Cause
- Correction

## Sorties de commande sans date de relevé

- aucune
