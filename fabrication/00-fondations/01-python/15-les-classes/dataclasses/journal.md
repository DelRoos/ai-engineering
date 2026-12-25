# Journal de production — 0.1 / dataclasses

## Plan

### Décisions
- Garder le fil rouge de la gare routière d'Adjamé à Abidjan (Kouassi, colis `Parcel`, lots `DeliveryBatch`, tickets `Ticket`) pour assurer la continuité avec les leçons précédentes du chapitre 15 (`methodes-speciales`).
- Couvrir exactement les points essentiels pour `O6` : `@dataclass`, génération de `__init__`, `__repr__` et `__eq__`, ordre des champs avec valeur par défaut, `field(default_factory=...)` pour les valeurs par défaut mutables, `frozen=True` (`FrozenInstanceError`) et `asdict()`.

### Écarté
- Paramètres avancés de `@dataclass` non essentiels pour `0.1` (`slots=True`, `kw_only=True`, `KW_ONLY`, `InitVar`, `__post_init__`, `order=True`, `unsafe_hash=True`, `make_dataclass`, `replace`, `astuple`) afin de rester concentré sur un seul sujet en 1 200 à 2 000 mots.

### Doutes
- Aucun : tous les faits techniques proviennent directement de la documentation officielle `dataclasses` lue via `lire_page.py`.

## Rédaction

### Décisions
- Introduire les trois nouveaux termes de catégorie A (`dataclass`, `field`, `FrozenInstanceError`) en définissant chaque terme à sa première apparition.
- Utiliser des exemples progressifs et exécutables seuls : `Parcel` (base + `__repr__` + `__eq__`), `DeliveryBatch` (`field(default_factory=list)` + `asdict()`), et `Ticket` (`frozen=True` + `FrozenInstanceError`).
- Garder une phrase courte sur la limite de `frozen=True` (immutabilité au niveau de la classe, pas des objets mutables contenus dans un champ).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python propose un outil de la bibliothèque standard pour éviter cette corvée : le module dataclasses » | f1 |
| « Une dataclass (en français : classe de données) est une classe décorée avec @dataclass qui génère automatiquement... » | f1, f2 |
| « Pour transformer une classe ordinaire en dataclass, tu importes le décorateur dataclass depuis le module dataclasses... » | f1 |
| « Le décorateur @dataclass inspecte ta classe pour trouver chaque field (en français : champ). » | f2 |
| « Un field est une variable de classe accompagnée d'un type hint... » | f2 |
| « À partir de ces champs, @dataclass génère trois méthodes dans l'ordre où tu as écrit les champs » | f3 |
| « __repr__() renvoie une chaîne claire avec le nom de la classe et la valeur repr() de chaque champ... » | f5 |
| « __eq__() compare deux instances champ par champ dans l'ordre, en vérifiant d'abord qu'elles ont exactement le même type. » | f6 |
| « Si tu définis déjà toi-même __init__(), __repr__() ou __eq__() dans ta classe, @dataclass respecte ton choix... » | f4 |
| « Mais une règle d'ordre s'applique : les champs sans valeur par défaut doivent toujours venir avant... » | f7 |
| « Si tu places un champ obligatoire après un champ avec valeur par défaut, Python lève une TypeError... » | f7 |
| « S'il écrit parcels: list[str] = [], Python stocke cette liste vide directement dans la classe. » | f8 |
| « Pour éviter ce bug classique, @dataclass interdit les valeurs par défaut non hachables... et lève une ValueError... » | f9 |
| « La solution officielle consiste à importer la fonction field depuis dataclasses et à lui passer l'argument default_factory. » | f10 |
| « À chaque nouvelle instance, Python appelle cette fonction pour créer un objet neuf et indépendant. » | f10 |
| « Attention : il est interdit de passer à la fois default et default_factory dans le même appel à field(). » | f11 |
| « La fonction asdict() du module dataclasses convertit une instance de dataclass en dictionnaire... » | f14 |
| « Si ta dataclass contient d'autres dataclasses, des listes, des tuples ou des dictionnaires, asdict() les convertit aussi de façon récursive. » | f14 |
| « Si tu lui passes un objet qui n'est pas une instance de dataclass, asdict() lève une TypeError. » | f14 |
| « En passant frozen=True au décorateur @dataclass(frozen=True), tu demandes à Python d'émuler une classe immuable... » | f12 |
| « Concrètement, @dataclass ajoute alors des méthodes __setattr__() et __delattr__() qui bloquent... » | f12 |
| « Toute tentative lève l'exception FrozenInstanceError (erreur d'instance figée), qui est une sous-classe d'AttributeError. » | f12, f13 |

### Corrections après relecture expert
- Corrigé la nuance sur `frozen=True` et les attributs mutables (Majeur 1).
- Refait `assets/dataclasses-schema.svg` avec un flux visuel par flèches entre la définition `@dataclass`, les méthodes générées et l'instance / `asdict()` (Majeur 2).
- Corrigé les points mineurs : limite de l'analogie, niveaux de titres `###`, précision sur `asdict()` et les types immuables, uniformisation de **champ** (*field*), et allègement des renvois répétés.
