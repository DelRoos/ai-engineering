# Tableau des faits — dataclasses

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python propose un outil dans sa bibliothèque standard pour éviter cette corvée : le module . | `python-doc-dataclasses` | f1 | This module provides a decorator and functions for automatically adding generated special methods such as __init__() and __repr__() to user-defined classes. | 25% |
| | |  | f8 | Python stores default member variable values in class attributes. | 12% |
| 2 | Elle génère automatiquement les méthodes spéciales courantes à partir de ses attributs typés. | `python-doc-dataclasses` | f1 | This module provides a decorator and functions for automatically adding generated special methods such as __init__() and __repr__() to user-defined classes. | 38% |
| | |  | f4 | If the class already defines __init__(), this parameter is ignored. | 25% |
| 3 | Le décorateur inspecte ta classe pour repérer chaque **champ** (*field*). | `python-doc-dataclasses` | f2 | The @dataclass decorator examines the class to find fields. A field is defined as a class variable that has a type annotation. | 57% |
| | |  | f5 | The generated repr string will have the class name and the name and repr of each field, in the order they are defined in the class. | 57% |
| 4 | À partir de ces champs, génère trois méthodes dans l'ordre où tu écris les champs : - reçoit un paramètre par champ et affecte chaque valeur sur ; - renvoie une chaîne claire avec le nom de la classe et la valeur de cha… | `python-doc-dataclasses` | f5 | The generated repr string will have the class name and the name and repr of each field, in the order they are defined in the class. | 29% |
| | |  | f6 | This method compares the class by comparing each field in order. Both instances in the comparison must be of the identical type. | 29% |
| 5 | De plus, si tu écris toi-même , ou , garde ta version et ne la remplace pas. | `python-doc-dataclasses` | f6 | This method compares the class by comparing each field in order. Both instances in the comparison must be of the identical type. | 17% |
| | |  | f8 | Python stores default member variable values in class attributes. | 17% |
| 6 | Tu peux donc lui ajouter tes propres méthodes de calcul ou d'affichage, exactement comme dans une classe classique. | `python-doc-dataclasses` | f1 | This module provides a decorator and functions for automatically adding generated special methods such as __init__() and __repr__() to user-defined classes. | 25% |
| | |  | f2 | The @dataclass decorator examines the class to find fields. A field is defined as a class variable that has a type annotation. | 17% |
| 7 | Une dataclass offre plus de souplesse : ses champs sont modifiables par défaut, mais tu peux la figer au besoin. | `python-doc-dataclasses` | f2 | The @dataclass decorator examines the class to find fields. A field is defined as a class variable that has a type annotation. | 20% |
| | |  | f4 | If the class already defines __init__(), this parameter is ignored. | 20% |
| 8 | Les champs sans valeur par défaut doivent toujours précéder ceux qui en ont une. | `python-doc-dataclasses` | f7 | TypeError will be raised if a field without a default value follows a field with a default value. | 29% |
| | |  | f8 | Python stores default member variable values in class attributes. | 29% |
| 9 | Si un champ obligatoire suit un champ avec valeur par défaut, Python lève une . | `python-doc-dataclasses` | f7 | TypeError will be raised if a field without a default value follows a field with a default value. | 57% |
| | |  | f9 | Instead, the @dataclass decorator will raise a ValueError if it detects an unhashable default parameter. The assumption is that if a value is unhashable, it is mutable. | 57% |
| 10 | S'il écrit , Python stocke cette liste vide dans la classe. | `python-doc-dataclasses` | f8 | Python stores default member variable values in class attributes. | 43% |
| | |  | f9 | Instead, the @dataclass decorator will raise a ValueError if it detects an unhashable default parameter. The assumption is that if a value is unhashable, it is mutable. | 29% |
| 11 | Il lève aussitôt une dès que tu écris ou . | `python-doc-dataclasses` | f9 | Instead, the @dataclass decorator will raise a ValueError if it detects an unhashable default parameter. The assumption is that if a value is unhashable, it is mutable. | 25% |
| | |  | f14 | Converts the dataclass obj to a dict (by using the factory function dict_factory). Each dataclass is converted to a dict of its fields, as name: value pairs. dataclasses, dicts, frozendicts, lists, and tuples are recurs… | 25% |
| 12 | Pour résoudre ce problème, importe la fonction depuis et passe-lui l'argument . | `python-doc-dataclasses` | f9 | Instead, the @dataclass decorator will raise a ValueError if it detects an unhashable default parameter. The assumption is that if a value is unhashable, it is mutable. | 12% |
| | |  | f10 | default_factory: If provided, it must be a zero-argument callable that will be called when a default value is needed for this field. | 12% |
| 13 | Il est interdit de passer à la fois et dans le même appel à . | `python-doc-dataclasses` | f11 | It is an error to specify both default and default_factory. | 60% |
| | |  | f6 | This method compares the class by comparing each field in order. Both instances in the comparison must be of the identical type. | 20% |
| 14 | La fonction du module convertit une instance de dataclass en dictionnaire. | `python-doc-dataclasses` | f14 | Converts the dataclass obj to a dict (by using the factory function dict_factory). Each dataclass is converted to a dict of its fields, as name: value pairs. dataclasses, dicts, frozendicts, lists, and tuples are recurs… | 83% |
| | |  | f1 | This module provides a decorator and functions for automatically adding generated special methods such as __init__() and __repr__() to user-defined classes. | 17% |
| 15 | Mieux encore : agit de façon récursive. | `python-doc-dataclasses` | f14 | Converts the dataclass obj to a dict (by using the factory function dict_factory). Each dataclass is converted to a dict of its fields, as name: value pairs. dataclasses, dicts, frozendicts, lists, and tuples are recurs… | 40% |
| | |  | f1 | This module provides a decorator and functions for automatically adding generated special methods such as __init__() and __repr__() to user-defined classes. | 0% |
| 16 | En passant à , tu émules une classe immuable en lecture seule. | `python-doc-dataclasses` | f2 | The @dataclass decorator examines the class to find fields. A field is defined as a class variable that has a type annotation. | 17% |
| | |  | f3 | The order of the fields in all of the generated methods is the order in which they appear in the class definition. | 17% |
| 17 | Concrètement, ajoute les méthodes et à ta classe. | `python-doc-dataclasses` | f3 | The order of the fields in all of the generated methods is the order in which they appear in the class definition. | 50% |
| | |  | f4 | If the class already defines __init__(), this parameter is ignored. | 50% |
| 18 | L'option empêche de réaffecter un champ comme . | `python-doc-dataclasses` | f2 | The @dataclass decorator examines the class to find fields. A field is defined as a class variable that has a type annotation. | 40% |
| | |  | f1 | This module provides a decorator and functions for automatically adding generated special methods such as __init__() and __repr__() to user-defined classes. | 20% |
| 19 | Si tu écris directement une liste ou un dictionnaire comme valeur par défaut, refuse de créer la classe : **Cause** : une valeur par défaut écrite avec serait partagée entre toutes les instances de . | `python-doc-dataclasses` | f8 | Python stores default member variable values in class attributes. | 41% |
| | |  | f9 | Instead, the @dataclass decorator will raise a ValueError if it detects an unhashable default parameter. The assumption is that if a value is unhashable, it is mutable. | 18% |
| 20 | **Correction** : utilise pour créer une nouvelle liste à chaque instance : Si tu places un champ obligatoire après un champ avec valeur par défaut, Python lève une : **Cause** : dans le généré, un paramètre obligatoire … | `python-doc-dataclasses` | f9 | Instead, the @dataclass decorator will raise a ValueError if it detects an unhashable default parameter. The assumption is that if a value is unhashable, it is mutable. | 20% |
| | |  | f10 | default_factory: If provided, it must be a zero-argument callable that will be called when a default value is needed for this field. | 20% |

## Termes en gras absents du glossaire

- dataclass
- champ
- FrozenInstanceError

## Sorties de commande sans date de relevé

- aucune
