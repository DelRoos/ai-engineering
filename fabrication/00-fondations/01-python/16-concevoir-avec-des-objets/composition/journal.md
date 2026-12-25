# Journal — 0.1/composition

## Recherche

- **Questions de départ** :
  1. Quelle différence entre la relation « est un » (héritage) et la relation « a un » (composition) ?
  2. Comment assembler des objets par composition et déléguer une opération à un objet contenu ?
  3. Pourquoi la composition facilite-t-elle le remplacement d'un composant et les tests ?
- **Sources retenues** :
  - Documentation officielle Python 3 (`9. Classes`, `8. Errors and Exceptions`, `3. Data model`, `Programming FAQ`).
  - Guide de référence *Python Design Patterns* de Brandon Rhodes (*The Composition Over Inheritance Principle*) pour l'explosion combinatoire de sous-classes, le remplacement d'un composant à l'exécution, l'introspection d'attribut et les tests unitaires.
  - Guide *Real Python* (*Inheritance and Composition: A Python OOP Guide*) pour la formulation exacte des relations *is-a* et *has-a*.
- **Écarté** :
  - `__getattr__` et `__setattr__` pour la délégation automatique (mentionnés dans la FAQ Python pour les wrappers génériques, mais hors programme d'introduction à la composition et sources d'erreurs subtiles). La leçon montre la délégation explicite, plus lisible pour des débutants.

## Plan

- **Fil rouge** : Mireille tient une boutique de tissus à Cotonou et gère ses commandes (`Order`) avec plusieurs moyens de paiement (espèces, MTN Mobile Money, Moov Money, Wave) et des remises.
- **Décisions** :
  - Introduire d'abord la distinction « est un » (héritage) / « a un » (composition), puis montrer l'assemblage dans `__init__` et la délégation explicite (`self.payment_method.pay(amount)`).
  - Monter en difficulté avec 3 exemples : (1) `Order` + `CashPayment` / `MobileMoneyPayment`, (2) combinaison paiement + remise facultative (`discount=None`) et remplacement de `order.payment_method` à chaud, (3) test de `Order` avec `FakePayment` en mémoire.
  - Analogie de la moto-taxi à Cotonou (cadre qui a un moteur et des roues) avec sa limite (outils mécaniques vs passage d'un autre objet en Python).
- **Doutes** : Aucun doute factuel ; les termes `composition` et `délégation` ne figurent pas encore dans `docs/glossaire.md` et devront y être ajoutés.

## Rédaction

- **Décisions de rédaction** :
  - Tutoiement, phrases courtes (<= 20 mots), ton B1 actif.
  - Deux nouveaux termes techniques en gras avec équivalent anglais : **composition** (*composition*) et **délégation** (*delegation*).
  - Schéma SVG `assets/composition-schema.svg` (`viewBox="0 0 360 360"`, police >= 14 px, palette lisible en clair et sombre).
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, toutes les données sont des objets ou des relations entre objets. » | f1 |
| « L'héritage modélise une relation « est un » (is-a) : une sous-classe (ou classe dérivée) étend une classe parente. » | f2 |
| « Lorsqu'un attribut manque dans la sous-classe, Python le cherche dans sa classe parente. » | f9 |
| « Par exemple, PaymentError hérite de Exception parce qu'une erreur de paiement est une exception. » | f12 |
| « La composition modélise une relation « a un » (has-a). » | f2 |
| « Une classe contient des objets d'autres classes dans ses attributs pour construire un comportement complet. » | f2 |
| « La délégation est une technique où un objet confie une tâche à un autre objet qu'il garde en attribut. » | f3 |
| « En Python, certains objets contiennent des références vers d'autres objets : ce sont des conteneurs. » | f11 |
| « Un style orienté objet propre préfère définir une méthode de même nom sur chaque classe et l'appeler directement. » | f4 |
| « Avec la composition, tu peux inspecter directement l'attribut self.payment_method pour voir quel composant est branché. » | f10 |
| « Un principe classique de conception conseille de privilégier la composition d'objets plutôt que l'héritage de classes. » | f5 |
| « Ce phénomène s'appelle l'explosion combinatoire de sous-classes. » | f6 |
| « Autre avantage concret : tu peux remplacer un composant à tout moment, même après la création de l'objet. » | f7 |
| « Cette structure rend également les tests automatiques beaucoup plus simples. » | f8 |
| « C'est le cas pour créer tes propres exceptions à partir de Exception. » | f12 |
| « Héritage : InsufficientBalanceError est une Exception, donc elle hérite directement ou indirectement de la classe Exception. » | f12 |
