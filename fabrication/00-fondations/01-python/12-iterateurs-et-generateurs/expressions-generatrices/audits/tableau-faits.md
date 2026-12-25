# Tableau des faits — expressions-generatrices

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Ensuite seulement, additionne ces nombres et jette la liste. | `pep-0289` | f1 | However, many of the use cases do not need to have a full list created in memory. Instead, they only need to iterate over the elements one at a time. | 33% |
| | |  | f2 | Memory is conserved by using a generator expression instead: | 17% |
| 2 | ### Passer des crochets aux parenthèses Une expression génératrice reprend presque mot pour mot l'écriture d'une compréhension de liste. | `python-doc-classes-fr` | f5 | Des générateurs simples peuvent être codés très rapidement avec des expressions utilisant la même syntaxe que les compréhensions de listes, mais en utilisant des parenthèses à la place des crochets. | 17% |
| 3 | Tu remplaces simplement les crochets par des parenthèses . | `python-doc-classes-fr` | f5 | Des générateurs simples peuvent être codés très rapidement avec des expressions utilisant la même syntaxe que les compréhensions de listes, mais en utilisant des parenthèses à la place des crochets. | 50% |
| 4 | Elle contient une expression de calcul, suivie d'une clause et d'une clause facultative. | `python-glossary` | f13 | It looks like a normal expression followed by a for clause defining a loop variable, range, and an optional if clause. | 86% |
| | |  | f12 | An iterator that has produced all of its values is said to be exhausted. Further attempts to get the next value (for example, calls to next()) raise StopIteration (or StopAsyncIteration in the case of an asynchronous it… | 0% |
| 5 | Cet objet fournit ses valeurs une par une à la demande. | `python-ref-expressions` | f8 | At runtime, a generator expression evaluates to a generator iterator which yields the same values as the corresponding list comprehension: | 40% |
| | |  | f9 | The enclosing parentheses can be omitted in calls when the generator expression is the only positional argument and there are no keyword arguments. | 0% |
| 6 | Python attend qu'on lui demande la valeur suivante pour la calculer. | `python-ref-expressions` | f11 | All other expressions are evaluated lazily, in the same fashion as normal generators (that is, when the iterator is asked to yield a value): | 12% |
| | |  | f8 | At runtime, a generator expression evaluates to a generator iterator which yields the same values as the corresponding list comprehension: | 0% |
| 7 | Une expression génératrice, elle, s'arrête définitivement dès que toutes les données de départ ont été lues. | `python-glossary` | f13 | It looks like a normal expression followed by a for clause defining a loop variable, range, and an optional if clause. | 20% |
| | |  | f12 | An iterator that has produced all of its values is said to be exhausted. Further attempts to get the next value (for example, calls to next()) raise StopIteration (or StopAsyncIteration in the case of an asynchronous it… | 10% |
| 8 | Il évalue immédiatement l'itérable de la première clause , celle qui est la plus à gauche. | `python-ref-expressions` | f10 | The iterable expression in the leftmost for clause is evaluated immediately, so that an error raised by this expression will be emitted at the point where the generator expression is defined, rather than at the point wh… | 57% |
| | |  | f8 | At runtime, a generator expression evaluates to a generator iterator which yields the same values as the corresponding list comprehension: | 0% |
| 9 | Il le fait aussi si elle n'est pas parcourable. | `python-ref-expressions` | f8 | At runtime, a generator expression evaluates to a generator iterator which yields the same values as the corresponding list comprehension: | 0% |
| | |  | f9 | The enclosing parentheses can be omitted in calls when the generator expression is the only positional argument and there are no keyword arguments. | 0% |
| 10 | Tout le reste attend le moment de la lecture. | `python-ref-expressions` | f10 | The iterable expression in the leftmost for clause is evaluated immediately, so that an error raised by this expression will be emitted at the point where the generator expression is defined, rather than at the point wh… | 20% |
| | |  | f8 | At runtime, a generator expression evaluates to a generator iterator which yields the same values as the corresponding list comprehension: | 0% |
| 11 | Le calcul de chaque élément et les filtres ne s'exécutent que lorsque le programme réclame une valeur. | `python-ref-expressions` | f11 | All other expressions are evaluated lazily, in the same fashion as normal generators (that is, when the iterator is asked to yield a value): | 11% |
| | |  | f8 | At runtime, a generator expression evaluates to a generator iterator which yields the same values as the corresponding list comprehension: | 0% |
| 12 | Ainsi, une erreur sur la source de données apparaît dès la création, pas plus tard. | `python-ref-expressions` | f8 | At runtime, a generator expression evaluates to a generator iterator which yields the same values as the corresponding list comprehension: | 0% |
| | |  | f9 | The enclosing parentheses can be omitted in calls when the generator expression is the only positional argument and there are no keyword arguments. | 0% |
| 13 | En revanche, tu ne peux pas utiliser le mot-clé à l'intérieur d'une expression génératrice. | `python-ref-expressions` | f14 | To avoid interfering with the expected operation of the generator expression itself, yield and yield from expressions are prohibited inside the implicitly nested scope. | 44% |
| | |  | f9 | The enclosing parentheses can be omitted in calls when the generator expression is the only positional argument and there are no keyword arguments. | 33% |
| 14 | Elle sert uniquement à produire une suite de valeurs de façon simple et compacte. | `python-doc-classes-en` | f6 | These expressions are designed for situations where the generator is used right away by an enclosing function. | 0% |
| | |  | f7 | Generator expressions are more compact but less versatile than full generator definitions and tend to be more memory friendly than equivalent list comprehensions. | 0% |
| 15 | Le processeur garde ses petites mémoires rapides libres au lieu de les remplir avec une grande liste. | `pep-0289` | f1 | However, many of the use cases do not need to have a full list created in memory. Instead, they only need to iterate over the elements one at a time. | 10% |
| | |  | f2 | Memory is conserved by using a generator expression instead: | 10% |
| 16 | ### Omettre les parenthèses dans un appel de fonction Les expressions génératrices servent surtout quand une fonction consomme aussitôt leurs valeurs. | `python-doc-classes-en` | f6 | These expressions are designed for situations where the generator is used right away by an enclosing function. | 23% |
| | |  | f7 | Generator expressions are more compact but less versatile than full generator definitions and tend to be more memory friendly than equivalent list comprehensions. | 15% |
| 17 | C'est le cas des fonctions de réduction comme , ou . | `pep-0289` | f3 | Generator expressions are especially useful with functions like sum(), min(), and max() that reduce an iterable input to a single value: | 60% |
| | |  | f1 | However, many of the use cases do not need to have a full list created in memory. Instead, they only need to iterate over the elements one at a time. | 0% |
| 18 | Tu peux aussi les passer à ou pour construire une collection. | `python-doc-classes-en` | f6 | These expressions are designed for situations where the generator is used right away by an enclosing function. | 0% |
| | |  | f7 | Generator expressions are more compact but less versatile than full generator definitions and tend to be more memory friendly than equivalent list comprehensions. | 0% |
| 19 | L'expression doit être le seul argument positionnel d'une fonction, sans aucun argument nommé. | `python-ref-expressions` | f9 | The enclosing parentheses can be omitted in calls when the generator expression is the only positional argument and there are no keyword arguments. | 60% |
| | |  | f11 | All other expressions are evaluated lazily, in the same fashion as normal generators (that is, when the iterator is asked to yield a value): | 10% |
| 20 | Les parenthèses de l'appel de fonction suffisent alors à encadrer l'expression. | `python-ref-expressions` | f9 | The enclosing parentheses can be omitted in calls when the generator expression is the only positional argument and there are no keyword arguments. | 14% |
| | |  | f8 | At runtime, a generator expression evaluates to a generator iterator which yields the same values as the corresponding list comprehension: | 0% |
| 21 | Si tu ajoutes un autre argument ou un argument nommé comme , remets les parenthèses autour de l'expression. | `python-ref-expressions` | f9 | The enclosing parentheses can be omitted in calls when the generator expression is the only positional argument and there are no keyword arguments. | 33% |
| | |  | f8 | At runtime, a generator expression evaluates to a generator iterator which yields the same values as the corresponding list comprehension: | 0% |
| 22 | **Correction :** Entoure l'expression génératrice de parenthèses pour la séparer des autres arguments. | `python-ref-expressions` | f9 | The enclosing parentheses can be omitted in calls when the generator expression is the only positional argument and there are no keyword arguments. | 38% |
| | |  | f11 | All other expressions are evaluated lazily, in the same fashion as normal generators (that is, when the iterator is asked to yield a value): | 25% |
| 23 | ### Attention à la consommation unique Une expression génératrice produit un itérateur générateur. | `python-ref-expressions` | f8 | At runtime, a generator expression evaluates to a generator iterator which yields the same values as the corresponding list comprehension: | 62% |
| | |  | f9 | The enclosing parentheses can be omitted in calls when the generator expression is the only positional argument and there are no keyword arguments. | 25% |
| 24 | Une fois qu'elle a donné son dernier élément, elle est **épuisée** (*exhausted*). | `python-glossary` | f12 | An iterator that has produced all of its values is said to be exhausted. Further attempts to get the next value (for example, calls to next()) raise StopIteration (or StopAsyncIteration in the case of an asynchronous it… | 29% |
| | |  | f13 | It looks like a normal expression followed by a for clause defining a loop variable, range, and an optional if clause. | 0% |
| 25 | Si tu appelles sur un générateur épuisé, Python lève . | `python-glossary` | f12 | An iterator that has produced all of its values is said to be exhausted. Further attempts to get the next value (for example, calls to next()) raise StopIteration (or StopAsyncIteration in the case of an asynchronous it… | 20% |
| | |  | f13 | It looks like a normal expression followed by a for clause defining a loop variable, range, and an optional if clause. | 0% |
| 26 | Tu peux passer de l'une à l'autre en changeant deux caractères. | `python-doc-classes-fr` | f5 | Des générateurs simples peuvent être codés très rapidement avec des expressions utilisant la même syntaxe que les compréhensions de listes, mais en utilisant des parenthèses à la place des crochets. | 0% |
| 27 | Elles sont moins souples qu'une fonction génératrice complète avec . | `python-doc-classes-en` | f7 | Generator expressions are more compact but less versatile than full generator definitions and tend to be more memory friendly than equivalent list comprehensions. | 83% |
| | |  | f6 | These expressions are designed for situations where the generator is used right away by an enclosing function. | 17% |

## Termes en gras absents du glossaire

- épuisée

## Sorties de commande sans date de relevé

- aucune
