# Journal de production — `0.1/property`

## Plan

### Décisions
- **Fil rouge** : reprise de l'activité de Fatou à Sandaga (Dakar) avec une classe `BeignetBatch` (lot de beignets) ayant `quantity`, `unit_price` et `total`.
- **Progression** : on part du problème d'un `total` figé dans `__init__` puis de la rupture de syntaxe si on le remplace par une méthode `total()`. On introduit d'abord `@property` en lecture seule (`total`), puis `@unit_price.setter` pour la validation (`ValueError`) et la convention `_unit_price` pour éviter `RecursionError`, et enfin le critère PEP 8 (attribut simple vs `property`).
- **Exemples exécutables** : deux exemples complets et autonomes (calcul à la volée + `AttributeError` en écriture ; validation avec setter + `ValueError`), plus deux erreurs fréquentes (`RecursionError` par oubli du `_`, et nom différent dans le setter).

### Écarté
- `@nom.deleter` et l'appel direct `property(fget, fset, fdel, doc)` sans décorateur : mentionnés brièvement comme fonctionnement sous-jacent (`f1`) sans alourdir l'apprentissage, car la syntaxe par décorateurs est l'usage standard en Python moderne.
- Le protocole complet des descripteurs (`__get__`, `__set__`, `__set_name__`) : hors programme du module 0.1.

### Doutes
- Aucun doute technique : toutes les affirmations s'appuient sur la documentation officielle Python 3 (`functions.html`, `descriptor.html`, `exceptions.html`) et `PEP 8`.

## Rédaction

### Décisions
- Ajout d'un troisième exemple (`evolution_sans_casse.py`) pour montrer le bénéfice principal de `property` selon PEP 8 et le guide des descripteurs : faire évoluer un attribut public sans modifier le code appelant.
- Ajout d'un bloc `<Attention>` pour souligner la recommandation PEP 8 contre les calculs coûteux dans une property.
- Alignement strict des noms entre `property-schema.svg` (`lot.price`, `_price`, `lot.total`) et les exemples du cours.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python résout ce dilemme avec la fonction intégrée `property()` » | f1 |
| « Elle permet d'exposer un calcul ou un contrôle derrière une simple lecture ou écriture d'attribut » | f7 |
| « Une **property** (en français : propriété gérée) associe des fonctions à un nom d'attribut » | f1 |
| « Pour créer un attribut calculé à la volée, tu places le **décorateur** `@property` juste au-dessus d'une méthode » | f2 |
| « Cette méthode devient alors un **getter** (fonction de lecture) » | f2 |
| « Sous le capot, Python passe ta méthode à la fonction `property()` comme fonction de lecture (`fget`) » | f1, f2 |
| « À la place d'une simple méthode, la classe reçoit un objet `property` capable d'intercepter l'accès par le point » | f1 |
| « Quand tu écris `lot.total` sans parenthèses, Python appelle automatiquement cette méthode et renvoie son résultat » | f2, f7 |
| « Rien n'est stocké en double, car le résultat est recalculé à chaque accès » | f7 |
| « Une **property** copie aussi la docstring de sa méthode de lecture si tu n'en fournis pas d'autre » | f5 |
| « Par défaut, `@property` ne définit que la lecture » | f2 |
| « La fonction interne d'écriture (`fset`) reste à `None` » | f1, f6 |
| « Cet attribut devient donc un attribut en lecture seule » | f2 |
| « Si quelqu'un essaie d'écrire `lot.total = 5000`, Python refuse et lève une exception `AttributeError` » | f6 |
| « Un objet **property** possède une méthode `setter` utilisable comme décorateur » | f3 |
| « Tu ajoutes alors une seconde méthode décorée par `@price.setter` juste après la première » | f3 |
| « Ce décorateur crée une nouvelle copie de la property en y ajoutant la fonction d'écriture (`fset`) » | f3 |
| « Cette fonction joue le rôle de **setter** (fonction d'écriture) » | f3 |
| « Attention à une règle stricte : la méthode du setter doit porter exactement le même nom que la property d'origine » | f4 |
| « Si la nouvelle valeur est négative ou nulle, le setter lève une `ValueError` » | f11 |
| « Cette exception signale un argument du bon type, mais avec une valeur invalide » | f11 |
| « L'interpréteur finirait par planter avec une `RecursionError` » | f12 |
| « Pour éviter ce piège, tu stockes la donnée réelle dans un attribut interne préfixé par un tiret bas, comme `self._price` » | f8 |
| « Le getter lit `self._price` et le setter écrit dans `self._price` » | f8 |
| « Le guide de style PEP 8 conseille d'exposer directement les attributs simples sans accesseurs inutiles » | f9 |
| « Si un besoin de calcul ou de validation apparaît plus tard, tu transformes cet attribut en property » | f9 |
| « Le code qui utilise ta classe continue de fonctionner sans aucune modification » | f7, f9 |
| « PEP 8 déconseille d'utiliser une property pour des opérations coûteuses » | f10 |
| « Quand quelqu'un lit `lot.total`, cette syntaxe lui laisse croire que la lecture est immédiate » | f10 |
| « Python finit par interrompre le programme avec une `RecursionError` » | f12 |
| « utilise toujours `self._price` à l'intérieur du getter et du setter » | f8 |
| « L'affectation `lot.price = 200` échoue alors avec `AttributeError` comme s'il n'y avait pas de setter » | f6 |
| « La correction consiste à nommer les deux méthodes exactement `price` » | f4 |
