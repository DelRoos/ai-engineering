# Tableau des faits — none

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | **None** est une constante intégrée de Python qui représente l'absence de valeur. | `python-constants` | f1 | An object frequently used to represent the absence of a value, as when default arguments are not passed to a function. | 43% |
| | |  | f2 | Assignments to None are illegal and raise a SyntaxError. | 14% |
| 2 | En Python, reste un véritable objet rangé en mémoire. | `python-constants` | f1 | An object frequently used to represent the absence of a value, as when default arguments are not passed to a function. | 17% |
| | |  | f2 | Assignments to None are illegal and raise a SyntaxError. | 0% |
| 3 | **NoneType** est le type spécial qui ne contient qu'une seule valeur possible : . | `python-constants` | f3 | None is the sole instance of the NoneType type. | 25% |
| | |  | f1 | An object frequently used to represent the absence of a value, as when default arguments are not passed to a function. | 12% |
| 4 | Tu ne peux pas créer un deuxième objet de ce type. | `python-stdtypes` | f4 | This object is returned by functions that don’t explicitly return a value. It supports no special operations. There is exactly one null object, named None (a built-in name). type(None)() produces the same singleton. | 40% |
| | |  | f11 | zero of any numeric type: 0, 0.0, 0j, Decimal(0), Fraction(0, 1) empty sequences and collections: '', (), [], {}, set(), range(0) | 20% |
| 5 | ### Un objet unique en mémoire : le singleton En Python, il n'existe qu'un seul et unique objet dans tout ton programme. | `python-stdtypes` | f4 | This object is returned by functions that don’t explicitly return a value. It supports no special operations. There is exactly one null object, named None (a built-in name). type(None)() produces the same singleton. | 40% |
| | |  | f6 | constants defined to be false: None and False | 10% |
| 6 | Il s'arrête aussitôt avec une . | `python-constants` | f1 | An object frequently used to represent the absence of a value, as when default arguments are not passed to a function. | 0% |
| | |  | f2 | Assignments to None are illegal and raise a SyntaxError. | 0% |
| 7 | - ( ) indique qu'il n'y a aucune valeur du tout. | `python-constants` | f1 | An object frequently used to represent the absence of a value, as when default arguments are not passed to a function. | 17% |
| | |  | f2 | Assignments to None are illegal and raise a SyntaxError. | 0% |
| 8 | Les nombres nuls ( , ) et les textes vides ( ) donnent aussi avec . | `python-stdtypes` | f11 | zero of any numeric type: 0, 0.0, 0j, Decimal(0), Fraction(0, 1) empty sequences and collections: '', (), [], {}, set(), range(0) | 33% |
| | |  | f12 | empty sequences and collections: '', (), [], {}, set(), | 17% |
| 9 | Si tu testes seulement si une variable est vraie ou fausse, tu confonds FCFA avec « pas de tarif ». | `pep-0008` | f10 | Also, beware of writing if x when you really mean if x is not None – e.g. when testing whether a variable or argument that defaults to None was set to some other value. The other value might have a type (such as a conta… | 12% |
| | |  | f8 | Comparisons to singletons like None should always be done with is or is not, never the equality operators. | 0% |
| 10 | Ensuite, Python te renvoie automatiquement quand une fonction agit sans produire de valeur calculée. | `python-stdtypes` | f4 | This object is returned by functions that don’t explicitly return a value. It supports no special operations. There is exactly one null object, named None (a built-in name). type(None)() produces the same singleton. | 10% |
| | |  | f5 | This object is returned by functions that don’t explicitly return a value. | 10% |
| 11 | D'autres fonctions qui agissent sans calculer de résultat retournent aussi , comme tu le verras bientôt avec les listes. | `python-stdtypes` | f11 | zero of any numeric type: 0, 0.0, 0j, Decimal(0), Fraction(0, 1) empty sequences and collections: '', (), [], {}, set(), range(0) | 18% |
| | |  | f5 | This object is returned by functions that don’t explicitly return a value. | 9% |
| 12 | Il demande de ne jamais utiliser ou pour cet usage (même si Python les accepte sans erreur). | `pep-0008` | f8 | Comparisons to singletons like None should always be done with is or is not, never the equality operators. | 22% |
| | |  | f9 | Use is not operator rather than not ... is. While both expressions are functionally identical, the former is more readable and preferred: | 0% |
| 13 | Comme est un singleton unique, le test est direct et très clair. | `python-stdtypes` | f6 | constants defined to be false: None and False | 29% |
| | |  | f11 | zero of any numeric type: 0, 0.0, 0j, Decimal(0), Fraction(0, 1) empty sequences and collections: '', (), [], {}, set(), range(0) | 29% |
| 14 | Même avec un objet complexe plus tard, fonctionnera toujours sans lever d'exception. | `python-stdtypes` | f4 | This object is returned by functions that don’t explicitly return a value. It supports no special operations. There is exactly one null object, named None (a built-in name). type(None)() produces the same singleton. | 12% |
| | |  | f7 | The behavior of the is and is not operators cannot be customized; also they can be applied to any two objects and never raise an exception. | 12% |
| 15 | PEP 8 recommande clairement , qu'il juge plus lisible. | `pep-0008` | f9 | Use is not operator rather than not ... is. While both expressions are functionally identical, the former is more readable and preferred: | 50% |
| | |  | f8 | Comparisons to singletons like None should always be done with is or is not, never the equality operators. | 17% |
| 16 | Il ne prend en charge aucune opération mathématique ou textuelle. | `python-stdtypes` | f4 | This object is returned by functions that don’t explicitly return a value. It supports no special operations. There is exactly one null object, named None (a built-in name). type(None)() produces the same singleton. | 67% |
| | |  | f5 | This object is returned by functions that don’t explicitly return a value. | 0% |
| 17 | On ne peut pas utiliser comme nom de variable. | `python-constants` | f1 | An object frequently used to represent the absence of a value, as when default arguments are not passed to a function. | 0% |
| | |  | f2 | Assignments to None are illegal and raise a SyntaxError. | 0% |

## Termes en gras absents du glossaire

- identité

## Sorties de commande sans date de relevé

- aucune
