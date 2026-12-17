---
id: "0.1-ex66"
titre: "Portefeuille mobile, variables de classe et convention _"
module: "0.1"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Portefeuille mobile, variables de classe et convention `_`

**Objectif évalué** : O6 (séparer variables de classe et variables d'instance, appliquer la convention `_` pour les membres non publics).

## Contexte

À Abidjan, Awa développe une application de portefeuille mobile pour une coopérative de commerçants. Tous les comptes partagent par défaut le même taux de frais de retrait (`2 %`), mais certains comptes partenaires peuvent avoir un taux local différent. De plus, le solde et l'historique doivent rester non publics (`_`) pour éviter qu'un script externe ne les modifie sans validation.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète la classe `MobileWallet` :

### 1. Variable de classe `fee_rate`

- Définis `fee_rate = 0.02` directement dans le bloc `class MobileWallet:`.

### 2. Constructeur `__init__(self, owner, initial_balance=0)`

- Nettoie `owner` avec `.strip()` ; lève `ValueError` s'il est vide.
- Si `initial_balance < 0`, lève `ValueError`.
- Stocke :
  - `self.owner` (attribut public, nettoyé),
  - `self._balance` (attribut non public, initialisé à `initial_balance`),
  - `self._history` (attribut non public, nouvelle liste vide `[]` propre à chaque instance).

### 3. Lecture protégée : `balance(self)` et `history(self)`

- `balance()` renvoie `self._balance`.
- `history()` renvoie une **copie** (`list(self._history)`) pour éviter qu'une modification extérieure n'altère l'historique interne.

### 4. Opérations : `deposit(self, amount)` et `withdraw(self, amount)`

- `deposit(amount)` :
  - Si `amount <= 0`, lève `ValueError`.
  - Ajoute `amount` à `self._balance`, ajoute `amount` à `self._history` et renvoie le nouveau solde.
- `withdraw(amount)` :
  - Si `amount <= 0`, lève `ValueError`.
  - Calcule les frais : `fee = int(amount * self.fee_rate)` (en passant par `self.fee_rate` pour respecter un éventuel taux local).
  - Calcule `total = amount + fee`. Si `total > self._balance`, lève `ValueError` sans rien modifier.
  - Retire `total` de `self._balance`, ajoute `-total` à `self._history` et renvoie le nouveau solde.

## Exemples

```python
>>> wallet = MobileWallet("Awa", 20_000)
>>> wallet.deposit(5_000)
25000
>>> wallet.withdraw(10_000)
14800
>>> wallet.history()
[5000, -10200]
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/66-portefeuille-mobile-variables-prive
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
