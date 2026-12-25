# Journal de fabrication — `0.1/exceptions-perso`

## Plan

- **Décisions** : garder la syntaxe de classe au strict minimum (`class ... (Exception): pass`), car le chapitre 15 (« Les classes ») vient juste après. Présenter d'abord la création simple avec `pass`, puis la hiérarchie métier (`MobileMoneyError` -> `InsufficientBalanceError`, `DailyLimitError`), et enfin un `__init__` minimal avec `super().__init__(message)` pour attacher une donnée utile (montant manquant) sans anticiper toute la POO.
- **Écarté** : les notions avancées des classes (méthodes personnalisées, `@property`, héritage multiple, `ExceptionGroup`).
- **Doutes** : aucun doute technique ; toutes les règles d'héritage et de nommage proviennent directement du tutoriel officiel, de la référence `Built-in Exceptions` et de PEP 8.

## Rédaction

- **Structure** : problème concret Mobile Money à Abidjan → syntaxe minimale `class ... (Exception): pass` → conventions de nommage (CapWords + suffixe `Error`) et règle d'héritage (`Exception` et non `BaseException`, héritage simple) → hiérarchie métier avec analogie des formulaires de guichet et schéma SVG → ajout d'attributs via `__init__` et `super().__init__` → 3 exemples progressifs → 2 erreurs fréquentes → 2 mini-exercices → À retenir.
- **Écarté** : mentionner `add_note()` (Python 3.11) pour ne pas disperser la leçon sur deux mécanismes ; la leçon reste centrée sur la création de classes d'exceptions.
- **Doutes** : vérifier le nombre exact de mots et la longueur maximale des phrases via `contenu.py`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, un programme peut définir ses propres erreurs en créant… » | f1 |
| « D'abord, la norme PEP 8 demande d'écrire les noms de classes en CapWords… » | f10, f11 |
| « Ensuite, le nom d'une exception qui signale une erreur doit se terminer par Error… » | f3, f11 |
| « De nombreux modules de la bibliothèque standard créent ainsi leurs propres erreurs… » | f4 |
| « Tu dois toujours faire dériver tes exceptions personnalisées d'Exception… » | f5, f6 |
| « En effet, KeyboardInterrupt (l'arrêt par Ctrl+C) dérive de BaseException… » | f12 |
| « De plus, la documentation officielle recommande de ne faire hériter… » | f9 |
| « Une clause except qui nomme une classe attrape aussi toutes les sous-classes… » | f7 |
| « Deux classes d'exceptions créées séparément avec le même nom… » | f8 |
| « Les exceptions personnalisées restent souvent simples et se limitent… » | f2 |
| « Python considère deux définitions séparées sans lien d'héritage… » | f8 |
