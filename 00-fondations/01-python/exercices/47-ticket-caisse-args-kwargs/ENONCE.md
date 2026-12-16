---
id: "0.1-ex47"
titre: "Ticket de caisse avec *args, **kwargs et paramètres spéciaux"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Ticket de caisse avec *args, **kwargs et paramètres spéciaux

**Objectif évalué** : O4 (utiliser `*args`, `**kwargs` et les paramètres positionnels/nommés `/` et `*`).

## Contexte

À Abidjan, Aminata tient une épicerie et veut calculer le montant d'un ticket de caisse quel que soit le nombre d'articles achetés. Elle souhaite aussi imposer une signature claire pour les options de remise et de livraison afin d'éviter les inversions d'arguments.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes en remplaçant chaque `raise NotImplementedError(...)` (conserve les contrôles fournis) :

### 1. `sum_items`

```python
def sum_items(*prices: float) -> float:
```

- Reçoit un nombre variable de prix via `*prices`.
- Renvoie la somme des prix arrondie à 2 décimales (`round(..., 2)`).

### 2. `apply_checkout_options`

```python
def apply_checkout_options(
    subtotal: float,
    /,
    *,
    discount: float = 0.0,
    delivery_fee: float = 0.0,
) -> float:
```

- `subtotal` est uniquement positionnel (avant `/`), tandis que `discount` et `delivery_fee` sont uniquement nommés (après `*`).
- Renvoie `round(subtotal - discount + delivery_fee, 2)`.

### 3. `format_receipt`

```python
def format_receipt(
    customer: str,
    *items: tuple[str, float],
    **metadata: str,
) -> dict[str, object]:
```

- Reçoit `customer`, un nombre variable de paires `(libellé, prix)` dans `*items`, et des métadonnées libres dans `**metadata`.
- Vérifie que chaque prix d'article est `>= 0` (sinon lève `ValueError`).
- Renvoie le dictionnaire :
  `{"customer": customer.strip(), "item_count": len(items), "total": round(total, 2), "metadata": dict(metadata)}`.

## Exemples

```python
>>> sum_items(1000.0, 250.0, 500.0)
1750.0
>>> apply_checkout_options(1750.0, discount=250.0, delivery_fee=500.0)
2000.0
>>> format_receipt("Awa", ("Riz", 800.0), ("Huile", 1200.0), city="Abidjan")
{'customer': 'Awa', 'item_count': 2, 'total': 2000.0, 'metadata': {'city': 'Abidjan'}}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/47-ticket-caisse-args-kwargs
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
