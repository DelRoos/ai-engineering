# Journal de production — 0.1/methodes-speciales

## Recherche

- **Décisions** : Utilisation des trois sources primaires officielles Python 3 lues via `lire_page.py` : `3. Data model` (sections `3.3 Special method names`, `3.3.1 Basic customization` et `object.__len__`), `Built-in functions` (`print`, `repr`, `str`, `len`) et `Built-in Constants` (`NotImplemented` et sa distinction avec `NotImplementedError`).
- **Écarté** : Les méthodes spéciales arithmétiques (`__add__`, `__mul__`) et d'ordre (`__lt__`, `@functools.total_ordering`), hors du périmètre de cette leçon centrée sur `__str__`, `__repr__`, `__eq__` et un aperçu avec `__len__`.
- **Doutes** : Aucun.

## Extraction

- **Décisions** : Extraction de 16 faits vérifiables (`f1` à `f16`) avec citations exactes mot pour mot des pages officielles lues.
- **Écarté** : Les détails avancés du modèle de données (`__new__`, `__del__`, `__slots__`, métaclasses), hors niveau étape 0.
- **Doutes** : Aucun.

## Plan

- **Décisions** : Fil rouge de Kouassi qui gère des colis (`Parcel` et `ParcelBatch`) à la gare routière d'Adjamé à Abidjan (destinations Bouaké, Korhogo, Daloa, San-Pédro, Yamoussoukro, prix en FCFA). Analogie de l'étiquette client vs le bordereau technique au guichet. Schéma SVG montrant les 4 correspondances (`print`/`str` -> `__str__`, `repr` -> `__repr__`, `==` -> `__eq__`, `len` -> `__len__`).
- **Écarté** : Implémentation manuelle de `__hash__` sur des objets mutables (risquée pour des débutants ; on explique plutôt la conséquence de `__eq__` sans `__hash__` et l'usage d'une liste sans doublons).
- **Doutes** : Aucun.

## Rédaction

- **Décisions** : Rédaction en français B1 avec tutoiement, phrases courtes, 3 exemples exécutables autonomes, 2 erreurs fréquentes exécutables (`TypeError` sur `print` dans `__str__`, `AttributeError` sur `other` non vérifié dans `__eq__`), 2 mini-exercices pratiques (`BusTicket` et `MobileAgent` à Cotonou). Explication du suffixe `!r` dans les f-strings sous le premier exemple.
- **Écarté** : L'écriture de `__ne__` (inutile en Python 3 car il délègue par défaut à `__eq__`) et la réimplémentation de `__hash__`.
- **Doutes** : Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, une classe peut personnaliser des opérations déclenchées par une syntaxe précise… » | f1 |
| « Python traduit alors automatiquement cette écriture en un appel vers la méthode spéciale… » | f1 |
| « Quand tu passes un objet à print(), Python convertit d'abord cet objet en texte comme le fait str(). » | f2 |
| « La fonction str(objet) appelle ensuite la méthode __str__ de l'objet. » | f3 |
| « Cette méthode doit renvoyer une chaîne de caractères (str) facile à lire pour un humain. » | f3 |
| « Contrairement à __repr__, __str__ n'a pas besoin de ressembler à du code Python valide… » | f4 |
| « À côté de __str__, Python propose la méthode __repr__, appelée par la fonction intégrée repr(). » | f6 |
| « Son rôle est différent : elle fournit la représentation officielle de l'objet, surtout utile pour le débogage. » | f6 |
| « Elle doit donc rester précise, complète et sans ambiguïté. » | f6 |
| « Idéalement, __repr__ renvoie un texte qui ressemble à un appel Python capable de recréer le même objet. » | f8 |
| « Si ce n'est pas possible, la documentation recommande une description entourée de chevrons… » | f8 |
| « Si une classe définit __repr__ sans définir __str__, Python utilise __repr__ quand tu appelles str() ou print(). » | f7 |
| « En effet, la version par défaut de __str__ héritée de object appelle simplement __repr__. » | f5 |
| « Par défaut, toutes tes classes héritent de la méthode object.__eq__. » | f10 |
| « Celle-ci compare uniquement l'identité (identity) des objets, c'est-à-dire a is b. » | f10 |
| « Deux instances créées séparément sont donc toujours considérées comme différentes… » | f10 |
| « Quand tu évalues p1 == p2, Python appelle p1.__eq__(p2). » | f9 |
| « Et quand tu écris p1 != p2, Python appelle __ne__, qui par défaut inverse le résultat de __eq__… » | f9, f11 |
| « Si ce n'est pas le cas, renvoie le singleton NotImplemented. » | f12 |
| « NotImplemented signale à Python que ta classe ne sait pas comparer ces deux types ensemble. » | f12 |
| « Python tente alors la méthode symétrique sur l'autre opérande… » | f13 |
| « Attention à ne pas confondre NotImplemented… et NotImplementedError… » | f14 |
| « Tu ne dois jamais non plus tester NotImplemented comme un booléen. » | f14 |
| « Par défaut, une classe sans __eq__ est hachable (hashable)… » | f15 |
| « Mais dès que tu redéfinis __eq__ sans définir __hash__, Python met automatiquement __hash__ à None. » | f15 |
| « Tes objets deviennent alors non hachables : les placer dans un set ou un dict lève une TypeError. » | f15 |
| « Par exemple, si tu gères un lot de colis ParcelBatch, tu peux écrire __len__(self)… » | f16 |
| « Cette méthode doit obligatoirement renvoyer un entier supérieur ou égal à 0. » | f16 |
| « La méthode renvoie donc None, ce que Python refuse car __str__ et __repr__ doivent toujours retourner une str. » | f3, f6 |
| « Commence toujours __eq__ par if not isinstance(other, Parcel): return NotImplemented. » | f12 |
