# Tableau des faits — namedtuple

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | C'est exactement le rôle d'un **namedtuple** (en français : n-uplet nommé). | `python-doc-collections-fr` | f14 | Les instances de n-uplets nommés n'ont pas de dictionnaires propres, elles sont donc légères et ne requièrent pas plus de mémoire que les n-uplets natifs. | 50% |
| 2 | Cette fonction du module standard fabrique un nouveau type de tuple dont chaque position porte un nom. | `python-doc-collections-en` | f1 | Named tuples assign meaning to each position in a tuple and allow for more readable, self-documenting code. They can be used wherever regular tuples are used, and they add the ability to access fields by name instead of… | 33% |
| | |  | f10 | Return a new dict which maps field names to their corresponding values: | 25% |
| 3 | Pour créer ce modèle de reçu, tu importes depuis le module . | `python-doc-collections-en` | f1 | Named tuples assign meaning to each position in a tuple and allow for more readable, self-documenting code. They can be used wherever regular tuples are used, and they add the ability to access fields by name instead of… | 0% |
| | |  | f2 | Returns a new tuple subclass named typename. The new subclass is used to create tuple-like objects that have fields accessible by attribute lookup as well as being indexable and iterable. | 0% |
| 4 | Tu appelles ensuite avec deux informations : le nom du modèle et la liste de ses champs. | `python-doc-collections-en` | f1 | Named tuples assign meaning to each position in a tuple and allow for more readable, self-documenting code. They can be used wherever regular tuples are used, and they add the ability to access fields by name instead of… | 25% |
| | |  | f8 | In addition to the methods inherited from tuples, named tuples support three additional methods and two attributes. To prevent conflicts with field names, the method and attribute names start with an underscore. | 25% |
| 5 | Sépare-les alors par des espaces ou des virgules, comme . | `python-doc-collections-en` | f3 | The field_names are a sequence of strings such as ['x', 'y']. Alternatively, field_names can be a single string with each fieldname separated by whitespace and/or commas, for example 'x y' or 'x, y'. | 60% |
| | |  | f1 | Named tuples assign meaning to each position in a tuple and allow for more readable, self-documenting code. They can be used wherever regular tuples are used, and they add the ability to access fields by name instead of… | 0% |
| 6 | Chaque valeur devient un **attribut** (*attribute*). | `python-doc-collections-en` | f2 | Returns a new tuple subclass named typename. The new subclass is used to create tuple-like objects that have fields accessible by attribute lookup as well as being indexable and iterable. | 40% |
| | |  | f10 | Return a new dict which maps field names to their corresponding values: | 40% |
| 7 | Comme tu le vois sur le schéma, un reste un vrai tuple sous le capot. | `python-doc-collections-en` | f2 | Returns a new tuple subclass named typename. The new subclass is used to create tuple-like objects that have fields accessible by attribute lookup as well as being indexable and iterable. | 25% |
| | |  | f1 | Named tuples assign meaning to each position in a tuple and allow for more readable, self-documenting code. They can be used wherever regular tuples are used, and they add the ability to access fields by name instead of… | 12% |
| 8 | Chaque instance ne crée pas de dictionnaire caché en mémoire. | `python-doc-collections-en` | f7 | Named tuple instances do not have per-instance dictionaries, so they are lightweight and require no more memory than regular tuples. | 50% |
| | |  | f9 | Class method that makes a new instance from an existing sequence or iterable. | 33% |
| 9 | Tu gardes toutes les habitudes apprises sur les tuples : l'accès par indice ( ) et le parcours avec . | `python-doc-collections-en` | f1 | Named tuples assign meaning to each position in a tuple and allow for more readable, self-documenting code. They can be used wherever regular tuples are used, and they add the ability to access fields by name instead of… | 25% |
| | |  | f7 | Named tuple instances do not have per-instance dictionaries, so they are lightweight and require no more memory than regular tuples. | 12% |
| 10 | Un nom de champ doit être un identifiant Python valide, sans chiffre au début. | `python-doc-collections-en` | f4 | Any valid Python identifier may be used for a fieldname except for names starting with an underscore. Valid identifiers consist of letters, digits, and underscores but do not start with a digit or underscore and cannot … | 67% |
| | |  | f10 | Return a new dict which maps field names to their corresponding values: | 22% |
| 11 | Il ne peut pas être un mot-clé réservé de Python comme , ou . | `python-doc-collections-en` | f4 | Any valid Python identifier may be used for a fieldname except for names starting with an underscore. Valid identifiers consist of letters, digits, and underscores but do not start with a digit or underscore and cannot … | 86% |
| | |  | f3 | The field_names are a sequence of strings such as ['x', 'y']. Alternatively, field_names can be a single string with each fieldname separated by whitespace and/or commas, for example 'x y' or 'x, y'. | 43% |
| 12 | Enfin, il ne doit jamais commencer par un tiret bas . | `python-doc-collections-en` | f4 | Any valid Python identifier may be used for a fieldname except for names starting with an underscore. Valid identifiers consist of letters, digits, and underscores but do not start with a digit or underscore and cannot … | 33% |
| | |  | f8 | In addition to the methods inherited from tuples, named tuples support three additional methods and two attributes. To prevent conflicts with field names, the method and attribute names start with an underscore. | 33% |
| 13 | Parce que les ajoutent trois méthodes et deux attributs qui commencent tous par . | `python-doc-collections-en` | f8 | In addition to the methods inherited from tuples, named tuples support three additional methods and two attributes. To prevent conflicts with field names, the method and attribute names start with an underscore. | 62% |
| | |  | f1 | Named tuples assign meaning to each position in a tuple and allow for more readable, self-documenting code. They can be used wherever regular tuples are used, and they add the ability to access fields by name instead of… | 0% |
| 14 | Ce préfixe évite tout conflit entre tes noms de champs et les outils internes de Python. | `python-doc-collections-en` | f2 | Returns a new tuple subclass named typename. The new subclass is used to create tuple-like objects that have fields accessible by attribute lookup as well as being indexable and iterable. | 20% |
| | |  | f4 | Any valid Python identifier may be used for a fieldname except for names starting with an underscore. Valid identifiers consist of letters, digits, and underscores but do not start with a digit or underscore and cannot … | 20% |
| 15 | Dans ce cas, l'option les remplace automatiquement par des noms de position comme ou . | `python-doc-collections-en` | f5 | If rename is true, invalid fieldnames are automatically replaced with positional names. | 29% |
| | |  | f1 | Named tuples assign meaning to each position in a tuple and allow for more readable, self-documenting code. They can be used wherever regular tuples are used, and they add the ability to access fields by name instead of… | 14% |
| 16 | Tu peux aussi donner des valeurs par défaut aux derniers champs grâce au paramètre . | `python-doc-collections-en` | f6 | defaults can be None or an iterable of default values. Since fields with a default value must come after any fields without a default, the defaults are applied to the rightmost parameters. | 44% |
| | |  | f13 | Dictionary mapping field names to default values. | 33% |
| 17 | Attention à l'ordre : les valeurs par défaut s'appliquent toujours aux champs les plus à droite. | `python-doc-collections-en` | f6 | defaults can be None or an iterable of default values. Since fields with a default value must come after any fields without a default, the defaults are applied to the rightmost parameters. | 50% |
| | |  | f13 | Dictionary mapping field names to default values. | 38% |
| 18 | ### Trois méthodes utiles : _make, _asdict et _replace Un propose trois méthodes pratiques en plus des outils habituels d'un tuple : - fabrique une instance directement depuis une liste ou un tuple existant. | `python-doc-collections-en` | f9 | Class method that makes a new instance from an existing sequence or iterable. | 22% |
| | |  | f11 | Return a new instance of the named tuple replacing specified fields with new values: | 17% |
| 19 | - transforme l'enregistrement en un nouveau dictionnaire associant chaque nom de champ à sa valeur. | `python-doc-collections-en` | f10 | Return a new dict which maps field names to their corresponding values: | 78% |
| | |  | f1 | Named tuples assign meaning to each position in a tuple and allow for more readable, self-documenting code. They can be used wherever regular tuples are used, and they add the ability to access fields by name instead of… | 22% |
| 20 | - renvoie une **nouvelle** instance en changeant seulement les champs que tu indiques. | `python-doc-collections-en` | f11 | Return a new instance of the named tuple replacing specified fields with new values: | 57% |
| | |  | f2 | Returns a new tuple subclass named typename. The new subclass is used to create tuple-like objects that have fields accessible by attribute lookup as well as being indexable and iterable. | 43% |
| 21 | Tu peux aussi consulter pour obtenir le tuple des noms de champs. | `python-doc-collections-en` | f12 | Tuple of strings listing the field names. | 43% |
| | |  | f1 | Named tuples assign meaning to each position in a tuple and allow for more readable, self-documenting code. They can be used wherever regular tuples are used, and they add the ability to access fields by name instead of… | 29% |
| 22 | De même, donne le dictionnaire des valeurs par défaut. | `python-doc-collections-en` | f13 | Dictionary mapping field names to default values. | 60% |
| | |  | f6 | defaults can be None or an iterable of default values. Since fields with a default value must come after any fields without a default, the defaults are applied to the rightmost parameters. | 40% |
| 23 | Python déballe alors les paires clé-valeur pour remplir chaque champ du . | `python-doc-collections-en` | f4 | Any valid Python identifier may be used for a fieldname except for names starting with an underscore. Valid identifiers consist of letters, digits, and underscores but do not start with a digit or underscore and cannot … | 33% |
| | |  | f10 | Return a new dict which maps field names to their corresponding values: | 33% |

## Termes en gras absents du glossaire

- namedtuple
- attribut
- kwargs)` renvoie une
- AttributeError

## Sorties de commande sans date de relevé

- aucune
