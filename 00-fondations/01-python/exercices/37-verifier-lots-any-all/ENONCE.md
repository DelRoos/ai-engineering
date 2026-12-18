---
id: "0.1-ex37"
titre: "Vérifier des lots avec any et all"
module: "0.1"
objectifs: [O3]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Vérifier des lots avec any et all

**Objectif évalué** : O3 — vérifier des conditions globales avec `any` et `all`, et combiner tests et compréhensions proprement.

## Contexte

Avant d'expédier les colis de vivres entre Abidjan, Bouaké et Korhogo, Aminata contrôle la validité des lots préparés, repère les commandes urgentes importantes et vérifie l'état des stocks en entrepôt.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `all_lots_valid`

```python
def all_lots_valid(lots: list[dict[str, int]]) -> bool:
```

- Chaque lot est un dictionnaire avec les clés `"quantity"` et `"unit_price"`.
- Si `lots` est vide, renvoie `False`.
- Renvoie `True` si **tous** les lots ont `quantity > 0` et `unit_price >= 0`, `False` sinon.

### 2. `has_urgent_order`

```python
def has_urgent_order(orders: list[dict], threshold: int) -> bool:
```

- Si `threshold < 0`, lève une `ValueError`.
- Chaque commande a les clés `"amount"` (`int`) et `"urgent"` (`bool`).
- Renvoie `True` si **au moins une** commande est urgente (`order.get("urgent")`) **et** a un montant supérieur ou égal à `threshold`.

### 3. `summarize_stock_alerts`

```python
def summarize_stock_alerts(stock: dict[str, int], min_qty: int) -> tuple[bool, list[str]]:
```

- Si `min_qty < 0`, lève une `ValueError`.
- `stock` associe chaque nom de produit à sa quantité en stock.
- Renvoie un tuple `(alerte_rupture, produits_bas)` :
  - `alerte_rupture` (`bool`) : `True` si au moins un produit a une quantité `<= 0` ;
  - `produits_bas` (`list[str]`) : liste triée par ordre alphabétique des produits dont la quantité est strictement inférieure à `min_qty`.

## Exemples

```python
>>> all_lots_valid([{"quantity": 5, "unit_price": 200}])
True
>>> has_urgent_order([{"amount": 20000, "urgent": True}], 15000)
True
>>> summarize_stock_alerts({"Riz": 5, "Huile": 2, "Sucre": 0}, 5)
(True, ['Huile', 'Sucre'])
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/37-verifier-lots-any-all
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
