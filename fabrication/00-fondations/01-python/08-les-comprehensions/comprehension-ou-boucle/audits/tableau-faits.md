# Tableau des faits — comprehension-ou-boucle

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le guide PEP 8 rappelle un principe clé : un code est lu bien plus souvent qu'il n'est écrit. | `pep-0008` | f1 | One of Guido’s key insights is that code is read much more often than it is written. | 55% |
| | |  | f2 | As PEP 20 says, “Readability counts”. | 18% |
| 2 | PEP 8 cite aussi le Zen de Python (PEP 20) : « La lisibilité compte ». | `pep-0008` | f2 | As PEP 20 says, “Readability counts”. | 57% |
| | |  | f1 | One of Guido’s key insights is that code is read much more often than it is written. | 43% |
| 3 | Une compréhension offre une syntaxe plus concise qu'une boucle classique. | `pep-0274` | f11 | As with list comprehensions, an explicit for loop can always be used (and in fact was the only way to do it in earlier versions of Python). But as with list comprehensions, dict comprehensions can provide a more syntact… | 29% |
| 4 | Mais une boucle explicite reste toujours possible en Python. | `pep-0274` | f11 | As with list comprehensions, an explicit for loop can always be used (and in fact was the only way to do it in earlier versions of Python). But as with list comprehensions, dict comprehensions can provide a more syntact… | 71% |
| 5 | PEP 8 précise même qu'il faut écarter une règle de style si elle nuit à la lisibilité. | `pep-0008` | f1 | One of Guido’s key insights is that code is read much more often than it is written. | 30% |
| | |  | f6 | When applying the guideline would make the code less readable, even for someone who is used to reading code that follows this PEP. | 30% |
| 6 | ### Quand choisir une compréhension Une compréhension brille quand tu construis une nouvelle collection en transformant ou en filtrant un itérable. | `python-tutorial-datastructures` | f7 | Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to create a subsequence of those elements that satisfy a certain c… | 30% |
| | |  | f8 | which is more concise and readable. | 10% |
| 7 | C'est son usage naturel dans le tutoriel officiel de Python. | `python-tutorial-datastructures` | f10 | In the real world, you should prefer built-in functions to complex flow statements. | 33% |
| | |  | f7 | Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to create a subsequence of those elements that satisfy a certain c… | 0% |
| 8 | Pour une transformation simple, comme calculer des carrés, elle reste plus concise et plus lisible que . | `python-tutorial-datastructures` | f8 | which is more concise and readable. | 75% |
| | |  | f7 | Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to create a subsequence of those elements that satisfy a certain c… | 0% |
| 9 | Dans une boucle classique, la variable de boucle continue d'exister après la boucle. | `python-tutorial-datastructures` | f9 | Note that this creates (or overwrites) a variable named x that still exists after the loop completes. | 100% |
| | |  | f7 | Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to create a subsequence of those elements that satisfy a certain c… | 0% |
| 10 | Elle peut même écraser une variable du même nom déjà présente dans ton script. | `python-tutorial-datastructures` | f9 | Note that this creates (or overwrites) a variable named x that still exists after the loop completes. | 12% |
| | |  | f7 | Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to create a subsequence of those elements that satisfy a certain c… | 0% |
| 11 | À l'inverse, dans une compréhension, la variable de boucle reste isolée à l'intérieur. | `python-reference-expressions` | f12 | Aside from the iterable expression in the leftmost for clause, the comprehension is executed in a separate implicitly nested scope. This ensures that names assigned to in the target list don’t “leak” into the enclosing … | 57% |
| 12 | En pratique, choisis une compréhension quand trois conditions sont réunies : - tu crées une nouvelle liste, un nouveau dictionnaire ou un nouvel ensemble ; - tu as une seule clause et au plus une clause simple ; - toute… | `pep-0008` | f3 | Limit all lines to a maximum of 79 characters. | 4% |
| | |  | f1 | One of Guido’s key insights is that code is read much more often than it is written. | 0% |
| 13 | PEP 8 recommande de limiter les lignes à 79 caractères au maximum. | `pep-0008` | f3 | Limit all lines to a maximum of 79 characters. | 100% |
| | |  | f1 | One of Guido’s key insights is that code is read much more often than it is written. | 17% |
| 14 | Un retour à la ligne automatique dans un éditeur casse la structure visuelle du code. | `pep-0008` | f4 | The default wrapping in most tools disrupts the visual structure of the code, making it more difficult to understand. | 88% |
| | |  | f3 | Limit all lines to a maximum of 79 characters. | 25% |
| 15 | Si ta compréhension est simple mais longue, coupe-la sur plusieurs lignes dans les crochets ou les accolades. | `pep-0008` | f5 | The preferred way of wrapping long lines is by using Python’s implied line continuation inside parentheses, brackets and braces. | 33% |
| | |  | f3 | Limit all lines to a maximum of 79 characters. | 11% |
| 16 | Un arrêt anticipé ou un saut de tour : les instructions et appartiennent aux boucles et . | `python-tutorial-controlflow` | f13 | The break statement breaks out of the innermost enclosing for or while loop: | 43% |
| 17 | Le tutoriel officiel conseille de préférer les fonctions intégrées aux structures complexes dans le code réel. | `python-tutorial-datastructures` | f10 | In the real world, you should prefer built-in functions to complex flow statements. | 80% |
| | |  | f7 | Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to create a subsequence of those elements that satisfy a certain c… | 0% |
| 18 | La seconde version utilise la continuation implicite entre crochets recommandée par PEP 8. | `pep-0008` | f5 | The preferred way of wrapping long lines is by using Python’s implied line continuation inside parentheses, brackets and braces. | 44% |
| | |  | f1 | One of Guido’s key insights is that code is read much more often than it is written. | 11% |
| 19 | **Cause** : Tu privilégies la compacité à tout prix au lieu de privilégier la lisibilité recommandée par PEP 8. | `pep-0008` | f1 | One of Guido’s key insights is that code is read much more often than it is written. | 20% |
| | |  | f2 | As PEP 20 says, “Readability counts”. | 20% |
| 20 | #### À retenir - En Python, la lisibilité passe toujours avant la concision (PEP 8 et PEP 20). | `pep-0008` | f1 | One of Guido’s key insights is that code is read much more often than it is written. | 25% |
| | |  | f2 | As PEP 20 says, “Readability counts”. | 25% |
| 21 | - Choisis une compréhension pour une transformation ou un filtre simple sous 79 caractères, ou aéré dans les crochets. | `pep-0008` | f3 | Limit all lines to a maximum of 79 characters. | 11% |
| | |  | f5 | The preferred way of wrapping long lines is by using Python’s implied line continuation inside parentheses, brackets and braces. | 11% |
| 22 | - Choisis une compréhension pour une transformation ou un filtre simple sous 79 caractères, ou aéré dans les crochets. | `python-tutorial-datastructures` | f8 | which is more concise and readable. | 33% |
| | |  | f9 | Note that this creates (or overwrites) a variable named x that still exists after the loop completes. | 11% |
| 23 | - Choisis une boucle dès qu'il y a un effet de bord ( ), , ou une imbrication complexe. | `python-tutorial-controlflow` | f13 | The break statement breaks out of the innermost enclosing for or while loop: | 12% |
| 24 | - Préfère les fonctions intégrées ( , , ) dès qu'elles répondent directement à ton besoin. | `python-tutorial-datastructures` | f10 | In the real world, you should prefer built-in functions to complex flow statements. | 25% |
| | |  | f7 | Common applications are to make new lists where each element is the result of some operations applied to each member of another sequence or iterable, or to create a subsequence of those elements that satisfy a certain c… | 0% |

## Termes en gras absents du glossaire

- lisibilité
- instruction
- effet de bord

## Sorties de commande sans date de relevé

- aucune
