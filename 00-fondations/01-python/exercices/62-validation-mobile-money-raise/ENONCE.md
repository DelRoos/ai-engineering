---
id: "0.1-ex62"
titre: "Validation de paiements Mobile Money"
module: "0.1"
objectifs: [O5]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Validation de paiements Mobile Money

**Objectif évalué** : O5 (créer des exceptions personnalisées, lever des erreurs avec `raise` et les enchaîner avec `raise ... from err`).

## Contexte

À Dakar, Ibrahima développe un module pour encaisser les commandes de Fatou par Mobile Money. Lorsqu'une saisie est invalide ou que le solde du client est insuffisant, le code doit lever des exceptions métier précises plutôt que de laisser remonter des erreurs techniques brutes.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py`. Les trois classes d'exceptions personnalisées sont déjà déclarées :
- `PaymentError(Exception)`
- `InvalidAmountError(PaymentError)`
- `InsufficientBalanceError(PaymentError)`

Complète les deux fonctions suivantes :

### 1. `parse_fcfa_amount(raw_amount)`

- Nettoie les espaces si `raw_amount` est une `str`, puis convertis en `int`.
- Si la conversion échoue (`ValueError` ou `TypeError`), lève `InvalidAmountError(...)` **enchaînée** à l'exception d'origine avec `raise ... from err`.
- Si le montant entier est `<= 0`, lève `InvalidAmountError(...)`.
- Renvoie le montant entier valide.

### 2. `debit_account(balance, raw_amount)`

- Si `balance < 0`, lève `InvalidAmountError(...)`.
- Convertis `raw_amount` en appelant `parse_fcfa_amount(raw_amount)`.
- Si le montant dépasse `balance`, lève `InsufficientBalanceError(...)`.
- Renvoie le nouveau solde (`balance - amount`).

## Exemples

```python
>>> parse_fcfa_amount(" 2500 ")
2500
>>> debit_account(10000, "2500")
7500
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/62-validation-mobile-money-raise
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
