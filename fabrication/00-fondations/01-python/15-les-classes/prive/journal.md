# Journal de production — `0.1/prive`

## Plan

- **Décisions** :
  - Fil rouge : `MobileWallet` à Dakar (portefeuille mobile en FCFA) pour illustrer le besoin concret de protéger `_balance` et `_transactions` contre une modification directe (`wallet.balance = -5000`), puis `MerchantWallet` pour montrer le *name mangling* (`__fee_rate`) sans collision avec une sous-classe.
  - Analogie : boutique de transfert d'argent à Dakar (guichet public vs arrière-boutique avec pancarte « Réservé au personnel »), avec limite explicite sur l'absence de verrouillage technique même avec `__`.
  - Schéma : `assets/prive-schema.svg` montrant les trois niveaux (`owner`, `_balance`, `__fee`) et le nom réel manipulé par Python (`obj.owner`, `obj._balance`, `obj._Wallet__fee`).
- **Écarté** :
  - `@property` est volontairement écarté car il fait l'objet d'une leçon dédiée au chapitre 16 (`16/property`), même si l'on mentionne l'idée générale que Python permet d'ajouter une logique plus tard derrière un attribut public.
  - Pas de détail exhaustif sur les métaclasses ou `exec()`/`eval()` au-delà de la mention exacte des limites du *name mangling*.
- **Doutes** : aucun.

## Rédaction

- **Décisions** :
  - Deux exemples exécutables autonomes (`mobile_wallet.py` et `wallet_inheritance.py`), plus un bloc d'erreur volontaire (`erreur_mangling.py`) vérifié par `contenu.py --executer`.
  - Deux mini-exercices : classification de quatre identifiants PEP 8 dans `Parcel` (Abidjan–Bouaké) et écriture de la classe `TontineMember` (Yaoundé, FCFA).
  - Termes nouveaux proposés pour le glossaire : `name mangling` (catégorie A) et `dunder` (catégorie A).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, il n'existe pas de variables d'instance véritablement privées… » | f1 |
| « Tu l'exposes aux utilisateurs externes de ta classe, avec l'engagement… » | f13 |
| « Ce préfixe avertit les autres développeurs que cet élément est un détail interne… » | f2 |
| « Il a tout de même un effet technique : `from M import *`… » | f7 |
| « Il est plus facile de rendre un attribut public plus tard… » | f10 |
| « En effet, Python permet de cacher plus tard une logique de calcul… » | f12 |
| « Cette convention du `_` s'applique aussi hors des classes : une fonction… » | f2 |
| « Python réécrit alors ce nom automatiquement à l'intérieur de la classe » | f3 |
| « Si le nom de la classe commence lui-même par des tirets bas, Python les retire… » | f3 |
| « Grâce à ce renommage automatique, une sous-classe peut utiliser le même nom… » | f4 |
| « Le name mangling vise surtout à éviter les accidents de noms dans les sous-classes » | f5 |
| « De plus, ce renommage ne s'applique pas aux accès dynamiques par texte… » | f6 |
| « PEP 8 recommande donc, en règle générale, de n'utiliser le double tiret bas… » | f11 |
| « Cette forme sert par convention à éviter un conflit avec un mot-clé réservé… » | f9 |
| « Le second usage entoure le nom de deux tirets bas de chaque côté… » | f8 |
| « Ces noms sont réservés aux mécanismes spéciaux de Python » | f8 |
| « Ils ne déclenchent pas de name mangling, car ils se terminent par deux tirets bas » | f3 |
| « N'invente jamais tes propres noms dunder : utilise uniquement ceux documentés… » | f8 |
