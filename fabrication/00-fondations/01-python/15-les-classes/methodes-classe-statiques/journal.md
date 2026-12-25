# Journal de production — 0.1/methodes-classe-statiques

## Recherche

- **Décisions** : Utilisation des trois sources primaires officielles Python 3 lues via `lire_page.py` : `Built-in functions` (`@classmethod` et `@staticmethod`), `Descriptor guide` (sections `Static methods` et `Class methods`) et `3. Data model` (sections `3.2.13.5` et `3.2.13.6`).
- **Écarté** : Blogs tiers et tutoriels non officiels redondants.
- **Doutes** : Aucun.

## Extraction

- **Décisions** : Extraction de 11 faits vérifiables (`f1` à `f11`) avec citations exactes mot pour mot des pages lues.
- **Écarté** : Détails internes du protocole de descripteur (`__get__`, `functools.update_wrapper`), hors niveau étape 0.
- **Doutes** : Aucun.

## Plan

- **Décisions** : Fil rouge des commandes de mangues séchées et beurre de karité de Mariam à Bamako (`Order`), puis `ExpressOrder` pour illustrer `cls` sur une sous-classe. Analogie de l'atelier de couture à Bamako. Schéma SVG comparant les trois types de méthodes (`self`, `cls`, aucun paramètre automatique).
- **Écarté** : Héritage avancé (`super()`, classes abstraites), traité au chapitre 16.
- **Doutes** : Aucun.

## Rédaction

- **Décisions** : Rédaction en français B1 avec tutoiement, phrases courtes, 2 exemples exécutables autonomes, 2 erreurs fréquentes exécutables (`TypeError` sur oubli de `cls` et sur oubli de `@staticmethod`), 2 mini-exercices pratiques (Lomé/Kara et Abidjan).
- **Écarté** : Description de la syntaxe alternative `staticmethod(f)` sans décorateur, moins idiomatique pour des débutants.
- **Doutes** : Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Non, Python propose deux décorateurs intégrés pour garder ces fonctions dans la classe. » | f1, f5 |
| « Au lieu de recevoir l'instance, elle reçoit la classe elle-même comme premier argument implicite. » | f1 |
| « Elle ne reçoit aucun premier argument automatique : ni self, ni cls. » | f5 |
| « Python te rend simplement la fonction d'origine, sans la transformer en méthode liée. » | f9, f11 |
| « En Python, tu peux appeler une méthode de classe ou statique sur la classe et sur une instance. » | f3, f6 |
| « Sur une instance, Python ignore ses données et ne garde que sa classe pour @classmethod. » | f3 |
| « Pour déclarer une méthode de classe, place @classmethod juste au-dessus de def. » | f2 |
| « Son usage principal est de créer un constructeur alternatif (alternate constructor). » | f7, f10 |
| « Si tu appelles ExpressOrder.from_csv_line(...), Python passe ExpressOrder dans cls. » | f4 |
| « La méthode n'a besoin que de la classe, jamais des données d'une instance précise. » | f10 |
| « Pour déclarer une méthode statique, place @staticmethod juste au-dessus de def. » | f5 |
| « La fonction prend uniquement les paramètres dont elle a besoin pour son calcul. » | f5 |
| « Une méthode statique est une fonction normale rangée dans l'espace de la classe. » | f9 |
| « Elle convient quand une petite fonction appartient au thème de la classe, mais n'utilise pas self. » | f8 |
| « N'importe qui peut l'appeler via Order.is_valid_quantity(5) ou via order.is_valid_quantity(5). » | f6 |
| « Cause : le décorateur @classmethod envoie toujours la classe en premier argument implicite. » | f1 |
| « Python ne passe alors plus aucun argument automatique. » | f5 |
