# Journal de production — 0.1 / classes-abstraites

## Plan

### Décisions
- Ancrer la leçon dans le fil rouge du module (`0.1/fiche.md`) : Fatou au marché de Sandaga à Dakar et son neveu Ibrahima qui gère les paiements (espèces, Wave, Orange Money) et les livraisons (`MotoDelivery`).
- Couvrir les points demandés pour `O6` : module `abc` (`ABC`, `@abstractmethod`), blocage par `TypeError` à l'instanciation d'une classe abstraite ou d'une sous-classe incomplète, méthodes concrètes et `super()` dans une méthode abstraite, combinaison `@property` + `@abstractmethod` (ordre des décorateurs), et distinction contrat explicite (`ABC`) vs interface structurelle (`typing.Protocol`).

### Écarté
- Mécanismes avancés de `abc` (`ABCMeta.register()` pour les sous-classes virtuelles, `__subclasshook__`, `update_abstractmethods()`, `get_cache_token()`, et les décorateurs dépréciés `@abstractclassmethod`, `@abstractstaticmethod`, `@abstractproperty`) afin de rester concentré sur l'essentiel en 1 200 à 2 000 mots.
- Le polymorphisme approfondi, qui fait l'objet de la leçon suivante (`polymorphisme`).

### Doutes
- Aucun : tous les faits techniques proviennent des documentations officielles `abc`, `glossary` et `typing` lues via `lire_page.py`, et les messages `TypeError` ont été vérifiés par exécution directe sous Python 3.

## Rédaction

### Décisions
- Introduire trois nouveaux termes (`classe abstraite`, `méthode abstraite`, `Protocol`) définis dès leur première apparition selon les catégories du glossaire.
- Utiliser trois exemples progressifs et exécutables seuls : `PaymentMethod(ABC)` avec `super()` et méthode concrète `receipt()` ; combinaison `@property` + `@abstractmethod` et capture de `TypeError` sur `PaymentMethod` et `IncompleteWave` ; et `Payable(Protocol)` acceptant `MobileCredit` sans héritage.
- Construire `assets/classes-abstraites-schema.svg` en `viewBox="0 0 360 320"` avec police >= 14 px, icônes textuelles (`✖` / `✔`) et couleurs moyennes compatibles clair/sombre.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour détecter cet oubli tout de suite, Python propose les classes abstraites... » | f1 |
| « Une classe abstraite (abstract class) est un modèle incomplet... » | f1, f2 |
| « Pour créer une classe abstraite, importe ABC et abstractmethod... » | f3, f4 |
| « Place ensuite le décorateur @abstractmethod au-dessus de chaque méthode obligatoire. » | f4 |
| « Deux cas déclenchent un blocage immédiat avec une exception TypeError... » | f5 |
| « Une classe abstraite ne contient pas uniquement des méthodes vides... » | f6 |
| « Une méthode abstraite peut contenir une implémentation de base... » | f7 |
| « Tu utilises d'ailleurs déjà des classes abstraites sans le savoir. La bibliothèque standard en fournit dans collections.abc... » | f2 |
| « Place toujours @abstractmethod en dernier, juste au-dessus de def. » | f8 |
| « Un Protocol (en français : protocole structurel) décrit les méthodes attendues sans imposer d'héritage. » | f9 |
| « Sans le décorateur @runtime_checkable, un Protocol refuse aussi isinstance() et issubclass(). » | f10 |

### Corrections après relecture expert
- **Bloquant 1** (`lecon.mdx`, ordre `@abstractmethod` / `@property`) : corrigé pour indiquer qu'inverser l'ordre lève immédiatement une `AttributeError` dès la définition de la classe.
- **Bloquant 2** (`lecon.mdx`, `Protocol` et instanciation) : précisé qu'un `Protocol` ne peut pas être instancié directement (`TypeError`), mais qu'il ne contrôle pas à l'exécution si les autres classes possèdent ses méthodes.
- **Majeurs** : reformulé le partage de méthodes concrètes sur `Protocol` (absent faute d'héritage), nuancé `ABC` vs `metaclass=ABCMeta`, défini `métaclasse` dès la première apparition, précisé qu'une `ABC` n'est bloquée que s'il reste au moins une méthode abstraite non redéfinie, ajusté les renvois `[^python-doc-abc]` / `[^python-doc-glossary]`, et remplacé « Objet créé » par « Appel direct » dans `assets/classes-abstraites-schema.svg`.
- **Mineurs** : uniformisé la mise en gras sur les seuls nouveaux termes et `**type checker**` (catégorie A), remplacé « classes finales » par « classes concrètes », découpé les paragraphes de plus de 5 phrases, précisé `typing.runtime_checkable` (vérification de noms uniquement), ajouté « et les mêmes paramètres » dans l'erreur 2, et fermé l'ambiguïté du cas 1 du mini-exercice 2.
