---
id: "0.1-ex72"
titre: "Moyens de paiement, classes abstraites et polymorphisme"
module: "0.1"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Moyens de paiement, classes abstraites et polymorphisme

**Objectif évalué** : O6 (définir un contrat avec `ABC` et `@abstractmethod`, puis traiter plusieurs sous-classes de façon uniforme par polymorphisme).

## Contexte

À Yaoundé, une boutique en ligne accepte trois moyens de paiement : les espèces à la livraison, le Mobile Money (Orange Money, MTN MoMo) et la carte prépayée. Tu vas définir une classe abstraite `PaymentMethod` pour garantir un contrat commun, puis écrire une fonction `collect_payments` capable d'encaisser n'importe quel moyen de paiement sans `if/elif` sur son type.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète :

1. **`PaymentMethod(ABC)`** :
   - Les méthodes abstraites `fee(self, amount)` et `pay(self, amount)` sont déjà déclarées.
   - `total_to_charge(self, amount)` : lève `ValueError` si `amount <= 0`, sinon renvoie `amount + self.fee(amount)`.
2. **`CashPayment(PaymentMethod)`** :
   - `fee(self, amount)` : lève `ValueError` si `amount <= 0`, sinon renvoie `0`.
   - `pay(self, amount)` : renvoie `f"Paiement espèces : {total} FCFA"` (où `total = self.total_to_charge(amount)`).
3. **`MobileMoneyPayment(PaymentMethod)`** :
   - `__init__(self, provider, phone)` : stocke `self.provider` et `self.phone`.
   - `fee(self, amount)` : lève `ValueError` si `amount <= 0`, sinon renvoie `round(amount * 0.015)`.
   - `pay(self, amount)` : renvoie `f"{self.provider} ({self.phone}) : {total} FCFA"`.
4. **`PrepaidCardPayment(PaymentMethod)`** :
   - `__init__(self, card_id, balance)` : lève `ValueError` si `balance < 0`, puis stocke `self.card_id` et `self.balance`.
   - `fee(self, amount)` : lève `ValueError` si `amount <= 0`, sinon renvoie `200`.
   - `pay(self, amount)` : calcule `total = self.total_to_charge(amount)`. Si `total > self.balance`, lève `ValueError`. Sinon déduit `total` de `self.balance` et renvoie `f"Carte {self.card_id} : {total} FCFA (reste {self.balance} FCFA)"`.
5. **`collect_payments(payments)`** :
   - Reçoit une liste de tuples `(method, amount)`.
   - Pour chaque paire, vérifie `isinstance(method, PaymentMethod)` (sinon lève `TypeError`).
   - Calcule `total = method.total_to_charge(amount)` **avant** d'appeler `method.pay(amount)` (afin que le solde d'une carte soit mis à jour ensuite).
   - Renvoie `{"receipts": receipts, "total_collected": total_collected}`.

## Exemples

```python
>>> momo = MobileMoneyPayment("Orange Money", "+237690001122")
>>> momo.pay(10000)
'Orange Money (+237690001122) : 10150 FCFA'
>>> collect_payments([(CashPayment(), 2000), (momo, 10000)])
{'receipts': ['Paiement espèces : 2000 FCFA', 'Orange Money (+237690001122) : 10150 FCFA'], 'total_collected': 12150}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/72-paiements-abc-polymorphisme
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
