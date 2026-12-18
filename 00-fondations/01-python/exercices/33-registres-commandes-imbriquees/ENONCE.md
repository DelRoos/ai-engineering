---
id: "0.1-ex33"
titre: "Registre de commandes avec des données imbriquées"
module: "0.1"
objectifs: [O3]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Registre de commandes avec des données imbriquées

**Objectif évalué** : O3 — manipuler une liste de dictionnaires pour calculer des totaux, agréger par clé et filtrer sans effet de bord.

## Contexte

Pour mieux suivre les commandes à emporter à Sandaga, Ibrahima note chaque ligne dans une liste de dictionnaires. Chaque dictionnaire a toujours les quatre clés suivantes :

```python
{"client": "Awa", "product": "Beignet", "quantity": 5, "unit_price": 100}
```

Il veut automatiser le calcul de la recette totale, le bilan des quantités vendues par produit, et l'extraction des commandes d'un client précis.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `compute_orders_total`

```python
def compute_orders_total(orders: list[dict]) -> int:
```

- Parcourt chaque commande de `orders`.
- Si `order["quantity"] < 0` ou `order["unit_price"] < 0`, lève une `ValueError`.
- Additionne `quantity * unit_price` pour toutes les commandes et renvoie le total.

### 2. `aggregate_quantities_by_product`

```python
def aggregate_quantities_by_product(orders: list[dict]) -> dict[str, int]:
```

- Renvoie un dictionnaire `{produit: quantite_totale}` cumulant les quantités de chaque produit.

### 3. `orders_for_client`

```python
def orders_for_client(orders: list[dict], client: str) -> list[dict]:
```

- Renvoie une nouvelle liste contenant une **copie** (`order.copy()`) de chaque commande dont `order["client"] == client`.

## Exemples

```python
>>> orders = [
...     {"client": "Awa", "product": "Beignet", "quantity": 5, "unit_price": 100},
...     {"client": "Moussa", "product": "Bissap", "quantity": 2, "unit_price": 250},
...     {"client": "Awa", "product": "Bissap", "quantity": 1, "unit_price": 250},
... ]
>>> compute_orders_total(orders)
1250
>>> aggregate_quantities_by_product(orders)
{'Beignet': 5, 'Bissap': 3}
>>> len(orders_for_client(orders, "Awa"))
2
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/33-registres-commandes-imbriquees
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
